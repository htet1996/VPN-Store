from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from database.db_manager import get_user

async def show_main_menu(update: Update, context: ContextTypes.DEFAULT_TYPE, user_id: int, language: str):
    """Show main menu to user with inline buttons"""
    text = "🎉 Welcome!\n\nPlease select a service from the menu below."
    
    keyboard = [
        [InlineKeyboardButton("🛒 Buy VPN", callback_data="main_buy")],
        [InlineKeyboardButton("🔑 How to Add VPN Key", callback_data="main_howto")],
        [InlineKeyboardButton("❓ Help", callback_data="main_help")],
        [InlineKeyboardButton("❌ Cancel Current Order", callback_data="cancel_order")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    # Check if it's a callback or new message
    if update.callback_query:
        await update.callback_query.message.edit_text(text, reply_markup=reply_markup)
    else:
        await update.message.reply_text(text, reply_markup=reply_markup)

async def handle_main_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle unexpected text messages - send to main menu"""
    user = update.effective_user
    db_user = get_user(user.id)
    lang = db_user.language if db_user else "en"
    
    text = "Please use the buttons below."
    
    keyboard = [
        [InlineKeyboardButton("🛒 Buy VPN", callback_data="main_buy")],
        [InlineKeyboardButton("🔑 How to Add VPN Key", callback_data="main_howto")],
        [InlineKeyboardButton("❓ Help", callback_data="main_help")],
        [InlineKeyboardButton("❌ Cancel Current Order", callback_data="cancel_order")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(text, reply_markup=reply_markup)