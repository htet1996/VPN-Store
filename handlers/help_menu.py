from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from database.db_manager import get_user_keys, get_user_orders, get_user
from config import ADMIN_IDS

async def show_key_instruction(update: Update, context: ContextTypes.DEFAULT_TYPE, lang: str):
    """Show VPN key installation instructions for both Outline and Hiddify"""
    
    text = (
        "🔑 **VPN KEY INSTALLATION GUIDE** 🔑\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "📡 **OUTLINE VPN** 📡\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
        "**📱 Android:**\n"
        "1. Download 'Outline' from Play Store\n"
        "2. Open the app\n"
        "3. Tap '+' or 'Add Server'\n"
        "4. Paste your VPN Key\n"
        "5. Tap Connect\n\n"
        "**🍎 iOS (iPhone/iPad):**\n"
        "1. Download 'Outline' from App Store\n"
        "2. Open the app\n"
        "3. Tap '+' or 'Add Server'\n"
        "4. Paste your VPN Key\n"
        "5. Tap Connect\n\n"
        "**💻 Windows / Mac / Linux:**\n"
        "1. Download from outlinevpn.com\n"
        "2. Install and open\n"
        "3. Click '+' or 'Add Server'\n"
        "4. Paste your VPN Key\n"
        "5. Click Connect\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "🔐 **HIDDIFY VPN** 🔐\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n"
        "**📱 Android:**\n"
        "1. Download 'Hiddify' from Play Store\n"
        "   (or from hiddify.com)\n"
        "2. Open the app\n"
        "3. Tap '+' or 'Add Profile'\n"
        "4. Select 'Subscription' or 'Manual'\n"
        "5. Paste your VPN Key\n"
        "6. Tap 'Add' then 'Connect'\n\n"
        "**🍎 iOS (iPhone/iPad):**\n"
        "1. Download 'Hiddify' from App Store\n"
        "2. Open the app\n"
        "3. Tap '+' or 'Add Profile'\n"
        "4. Paste your VPN Key\n"
        "5. Tap 'Save' then 'Connect'\n\n"
        "**💻 Windows / Mac / Linux:**\n"
        "1. Download from hiddify.com\n"
        "2. Install and open\n"
        "3. Click 'Add Profile'\n"
        "4. Paste your VPN Key\n"
        "5. Click 'Connect'\n\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
        "⚠️ **Tips:**\n"
        "• Long press on key to copy\n"
        "• If connection fails, try changing server\n"
        "• Contact admin if you need help\n\n"
        "✅ **Enjoy secure & fast browsing!**"
    )
    
    keyboard = [
        [InlineKeyboardButton("🛒 Buy VPN", callback_data="main_buy")],
        [InlineKeyboardButton("🔙 Back", callback_data="back_main")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    if update.callback_query:
        await update.callback_query.message.edit_text(text, parse_mode="Markdown", reply_markup=reply_markup)
    else:
        await update.message.reply_text(text, parse_mode="Markdown", reply_markup=reply_markup)

async def show_help_menu(update: Update, context: ContextTypes.DEFAULT_TYPE, lang: str):
    """Show help menu"""
    keyboard = [
        [InlineKeyboardButton("📋 My Keys", callback_data="help_mykeys")],
        [InlineKeyboardButton("📜 My Orders", callback_data="help_orders")],
        [InlineKeyboardButton("🔐 Hiddify Expiry", callback_data="help_hiddify_expiry")],
        [InlineKeyboardButton("🔗 Referral Link", callback_data="help_referral")],
        [InlineKeyboardButton("📞 Contact Admin", callback_data="help_contact")],
        [InlineKeyboardButton("🔙 Back", callback_data="back_main")]
    ]
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    text = "❓ **Help Menu**\n\nSelect an option below:"
    
    if update.callback_query:
        await update.callback_query.message.edit_text(text, parse_mode="Markdown", reply_markup=reply_markup)
    else:
        await update.message.reply_text(text, parse_mode="Markdown", reply_markup=reply_markup)

async def show_my_keys(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show user's active keys"""
    user = update.effective_user
    keys = get_user_keys(user.id)
    
    if not keys:
        text = "🔑 **No Active Keys**\n\nYou don't have any active VPN keys.\n\nBuy a VPN to get a key!\n\n➡️ /start"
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
    """Show user's order history"""
    from datetime import datetime
    user = update.effective_user
    orders = get_user_orders(user.id)
    
    if not orders:
        text = "📜 **No Orders Found**\n\nYou haven't placed any orders yet.\n\nBuy a VPN to get started!\n\n➡️ /start"
    else:
        text = "📜 **YOUR ORDER HISTORY**\n\n"
        for order in orders[:10]:
            status_emoji = {
                "pending": "⏳",
                "approved": "✅",
                "rejected": "❌",
                "cancelled": "🚫"
            }.get(order.status, "❓")
            
            text += f"━━━━━━━━━━━━━━━━━━━━\n"
            text += f"📋 **Order:** `{order.order_no}`\n"
            text += f"📦 **Plan:** {order.plan_name}\n"
            text += f"💰 **Amount:** {order.final_price:,.0f} Ks\n"
            text += f"📅 **Date:** {order.created_at.strftime('%Y-%m-%d %H:%M')}\n"
            text += f"📊 **Status:** {status_emoji} {order.status.upper()}\n"
            text += f"━━━━━━━━━━━━━━━━━━━━\n"
    
    keyboard = [[InlineKeyboardButton("🔙 Back", callback_data="main_help")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.callback_query.message.edit_text(text, parse_mode="Markdown", reply_markup=reply_markup)

async def contact_admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Contact admin - ask for message"""
    user = update.effective_user
    
    text = "📞 **CONTACT ADMIN**\n\nPlease type your message below.\nAdmin will reply as soon as possible.\n\n_Type /cancel to cancel._"
    
    keyboard = [[InlineKeyboardButton("🔙 Back", callback_data="main_help")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.callback_query.message.edit_text(text, parse_mode="Markdown", reply_markup=reply_markup)
    context.user_data['waiting_for_admin_msg'] = True
    print(f"User {user.id} entered contact mode")

async def handle_contact_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle user's message to admin"""
    user = update.effective_user
    message_text = update.message.text
    
    print(f"handle_contact_message called for user {user.id}")
    print(f"waiting_for_admin_msg: {context.user_data.get('waiting_for_admin_msg')}")
    
    # Check if user is in contact mode
    if context.user_data.get('waiting_for_admin_msg'):
        print(f"Sending message to admin from user {user.id}")
        
        # Forward to admin
        for admin_id in ADMIN_IDS:
            try:
                await context.bot.send_message(
                    chat_id=admin_id,
                    text=f"📩 **NEW MESSAGE FROM USER**\n\n"
                         f"🆔 **User ID:** `{user.id}`\n"
                         f"👤 **Username:** @{user.username if user.username else 'N/A'}\n"
                         f"📛 **Name:** {user.first_name}\n\n"
                         f"💬 **Message:**\n{message_text}\n\n"
                         f"📝 **Reply:** `/reply {user.id} [your message]`",
                    parse_mode="Markdown"
                )
                print(f"Message sent to admin {admin_id}")
            except Exception as e:
                print(f"Failed to send to admin {admin_id}: {e}")
        
        await update.message.reply_text("✅ **Message Sent!**\n\nYour message has been sent to admin.\nYou will receive a reply shortly.")
        context.user_data['waiting_for_admin_msg'] = False
    else:
        # Not in contact mode, show main menu
        print(f"User {user.id} not in contact mode, showing main menu")
        from handlers.user import show_main_menu
        from database.db_manager import get_user
        db_user = get_user(user.id)
        lang = db_user.language if db_user else "en"
        await show_main_menu(update, context, user.id, lang)

async def handle_admin_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle admin reply to user"""
    user_id = update.effective_user.id
    
    # Check if admin
    if user_id not in ADMIN_IDS:
        await update.message.reply_text("⛔ You are not authorized.")
        return
    
    # Parse command: /reply 123456789 Your message here
    args = context.args
    if len(args) < 2:
        await update.message.reply_text(
            "📝 **Usage:** `/reply [user_id] [message]`\n\n"
            "Example: `/reply 123456789 Hello, your VPN is ready!`",
            parse_mode="Markdown"
        )
        return
    
    target_user_id = int(args[0])
    reply_message = " ".join(args[1:])
    
    try:
        await context.bot.send_message(
            chat_id=target_user_id,
            text=f"📩 **ADMIN REPLY**\n\n{reply_message}\n\n_This is an automated reply from admin._",
            parse_mode="Markdown"
        )
        await update.message.reply_text(f"✅ **Reply sent to user** `{target_user_id}`", parse_mode="Markdown")
    except Exception as e:
        await update.message.reply_text(f"❌ Failed to send reply: {e}")