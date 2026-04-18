from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from database.db_manager import get_user, get_user_by_referral_code, save_referral_usage, get_referral_discount
from config import REFERRAL_DISCOUNT_PERCENT
import hashlib

async def show_referral_info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show referral info and link to user"""
    user = update.effective_user
    db_user = get_user(user.id)
    
    if not db_user:
        await update.message.reply_text("User not found. Please /start")
        return
    
    # Generate referral link
    bot_username = context.bot.username
    referral_link = f"https://t.me/{bot_username}?start=ref_{db_user.referral_code}"
    
    # Count how many users this user referred
    from database.db_manager import get_session
    from database.models import User
    session = get_session()
    referred_count = session.query(User).filter(User.referred_by == user.id).count()
    session.close()
    
    text = (
        f"🔗 **REFERRAL PROGRAM**\n\n"
        f"Invite friends and get {REFERRAL_DISCOUNT_PERCENT}% OFF!\n\n"
        f"**How it works:**\n"
        f"• Share your unique link with friends\n"
        f"• When they sign up and buy, you get {REFERRAL_DISCOUNT_PERCENT}% OFF on ALL your purchases\n"
        f"• Your friend gets {REFERRAL_DISCOUNT_PERCENT}% OFF on their FIRST purchase\n\n"
        f"**Your Referral Link:**\n"
        f"<code>{referral_link}</code>\n\n"
        f"**Your Stats:**\n"
        f"👥 Friends referred: {referred_count}\n"
        f"🎉 Discount: {REFERRAL_DISCOUNT_PERCENT}% OFF on all your purchases\n\n"
        f"Share this link with your friends!"
    )
    
    keyboard = [
        [InlineKeyboardButton("📤 Share Link", url=f"https://t.me/share/url?url={referral_link}&text=Get VPN with discount!")],
        [InlineKeyboardButton("🔙 Back", callback_data="main_help")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    if update.callback_query:
        await update.callback_query.message.edit_text(text, parse_mode="HTML", reply_markup=reply_markup)
    else:
        await update.message.reply_text(text, parse_mode="HTML", reply_markup=reply_markup)