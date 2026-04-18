from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from database.db_manager import get_user_keys, get_user_orders, get_user
from config import ADMIN_IDS
from datetime import datetime

async def show_key_instruction(update: Update, context: ContextTypes.DEFAULT_TYPE, lang: str):
    text = (
        "🔑 **HOW TO ADD VPN KEY**\n\n"
        "**Outline VPN:**\n"
        "1. Download Outline app\n"
        "2. Open app, click '+'\n"
        "3. Paste your key\n"
        "4. Click Connect\n\n"
        "**Hiddify VPN:**\n"
        "1. Download Hiddify app\n"
        "2. Open app, click '+'\n"
        "3. Paste your key\n"
        "4. Click Connect"
    )
    keyboard = [[InlineKeyboardButton("🔙 Back", callback_data="back_main")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    if update.callback_query:
        await update.callback_query.message.edit_text(text, parse_mode="Markdown", reply_markup=reply_markup)
    else:
        await update.message.reply_text(text, parse_mode="Markdown", reply_markup=reply_markup)

async def show_help_menu(update: Update, context: ContextTypes.DEFAULT_TYPE, lang: str):
    keyboard = [
        [InlineKeyboardButton("📋 My Keys", callback_data="help_mykeys")],
        [InlineKeyboardButton("📜 My Orders", callback_data="help_orders")],
        [InlineKeyboardButton("🔗 Referral Link", callback_data="help_referral")],
        [InlineKeyboardButton("📞 Contact Admin", callback_data="help_contact")],
        [InlineKeyboardButton("🔙 Back", callback_data="back_main")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    text = "❓ **Help Menu**"
    if update.callback_query:
        await update.callback_query.message.edit_text(text, parse_mode="Markdown", reply_markup=reply_markup)
    else:
        await update.message.reply_text(text, parse_mode="Markdown", reply_markup=reply_markup)

async def show_my_keys(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    keys = get_user_keys(user.id)
    
    if not keys:
        text = "🔑 **No Active Keys**\n\nYou don't have any active VPN keys.\n\nBuy a VPN to get a key!"
    else:
        text = "🔑 **YOUR ACTIVE KEYS**\n\n"
        for key in keys:
            text += f"━━━━━━━━━━━━━━━━━━━━\n"
            text += f"📡 **VPN:** `{key.vpn_type.upper()}`\n"
            text += f"🔑 **Key:**\n`{key.key_value}`\n"
            if key.expiry_date:
                days_left = (key.expiry_date - datetime.now()).days
                text += f"📅 **Expires:** `{key.expiry_date.strftime('%Y-%m-%d')}`\n"
                text += f"⏳ **Days Left:** `{days_left}` days\n"
            else:
                text += f"📊 **Type:** Data limit plan (no expiry)\n"
            text += f"━━━━━━━━━━━━━━━━━━━━\n"
    
    keyboard = [[InlineKeyboardButton("🔙 Back", callback_data="main_help")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.callback_query.message.edit_text(text, parse_mode="Markdown", reply_markup=reply_markup)

async def show_my_orders(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    orders = get_user_orders(user.id)
    
    if not orders:
        text = "📜 **No Orders Found**\n\nYou haven't placed any orders yet."
    else:
        text = "📜 **YOUR ORDER HISTORY**\n\n"
        for order in orders[:10]:
            status_emoji = {"pending": "⏳", "approved": "✅", "rejected": "❌", "cancelled": "🚫"}.get(order.status, "❓")
            text += f"━━━━━━━━━━━━━━━━━━━━\n"
            text += f"📋 **Order:** `{order.order_no}`\n"
            text += f"📦 **Plan:** {order.plan_name}\n"
            text += f"💰 **Amount:** {order.final_price:,.0f} Ks\n"
            text += f"📅 **Date:** {order.created_at.strftime('%Y-%m-%d')}\n"
            text += f"📊 **Status:** {status_emoji} {order.status.upper()}\n"
            text += f"━━━━━━━━━━━━━━━━━━━━\n"
    
    keyboard = [[InlineKeyboardButton("🔙 Back", callback_data="main_help")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.callback_query.message.edit_text(text, parse_mode="Markdown", reply_markup=reply_markup)

async def contact_admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = "📞 **CONTACT ADMIN**\n\nPlease type your message below.\nAdmin will reply as soon as possible."
    keyboard = [[InlineKeyboardButton("🔙 Back", callback_data="main_help")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.callback_query.message.edit_text(text, parse_mode="Markdown", reply_markup=reply_markup)
    context.user_data['waiting_for_admin_msg'] = True

async def handle_contact_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    if context.user_data.get('waiting_for_admin_msg'):
        message_text = update.message.text
        for admin_id in ADMIN_IDS:
            await context.bot.send_message(chat_id=admin_id, text=f"📩 FROM {user.first_name} (@{user.username}):\n{message_text}\n\nReply: /reply {user.id}")
        await update.message.reply_text("✅ Message sent to admin!")
        context.user_data['waiting_for_admin_msg'] = False

async def handle_admin_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if update.effective_user.id not in ADMIN_IDS:
        await update.message.reply_text("Not authorized.")
        return
    args = context.args
    if len(args) < 2:
        await update.message.reply_text("Usage: /reply [user_id] [message]")
        return
    target_user_id = int(args[0])
    reply_message = " ".join(args[1:])
    await context.bot.send_message(chat_id=target_user_id, text=f"📩 ADMIN REPLY:\n{reply_message}")
    await update.message.reply_text(f"✅ Reply sent to {target_user_id}")