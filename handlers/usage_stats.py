from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from database.db_manager import get_user_keys, get_user_orders, get_user
from datetime import datetime

async def show_usage_stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    db_user = get_user(user.id)
    lang = db_user.language if db_user else "en"
    
    keys = get_user_keys(user.id)
    orders = get_user_orders(user.id)
    
    total_spent = sum(order.final_price for order in orders if order.status == "approved")
    active_keys = len([k for k in keys if k.is_active])
    expired_keys = len([k for k in keys if k.expiry_date and k.expiry_date < datetime.now()])
    
    if lang == "my":
        text = (
            "📊 *သင်၏ အသုံးပြုမှု စာရင်းအင်း*\n\n"
            f"🔑 *သက်ဝင် Keys:* {active_keys}\n"
            f"⏰ *သက်တမ်းကုန် Keys:* {expired_keys}\n"
            f"💰 *စုစုပေါင်းသုံးစွဲမှု:* {total_spent:,.0f} Ks\n"
            f"📦 *စုစုပေါင်း Orders:* {len(orders)}\n\n"
            f"📡 *Outline Keys:* {len([k for k in keys if k.vpn_type == 'outline'])}\n"
            f"🔐 *Hiddify Keys:* {len([k for k in keys if k.vpn_type == 'hiddify'])}"
        )
    else:
        text = (
            "📊 *Your Usage Statistics*\n\n"
            f"🔑 *Active Keys:* {active_keys}\n"
            f"⏰ *Expired Keys:* {expired_keys}\n"
            f"💰 *Total Spent:* {total_spent:,.0f} Ks\n"
            f"📦 *Total Orders:* {len(orders)}\n\n"
            f"📡 *Outline Keys:* {len([k for k in keys if k.vpn_type == 'outline'])}\n"
            f"🔐 *Hiddify Keys:* {len([k for k in keys if k.vpn_type == 'hiddify'])}"
        )
    
    keyboard = [[InlineKeyboardButton("🔙 Back", callback_data="main_help")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    if update.callback_query:
        await update.callback_query.message.edit_text(text, parse_mode="Markdown", reply_markup=reply_markup)
    else:
        await update.message.reply_text(text, parse_mode="Markdown", reply_markup=reply_markup)