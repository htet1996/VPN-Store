from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from database.db_manager import get_order, get_user
from datetime import datetime
import io

async def show_invoice(update: Update, context: ContextTypes.DEFAULT_TYPE, order_id: int = None):
    """Show invoice for an order"""
    user = update.effective_user
    
    if order_id is None:
        from database.db_manager import get_session
        from database.models import Order
        session = get_session()
        order = session.query(Order).filter(
            Order.user_id == user.id,
            Order.status == "approved"
        ).order_by(Order.approved_at.desc()).first()
        session.close()
    else:
        order = get_order(order_id)
    
    if not order:
        # Use callback_query if available
        if update.callback_query:
            await update.callback_query.message.reply_text("Order not found.")
        else:
            await update.message.reply_text("Order not found.")
        return
    
    db_user = get_user(order.user_id)
    lang = db_user.language if db_user else "en"
    
    if lang == "my":
        invoice_text = (
            f"🧾 *ငွေတောင်းခံလွှာ / INVOICE*\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"📋 *အော်ဒါအမှတ်:* `{order.order_no}`\n"
            f"📅 *ရက်စွဲ:* {order.created_at.strftime('%Y-%m-%d %H:%M')}\n"
            f"👤 *အမည်:* {db_user.first_name if db_user else 'N/A'}\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"📦 *Plan:* {order.plan_name}\n"
            f"💰 *ပမာဏ:* {order.final_price:,.0f} Ks\n"
            f"💳 *ငွေပေးချေနည်း:* {order.payment_method.upper()}\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"📊 *အခြေအနေ:* {order.status.upper()}\n"
            f"📅 *အတည်ပြုရက်:* {order.approved_at.strftime('%Y-%m-%d') if order.approved_at else 'N/A'}\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"*ကျေးဇူးတင်ပါသည်။*"
        )
    else:
        invoice_text = (
            f"🧾 *INVOICE*\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
            f"📋 *Order No:* `{order.order_no}`\n"
            f"📅 *Date:* {order.created_at.strftime('%Y-%m-%d %H:%M')}\n"
            f"👤 *Name:* {db_user.first_name if db_user else 'N/A'}\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"📦 *Plan:* {order.plan_name}\n"
            f"💰 *Amount:* {order.final_price:,.0f} Ks\n"
            f"💳 *Payment:* {order.payment_method.upper()}\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"📊 *Status:* {order.status.upper()}\n"
            f"📅 *Approved:* {order.approved_at.strftime('%Y-%m-%d') if order.approved_at else 'N/A'}\n"
            f"━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
            f"*Thank you!*"
        )
    
    keyboard = [
        [InlineKeyboardButton("📥 Download as Text", callback_data=f"download_invoice_{order.id}")],
        [InlineKeyboardButton("🔙 Back", callback_data="main_help")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    if update.callback_query:
        await update.callback_query.message.edit_text(invoice_text, parse_mode="Markdown", reply_markup=reply_markup)
    else:
        await update.message.reply_text(invoice_text, parse_mode="Markdown", reply_markup=reply_markup)

async def download_invoice(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Download invoice as text file"""
    query = update.callback_query
    await query.answer()
    
    data = query.data
    order_id = int(data.replace("download_invoice_", ""))
    
    order = get_order(order_id)
    if not order:
        await query.message.reply_text("Order not found.")
        return
    
    db_user = get_user(order.user_id)
    
    invoice_content = f"""
VPN STORE INVOICE
================================

Order No: {order.order_no}
Date: {order.created_at.strftime('%Y-%m-%d %H:%M:%S')}
Customer: {db_user.first_name if db_user else 'N/A'} (@{db_user.username if db_user else 'N/A'})

--------------------------------
Plan: {order.plan_name}
Amount: {order.final_price:,.0f} Ks
Payment Method: {order.payment_method.upper()}
Status: {order.status.upper()}
Approved Date: {order.approved_at.strftime('%Y-%m-%d') if order.approved_at else 'N/A'}
--------------------------------

Thank you for using VPN Store!
    """
    
    file = io.BytesIO(invoice_content.encode('utf-8'))
    
    await query.message.reply_document(
        document=file,
        filename=f"invoice_{order.order_no}.txt",
        caption=f"🧾 Invoice for order {order.order_no}"
    )