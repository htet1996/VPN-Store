import sys
import os
import warnings

# Filter warnings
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
    show_my_orders, contact_admin, show_key_instruction, show_help_menu
)
from handlers.referral import show_referral_info
from handlers.expiry_check import check_hiddify_expiry
from admin.admin_panel import admin_panel, handle_admin_callback, show_pending_order_detail, handle_pending_navigation
from admin.approve_reject import (
    handle_approve_reject, receive_hiddify_key, ask_for_hiddify_key
)
from scheduler.jobs import start_scheduler, handle_feedback
from database.init_db import init_database

# Initialize database first
init_database()

async def handle_broadcast_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle broadcast message from admin"""
    user_id = update.effective_user.id
    
    # Check if admin
    if user_id not in ADMIN_IDS:
        return
    
    # Check if in broadcast mode
    if context.user_data.get('broadcast_mode'):
        message_text = update.message.text
        
        # Get all users from database
        from database.db_manager import get_session
        from database.models import User
        
        session = get_session()
        users = session.query(User).all()
        session.close()
        
        success_count = 0
        fail_count = 0
        
        # Send to all users
        for user in users:
            try:
                await context.bot.send_message(chat_id=user.user_id, text=message_text)
                success_count += 1
            except:
                fail_count += 1
        
        # Clear broadcast mode
        context.user_data['broadcast_mode'] = False
        
        # Confirm to admin
        await update.message.reply_text(
            f"✅ Broadcast completed!\n\n"
            f"📤 Sent to: {success_count} users\n"
            f"❌ Failed: {fail_count} users"
        )

async def handle_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle all callback queries"""
    query = update.callback_query
    await query.answer()
    
    data = query.data
    user = update.effective_user
    
    from database.db_manager import get_user
    db_user = get_user(user.id)
    lang = db_user.language if db_user else "en"
    
    # IMPORTANT: Approve/Reject must be FIRST
    if data.startswith("approve_order_") or data.startswith("reject_order_"):
        from admin.approve_reject import handle_approve_reject
        await handle_approve_reject(update, context)
        return
    
    # Enter Hiddify key callback
    if data.startswith("enter_key_"):
        await ask_for_hiddify_key(update, context)
        return
    
    # Admin callbacks
    if data.startswith("admin_"):
        await handle_admin_callback(update, context)
        return
    
    # Main menu callbacks
    if data == "main_buy":
        await show_vpn_selection(update, context, lang)
        return
    
    elif data == "main_howto":
        await show_key_instruction(update, context, lang)
        return
    
    elif data == "main_help":
        await show_help_menu(update, context, lang)
        return
    
    # Help menu callbacks
    elif data == "help_mykeys":
        await show_my_keys(update, context)
        return
    
    elif data == "help_orders":
        await show_my_orders(update, context)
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
    
    # Back button
    elif data == "back_main":
        await show_main_menu(update, context, user.id, lang)
        return
    
    # Cancel order - clear all pending data
    elif data == "cancel_order":
        # Clear all user data related to pending order
        context.user_data.pop('pending_order', None)
        context.user_data.pop('current_order_id', None)
        context.user_data.pop('current_order_no', None)
        
        # Update database if there's a pending order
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
        
        # Confirm to user
        await query.message.reply_text(
            "✅ Your pending order has been cancelled.\n\n"
            "You can start a new purchase anytime."
        )
        await show_main_menu(update, context, user.id, lang)
        return
    
    # VPN Selection
    elif data == "vpn_outline":
        await show_outline_plans(update, context, lang, user.id)
        return
    
    elif data == "vpn_hiddify":
        await show_hiddify_plans(update, context, lang, user.id)
        return
    
    # Plan selection - Outline
    elif data.startswith("plan_outline_"):
        plan_name = data.replace("plan_outline_", "")
        from config import OUTLINE_PLANS
        price = OUTLINE_PLANS[plan_name]["price"]
        await show_payment_methods(update, context, lang, "outline", plan_name, price)
        return
    
    # Plan selection - Hiddify
    elif data.startswith("plan_hiddify_"):
        plan_name = data.replace("plan_hiddify_", "")
        from config import HIDDIFY_PLANS
        price = HIDDIFY_PLANS[plan_name]["price"]
        await show_payment_methods(update, context, lang, "hiddify", plan_name, price)
        return
    
    # Payment methods
    elif data == "pay_kpay":
        await show_payment_info(update, context, lang, "kpay")
        return
    
    elif data == "pay_wavepay":
        await show_payment_info(update, context, lang, "wavepay")
        return
    
    # Back to VPN selection
    elif data == "back_vpn_selection":
        await show_vpn_selection(update, context, lang)
        return
    
    elif data == "back_outline_plans":
        await show_outline_plans(update, context, lang, user.id)
        return
    
    elif data == "back_hiddify_plans":
        await show_hiddify_plans(update, context, lang, user.id)
        return
    
    # Pending orders navigation
    elif data == "admin_pending_next" or data == "admin_pending_prev":
        await handle_pending_navigation(update, context)
        return
    
    else:
        msg = "Unknown command."
        await query.message.edit_text(msg)

def main():
    # Create bot application
    app = Application.builder().token(BOT_TOKEN).build()
    
    # Conversation handler for /start
    conv_handler = ConversationHandler(
        entry_points=[CommandHandler("start", start_command)],
        states={
            LANG_SELECTION: [CallbackQueryHandler(language_selection, pattern="^lang_")],
        },
        fallbacks=[]
    )
    app.add_handler(conv_handler)
    
    # Broadcast message handler (must be BEFORE general text handler)
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_broadcast_message), group=1)
    
    # Hiddify key entry handler (must be BEFORE general text handler)
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, receive_hiddify_key), group=2)
    
    # Contact message handler (must be BEFORE main menu handler)
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_contact_message), group=3)
    
    # Main menu text handler (for unexpected text - lowest priority)
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_main_menu), group=4)
    
    # Feedback handler
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_feedback), group=5)
    
    # Screenshot handler
    app.add_handler(MessageHandler(filters.PHOTO, handle_screenshot))
    
    # Callback query handler
    app.add_handler(CallbackQueryHandler(handle_callback))
    
    # Admin handlers
    app.add_handler(CommandHandler("admin", admin_panel))
    app.add_handler(CommandHandler("reply", handle_admin_reply))
    
    # Start scheduler
    start_scheduler(app)
    
    # Start bot
    print("🤖 VPN Store Bot is running...")
    app.run_polling(allowed_updates=["message", "callback_query"])

if __name__ == "__main__":
    main()