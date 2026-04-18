from telegram import Update
from telegram.ext import ContextTypes, ConversationHandler
from keyboards.reply_buttons import get_language_selection, get_main_menu
from database.db_manager import create_user, get_user, update_user_language

# No more language selection - default to English
LANG_SELECTION = 1

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle /start command - no language selection, direct to menu"""
    user = update.effective_user
    
    # Check if user exists
    existing_user = get_user(user.id)
    
    if not existing_user:
        # Create user with default English language
        import hashlib
        referral_code = hashlib.md5(f"{user.id}_{user.username}_{user.first_name}".encode()).hexdigest()[:8]
        
        create_user(
            user_id=user.id,
            username=user.username,
            first_name=user.first_name,
            language="en",  # Default to English
            referral_code=referral_code
        )
        
        # Handle referral if any
        args = context.args
        if args and args[0].startswith("ref_"):
            referrer_code = args[0].replace("ref_", "")
            from database.db_manager import apply_referral
            apply_referral(user.id, referrer_code)
        
        # Welcome message
        welcome_msg = (
            "🎉 Welcome to VPN Store Bot!\n\n"
            "You can buy VPN subscriptions and manage your keys here.\n\n"
            "Please select a service from the menu below."
        )
    else:
        # Existing user
        welcome_msg = (
            "🎉 Welcome back!\n\n"
            "Please select a service from the menu below."
        )
    
    # Show main menu directly
    from handlers.user import show_main_menu
    await show_main_menu(update, context, user.id, existing_user.language if existing_user else "en")
    
    return ConversationHandler.END

async def language_selection(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Keep for compatibility but not used"""
    pass