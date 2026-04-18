import sys
import os
import warnings

from telegram.warnings import PTBUserWarning
warnings.filterwarnings("ignore", message=".*per_message=False.*", category=PTBUserWarning)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from telegram import Update
from telegram.ext import (
    Application, CommandHandler, MessageHandler, 
    CallbackQueryHandler, ConversationHandler, filters, ContextTypes
)
from config import BOT_TOKEN, ADMIN_IDS
from handlers.start import start_command, language_selection, LANG_SELECTION
from handlers.user import show_main_menu, handle_main_menu
from handlers.buy_vpn import show_outline_plans, show_hiddify_plans, show_vpn_selection
from handlers.payment import show_payment_methods, show_payment_info, handle_screenshot
from handlers.help_menu import (
    handle_contact_message, handle_admin_reply, show_my_keys, 
    show_my_orders, contact_admin, show_key_instruction, show_help_menu,
    show_faq, show_faq_answer, show_language_selection, change_language_from_help
)
from handlers.referral import show_referral_info
from handlers.expiry_check import check_hiddify_expiry
from handlers.usage_stats import show_usage_stats
from handlers.invoice import show_invoice, download_invoice
from handlers.feedback import handle_rating
from handlers.server_status import show_server_status, refresh_server_status
from admin.admin_panel import admin_panel, handle_admin_callback, show_pending_order_detail, handle_pending_navigation
from admin.approve_reject import (
    handle_approve_reject, receive_hiddify_key, ask_for_hiddify_key
)
from scheduler.jobs import start_scheduler, handle_feedback
from database.init_db import init_database

init_database()

async def handle_broadcast_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id not in ADMIN_IDS:
        return
    if context.user_data.get('broadcast_mode'):
        message_text = update.message.text
        from database.db_manager import get_session
        from database.models import User
        session = get_session()
        users = session.query(User).all()
        session.close()
        success_count = 0
        fail_count = 0
        for user in users:
            try:
                await context.bot.send_message(chat_id=user.user_id, text=message_text)
                success_count += 1
            except:
                fail_count += 1
        context.user_data['broadcast_mode'] = False
        await update.message.reply_text(
            f"✅ Broadcast completed!\n\n📤 Sent to: {success_count} users\n❌ Failed: {fail_count} users"
        )

async def handle_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data
    user = update.effective_user
    
    from database.db_manager import get_user
    db_user = get_user(user.id)
    lang = db_user.language if db_user else "en"
    
    if data.startswith("approve_order_") or data.startswith("reject_order_"):
        await handle_approve_reject(update, context)
        return
    
    if data.startswith("enter_key_"):
        await ask_for_hiddify_key(update, context)
        return
    
    if data.startswith("admin_"):
        await handle_admin_callback(update, context)
        return
    
    if data == "main_buy":
        await show_vpn_selection(update, context, lang)
        return
    elif data == "main_howto":
        await show_key_instruction(update, context, lang)
        return
    elif data == "main_help":
        await show_help_menu(update, context, lang)
        return
    
    elif data == "help_mykeys":
        await show_my_keys(update, context)
        return
    elif data == "help_orders":
        await show_my_orders(update, context)
        return
    elif data == "help_usage":
        await show_usage_stats(update, context)
        return
    elif data == "help_invoice":
        await show_invoice(update, context)
        return
    elif data == "help_contact":
        await contact_admin(update, context)
        return
    elif data == "help_referral":
        await show_referral_info(update, context)
        return
    elif data == "help_hiddify_expiry":
        await check_hiddify_expiry(update, context)
        return
    elif data == "help_faq":
        await show_faq(update, context)
        return
    elif data == "faq_add_key":
        await show_faq_answer(update, context, "how to add key")
        return
    elif data == "faq_payment":
        await show_faq_answer(update, context, "payment method")
        return
    elif data == "faq_refund":
        await show_faq_answer(update, context, "refund policy")
        return
    elif data == "faq_speed":
        await show_faq_answer(update, context, "speed issue")
        return
    elif data == "faq_expired":
        await show_faq_answer(update, context, "expired key")
        return
    elif data == "help_language":
        await show_language_selection(update, context)
        return
    elif data == "help_lang_en" or data == "help_lang_my":
        await change_language_from_help(update, context)
        return
    
    elif data == "back_main":
        await show_main_menu(update, context, user.id, lang)
        return
    
    elif data == "cancel_order":
        context.user_data.pop('pending_order', None)
        context.user_data.pop('current_order_id', None)
        context.user_data.pop('current_order_no', None)
        
        from database.db_manager import get_session
        from database.models import Order
        session = get_session()
        pending_orders = session.query(Order).filter(
            Order.user_id == user.id,
            Order.status == "pending"
        ).all()
        for order in pending_orders:
            order.status = "cancelled"
        session.commit()
        session.close()
        
        await query.message.reply_text("✅ Your pending order has been cancelled.\n\nYou can start a new purchase anytime.")
        await show_main_menu(update, context, user.id, lang)
        return
    
    elif data == "vpn_outline":
        await show_outline_plans(update, context, lang, user.id)
        return
    elif data == "vpn_hiddify":
        await show_hiddify_plans(update, context, lang, user.id)
        return
    
    elif data.startswith("plan_outline_"):
        plan_name = data.replace("plan_outline_", "")
        from config import OUTLINE_PLANS
        price = OUTLINE_PLANS[plan_name]["price"]
        await show_payment_methods(update, context, lang, "outline", plan_name, price)
        return
    elif data.startswith("plan_hiddify_"):
        plan_name = data.replace("plan_hiddify_", "")
        from config import HIDDIFY_PLANS
        price = HIDDIFY_PLANS[plan_name]["price"]
        await show_payment_methods(update, context, lang, "hiddify", plan_name, price)
        return
    
    elif data == "pay_kpay":
        await show_payment_info(update, context, lang, "kpay")
        return
    elif data == "pay_wavepay":
        await show_payment_info(update, context, lang, "wavepay")
        return
    
    elif data == "back_vpn_selection":
        await show_vpn_selection(update, context, lang)
        return
    elif data == "back_outline_plans":
        await show_outline_plans(update, context, lang, user.id)
        return
    elif data == "back_hiddify_plans":
        await show_hiddify_plans(update, context, lang, user.id)
        return
    
    elif data == "admin_pending_next" or data == "admin_pending_prev":
        await handle_pending_navigation(update, context)
        return
    
    elif data == "refresh_status":
        await refresh_server_status(update, context)
        return
    
    elif data.startswith("download_invoice_"):
        await download_invoice(update, context)
        return
    
    elif data == "rate_now":
        await query.message.reply_text("Please send a number 1-5 to rate our service.")
        return
    
    else:
        print(f"Unknown callback: {data}")
        await query.message.edit_text("Unknown command.")

def main():
    app = Application.builder().token(BOT_TOKEN).build()
    
    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("start", start_command)],
        states={LANG_SELECTION: [CallbackQueryHandler(language_selection, pattern="^lang_")]},
        fallbacks=[]
    )
    app.add_handler(conv_handler)
    
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_broadcast_message), group=1)
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, receive_hiddify_key), group=2)
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_contact_message), group=3)
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_main_menu), group=4)
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_feedback), group=5)
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_rating), group=6)
    
    app.add_handler(MessageHandler(filters.PHOTO, handle_screenshot))
    app.add_handler(CallbackQueryHandler(handle_callback))
    
    app.add_handler(CommandHandler("admin", admin_panel))
    app.add_handler(CommandHandler("reply", handle_admin_reply))
    
    start_scheduler(app)
    
    print("🤖 VPN Store Bot is running...")
    app.run_polling(allowed_updates=["message", "callback_query"])

if __name__ == "__main__":
    main()