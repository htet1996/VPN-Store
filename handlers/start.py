from telegram import Update
from telegram.ext import ContextTypes, ConversationHandler
from keyboards.reply_buttons import get_language_selection
from database.db_manager import create_user, get_user, update_user_language
from utils.translations import get_text

LANG_SELECTION = 1

async def start_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    existing_user = get_user(user.id)
    
    if not existing_user:
        await update.message.reply_text(
            get_text("select_language", "en"),
            parse_mode="Markdown",
            reply_markup=get_language_selection()
        )
        return LANG_SELECTION
    else:
        lang = existing_user.language if existing_user.language else "en"
        from handlers.user import show_main_menu
        await show_main_menu(update, context, user.id, lang)
        return ConversationHandler.END

async def language_selection(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    user = update.effective_user
    data = query.data
    
    if data == "lang_my":
        lang = "my"
    else:
        lang = "en"
    
    import hashlib
    referral_code = hashlib.md5(f"{user.id}_{user.username}_{user.first_name}".encode()).hexdigest()[:8]
    
    existing_user = get_user(user.id)
    if not existing_user:
        create_user(
            user_id=user.id,
            username=user.username,
            first_name=user.first_name,
            language=lang,
            referral_code=referral_code
        )
        
        args = context.args
        if args and args[0].startswith("ref_"):
            referrer_code = args[0].replace("ref_", "")
            from database.db_manager import apply_referral
            apply_referral(user.id, referrer_code)
    else:
        update_user_language(user.id, lang)
    
    await query.message.delete()
    
    from handlers.user import show_main_menu
    await show_main_menu(update, context, user.id, lang)
    
    return ConversationHandler.END