from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from database.db_manager import get_user_keys
from datetime import datetime

async def check_hiddify_expiry(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Check Hiddify VPN expiry for user"""
    user = update.effective_user
    keys = get_user_keys(user.id)
    
    # Filter only Hiddify keys with expiry date
    hiddify_keys = [k for k in keys if k.vpn_type == "hiddify" and k.expiry_date]
    
    if not hiddify_keys:
        text = "🔐 You don't have any active Hiddify VPN keys.\n\nBuy a Hiddify VPN to see expiry info."
    else:
        text = "🔐 **Hiddify VPN Expiry Info**\n\n"
        for key in hiddify_keys:
            days_left = (key.expiry_date - datetime.now()).days
            status = "✅ Active" if days_left > 0 else "❌ Expired"
            
            # Try to get plan name from order
            from database.db_manager import get_order
            order = get_order(key.order_id)
            plan_name = order.plan_name if order else "Hiddify"
            
            text += f"📌 Plan: {plan_name}\n"
            text += f"📅 Expiry: {key.expiry_date.strftime('%Y-%m-%d')}\n"
            text += f"⏳ Days Left: {max(0, days_left)} days\n"
            text += f"📊 Status: {status}\n"
            text += "─" * 20 + "\n"
    
    keyboard = [[InlineKeyboardButton("🔙 Back", callback_data="main_help")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    if update.callback_query:
        await update.callback_query.message.edit_text(text, parse_mode="Markdown", reply_markup=reply_markup)
    else:
        await update.message.reply_text(text, parse_mode="Markdown", reply_markup=reply_markup)