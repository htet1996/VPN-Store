from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from database.db_manager import create_order, get_user, get_referral_discount
from utils.order_id_generator import generate_order_no
from utils.translations import get_text

async def show_payment_methods(update: Update, context: ContextTypes.DEFAULT_TYPE, lang: str, vpn_type: str, plan_name: str, original_price: int):
    user = update.effective_user
    db_user = get_user(user.id)
    discount = get_referral_discount(user.id) if db_user and db_user.referred_by else 0
    final_price = original_price - (original_price * discount / 100) if discount > 0 else original_price
    
    context.user_data['pending_order'] = {
        'vpn_type': vpn_type,
        'plan_name': plan_name,
        'original_price': original_price,
        'discount': discount,
        'final_price': final_price
    }
    
    # Build text manually (avoid translation issues)
    text = f"*{get_text('select_payment', lang)}*\n\n"
    text += f"📦 {get_text('plan_label', lang).replace('{}', plan_name)}\n"
    text += f"💰 {get_text('price_label', lang).replace('{}', str(original_price))}"
    
    if discount > 0:
        text += f"\n🎉 {get_text('referral_discount', lang).replace('{}', str(discount))}"
        text += f"\n💵 {get_text('final_amount', lang).replace('{}', str(final_price))}"
    else:
        text += f"\n💵 {get_text('final_amount', lang).replace('{}', str(original_price))}"
    
    keyboard = [
        [InlineKeyboardButton(get_text("pay_kpay", lang), callback_data="pay_kpay")],
        [InlineKeyboardButton(get_text("pay_wavepay", lang), callback_data="pay_wavepay")],
        [InlineKeyboardButton(get_text("back", lang), callback_data=f"back_{vpn_type}_plans")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    if update.callback_query:
        await update.callback_query.message.edit_text(text, parse_mode="Markdown", reply_markup=reply_markup)
    else:
        await update.message.reply_text(text, parse_mode="Markdown", reply_markup=reply_markup)

async def show_payment_info(update: Update, context: ContextTypes.DEFAULT_TYPE, lang: str, payment_method: str):
    pending_order = context.user_data.get('pending_order')
    if not pending_order:
        await update.callback_query.message.edit_text(get_text("session_expired", lang), parse_mode="Markdown")
        return
    
    phone = "09420974005"
    name = "Htet Min Paing"
    
    order_no = generate_order_no()
    order_id = create_order(
        order_no=order_no,
        user_id=update.effective_user.id,
        vpn_type=pending_order['vpn_type'],
        plan_name=pending_order['plan_name'],
        price=pending_order['original_price'],
        discount_applied=pending_order['discount'],
        final_price=pending_order['final_price'],
        payment_method=payment_method
    )
    
    if not order_id:
        await update.callback_query.message.edit_text(get_text("order_failed", lang), parse_mode="Markdown")
        return
    
    context.user_data['current_order_id'] = order_id
    context.user_data['current_order_no'] = order_no
    
    payment_emoji = "💚" if payment_method == "kpay" else "💙"
    payment_name = "KPay" if payment_method == "kpay" else "WavePay"
    
    # Build text manually
    text = f"📋 *{get_text('order_no', lang).replace('{}', order_no)}*\n\n"
    text += f"*{get_text('send_payment_to', lang)}*\n"
    text += f"📞 *{get_text('phone_label', lang).replace('{}', phone)}*\n"
    text += f"👤 *{get_text('name_label', lang).replace('{}', name)}*\n\n"
    text += f"💰 *{get_text('amount_label', lang).replace('{}', str(pending_order['final_price']))}*\n\n"
    text += get_text("bill_note_warning", lang) + "\n\n"
    text += get_text("after_payment", lang) + "\n"
    text += get_text("auto_cancel_warning", lang)
    
    keyboard = [[InlineKeyboardButton(get_text("cancel_order", lang), callback_data="cancel_order")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.callback_query.message.delete()
    await update.callback_query.message.reply_text(text, parse_mode="Markdown", reply_markup=reply_markup)

async def handle_screenshot(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    print(f"📸 Screenshot from user {user.id}")
    
    current_order_id = context.user_data.get('current_order_id')
    if not current_order_id:
        db_user = get_user(user.id)
        lang = db_user.language if db_user else "en"
        await update.message.reply_text(get_text("no_pending_order", lang), parse_mode="Markdown")
        return
    
    if not update.message.photo:
        db_user = get_user(user.id)
        lang = db_user.language if db_user else "en"
        await update.message.reply_text(get_text("send_screenshot", lang), parse_mode="Markdown")
        return
    
    photo = update.message.photo[-1]
    file_id = photo.file_id
    
    from database.db_manager import update_order_screenshot, get_order
    update_order_screenshot(current_order_id, file_id)
    order = get_order(current_order_id)
    
    if not order:
        await update.message.reply_text(get_text("order_not_found", "en"), parse_mode="Markdown")
        return
    
    from admin.approve_reject import send_to_admin_for_approval
    from config import ADMIN_IDS
    
    for admin_id in ADMIN_IDS:
        await send_to_admin_for_approval(context.bot, admin_id, order, user, file_id)
    
    db_user = get_user(user.id)
    lang = db_user.language if db_user else "en"
    await update.message.reply_text(get_text("screenshot_received", lang), parse_mode="Markdown")
    context.user_data.pop('pending_order', None)