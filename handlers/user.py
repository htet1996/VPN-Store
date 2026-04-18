from telegram import Update
from telegram.ext import ContextTypes
from keyboards.reply_buttons import get_main_menu
from database.db_manager import get_user
from utils.translations import get_text

async def show_main_menu(update: Update, context: ContextTypes.DEFAULT_TYPE, user_id: int, language: str):
    if update.callback_query:
        try:
            await update.callback_query.message.delete()
        except:
            pass
        await update.callback_query.message.reply_text(
            get_text("main_menu", language),
            parse_mode="Markdown",
            reply_markup=get_main_menu(language)
        )
    else:
        await update.message.reply_text(
            get_text("main_menu", language),
            parse_mode="Markdown",
            reply_markup=get_main_menu(language)
        )

async def handle_main_menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    db_user = get_user(user.id)
    lang = db_user.language if db_user else "en"
    
    await update.message.reply_text(
        get_text("please_use_buttons", lang),
        parse_mode="Markdown",
        reply_markup=get_main_menu(lang)
    )