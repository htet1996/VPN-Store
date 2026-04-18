from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from database.db_manager import create_order, get_user, get_referral_discount
from utils.order_id_generator import generate_order_no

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
    
    keyboard = [
        [InlineKeyboardButton("💚 KPay", callback_data="pay_kpay")],
        [InlineKeyboardButton("💙 WavePay", callback_data="pay_wavepay")],
        [InlineKeyboardButton("🔙 Back", callback_data=f"back_{vpn_type}_plans")]
    ]
    
    text = f"Select payment method:\n\n📦 Plan: {plan_name}\n💰 Price: {original_price:,.0f} Ks"
    if discount > 0:
        text += f"\n🎉 Referral Discount: {discount}% off\n💵 Final Amount: {final_price:,.0f} Ks"
    else:
        text += f"\n💵 Final Amount: {original_price:,.0f} Ks"
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    if update.callback_query:
        await update.callback_query.message.edit_text(text, reply_markup=reply_markup)
    else:
        await update.message.reply_text(text, reply_markup=reply_markup)

async def show_payment_info(update: Update, context: ContextTypes.DEFAULT_TYPE, lang: str, payment_method: str):
    pending_order = context.user_data.get('pending_order')
    if not pending_order:
        await update.callback_query.message.edit_text("Session expired. Please start over.")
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
        await update.callback_query.message.edit_text("Failed to create order. Please try again.")
        return
    
    context.user_data['current_order_id'] = order_id
    context.user_data['current_order_no'] = order_no
    
    text = (
        f"📋 Order No: <code>{order_no}</code>\n\n"
        f"Please send payment to:\n"
        f"📞 Phone: <code>{phone}</code>\n"
        f"👤 Name: {name}\n\n"
        f"💰 Amount: <code>{pending_order['final_price']:,.0f} Ks</code>\n\n"
        f"After payment, please send the screenshot.\n"
        f"⚠️ Order will auto-cancel in 15 minutes if no screenshot is received.\n\n"
        f"💚 KPay: {phone} (Htet Min Paing)\n"
        f"💙 WavePay: {phone} (Htet Min Paing)"
    )
    
    keyboard = [[InlineKeyboardButton("❌ Cancel Order", callback_data="cancel_order")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.callback_query.message.delete()
    
    # Send text only (no QR)
    await update.callback_query.message.reply_text(text, parse_mode="HTML", reply_markup=reply_markup)

async def handle_screenshot(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    print(f"📸 Screenshot from user {user.id}")
    
    current_order_id = context.user_data.get('current_order_id')
    if not current_order_id:
        await update.message.reply_text("❌ No pending order found. Please start over with /start")
        return
    
    if not update.message.photo:
        await update.message.reply_text("Please send a screenshot image.")
        return
    
    photo = update.message.photo[-1]
    file_id = photo.file_id
    
    from database.db_manager import update_order_screenshot, get_order
    update_order_screenshot(current_order_id, file_id)
    order = get_order(current_order_id)
    
    if not order:
        await update.message.reply_text("Order not found.")
        return
    
    from admin.approve_reject import send_to_admin_for_approval
    from config import ADMIN_IDS
    
    print(f"👥 Admin IDs: {ADMIN_IDS}")
    
    for admin_id in ADMIN_IDS:
        print(f"📤 Sending to admin {admin_id}")
        await send_to_admin_for_approval(context.bot, admin_id, order, user, file_id)
    
    await update.message.reply_text("✅ Screenshot received.\n\nPlease wait. Admin will verify and send your VPN Key shortly.")
    context.user_data.pop('pending_order', None)