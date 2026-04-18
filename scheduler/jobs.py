from datetime import datetime, timedelta
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from apscheduler.triggers.interval import IntervalTrigger
from telegram import Update
from telegram.ext import ContextTypes
from database.db_manager import get_session
from database.models import Order, Key, User
from config import PENDING_ORDER_MINUTES, EXPIRE_NOTIFY_HOURS, FEEDBACK_DAYS

scheduler = AsyncIOScheduler()

async def auto_cancel_pending_orders(context: ContextTypes.DEFAULT_TYPE):
    """Auto cancel orders that are pending for more than X minutes"""
    session = get_session()
    try:
        cutoff_time = datetime.now() - timedelta(minutes=PENDING_ORDER_MINUTES)
        
        pending_orders = session.query(Order).filter(
            Order.status == "pending",
            Order.created_at <= cutoff_time
        ).all()
        
        for order in pending_orders:
            order.status = "cancelled"
            
            # Notify user
            try:
                await context.bot.send_message(
                    chat_id=order.user_id,
                    text=f"❌ Your order #{order.order_no} has been automatically cancelled.\n\n"
                         f"Reason: No screenshot received within {PENDING_ORDER_MINUTES} minutes.\n\n"
                         f"Please start a new purchase with /start"
                )
            except:
                pass
        
        session.commit()
        if pending_orders:
            print(f"🕐 Auto-cancelled {len(pending_orders)} pending orders")
    finally:
        session.close()

async def check_expiry_notifications(context: ContextTypes.DEFAULT_TYPE):
    """Send expiry notifications 24 hours before key expires"""
    session = get_session()
    try:
        tomorrow = datetime.now() + timedelta(hours=EXPIRE_NOTIFY_HOURS)
        
        # Find keys that expire soon
        expiring_keys = session.query(Key).filter(
            Key.is_active == True,
            Key.expiry_date.isnot(None),
            Key.expiry_date <= tomorrow,
            Key.expiry_date > datetime.now()
        ).all()
        
        for key in expiring_keys:
            days_left = (key.expiry_date - datetime.now()).days
            
            # Get user
            user = session.query(User).filter(User.user_id == key.user_id).first()
            lang = user.language if user else "en"
            
            if lang == "my":
                message = (
                    f"⚠️ **သင်၏ VPN Key သက်တမ်းကုန်ဆုံးတော့မည်**\n\n"
                    f"📦 VPN: {key.vpn_type.upper()}\n"
                    f"📅 သက်တမ်းကုန်ဆုံးမည့်ရက်: {key.expiry_date.strftime('%Y-%m-%d')}\n"
                    f"⏳ ကျန်ရှိသည့်ရက်: {days_left} ရက်\n\n"
                    f"ကျေးဇူးပြု၍ အသစ်ဝယ်ယူရန် /start ကိုနှိပ်ပါ။"
                )
            else:
                message = (
                    f"⚠️ **Your VPN Key is expiring soon!**\n\n"
                    f"📦 VPN: {key.vpn_type.upper()}\n"
                    f"📅 Expiry Date: {key.expiry_date.strftime('%Y-%m-%d')}\n"
                    f"⏳ Days Left: {days_left} days\n\n"
                    f"Please purchase a new plan with /start"
                )
            
            try:
                await context.bot.send_message(chat_id=key.user_id, text=message, parse_mode="Markdown")
                print(f"📧 Expiry notification sent to user {key.user_id}")
            except:
                pass
        
        session.commit()
    finally:
        session.close()

async def check_feedback_requests(context: ContextTypes.DEFAULT_TYPE):
    """Send feedback requests 5 days after order approval"""
    session = get_session()
    try:
        cutoff_date = datetime.now() - timedelta(days=FEEDBACK_DAYS)
        
        # Find approved orders from 5 days ago that haven't received feedback
        orders_for_feedback = session.query(Order).filter(
            Order.status == "approved",
            Order.approved_at <= cutoff_date,
            Order.approved_at > datetime.now() - timedelta(days=FEEDBACK_DAYS + 1),
            Order.rating.is_(None)  # Only if no rating yet
        ).all()
        
        for order in orders_for_feedback:
            user = session.query(User).filter(User.user_id == order.user_id).first()
            lang = user.language if user else "en"
            
            if lang == "my":
                message = (
                    f"📝 **သင်၏ VPN ဝန်ဆောင်မှုကို အကဲဖြတ်ပေးပါ**\n\n"
                    f"သင်ဝယ်ယူထားသော {order.plan_name} VPN ဝန်ဆောင်မှုကို ကျေနပ်ပါသလား?\n\n"
                    f"ကျေးဇူးပြု၍ အကဲဖြတ်ချက်ပေးပါ။\n\n"
                    f"⭐ 1 - အလွန်ဆိုး\n"
                    f"⭐⭐ 2 - ဆိုး\n"
                    f"⭐⭐⭐ 3 - ကောင်း\n"
                    f"⭐⭐⭐⭐ 4 - အလွန်ကောင်း\n"
                    f"⭐⭐⭐⭐⭐ 5 - အလွန်အထူးကောင်း\n\n"
                    f"နံပါတ်တစ်ခုခုကို ရိုက်ထည့်ပါ။"
                )
            else:
                message = (
                    f"📝 **Rate your VPN service**\n\n"
                    f"Are you satisfied with your {order.plan_name} VPN?\n\n"
                    f"Please rate us:\n\n"
                    f"⭐ 1 - Very Bad\n"
                    f"⭐⭐ 2 - Bad\n"
                    f"⭐⭐⭐ 3 - Good\n"
                    f"⭐⭐⭐⭐ 4 - Very Good\n"
                    f"⭐⭐⭐⭐⭐ 5 - Excellent\n\n"
                    f"Send a number 1-5"
                )
            
            try:
                await context.bot.send_message(chat_id=order.user_id, text=message, parse_mode="Markdown")
                print(f"📝 Feedback request sent to user {order.user_id}")
            except:
                pass
        
        session.commit()
    finally:
        session.close()

async def handle_feedback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle user feedback/rating"""
    user = update.effective_user
    text = update.message.text.strip()
    
    # Check if it's a rating (1-5)
    if text in ["1", "2", "3", "4", "5"]:
        rating = int(text)
        
        # Save to database
        from database.db_manager import get_session
        from database.models import User, Order
        
        session = get_session()
        
        # Find most recent approved order without rating
        recent_order = session.query(Order).filter(
            Order.user_id == user.id,
            Order.status == "approved",
            Order.rating.is_(None)
        ).order_by(Order.approved_at.desc()).first()
        
        if recent_order:
            recent_order.rating = rating
            session.commit()
            
            # Send to admin
            from config import ADMIN_IDS
            rating_text = {
                1: "⭐ - Very Bad",
                2: "⭐⭐ - Bad", 
                3: "⭐⭐⭐ - Good",
                4: "⭐⭐⭐⭐ - Very Good",
                5: "⭐⭐⭐⭐⭐ - Excellent"
            }
            
            for admin_id in ADMIN_IDS:
                try:
                    await context.bot.send_message(
                        chat_id=admin_id,
                        text=f"📝 **NEW FEEDBACK**\n\n"
                             f"👤 User: {user.first_name} (@{user.username})\n"
                             f"📦 Plan: {recent_order.plan_name}\n"
                             f"⭐ Rating: {rating_text.get(rating, rating)}\n"
                             f"📅 Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}"
                    )
                except:
                    pass
            
            await update.message.reply_text("✅ Thank you for your feedback!")
        else:
            await update.message.reply_text("✅ Thank you for your rating!")
        
        session.close()
    else:
        # Not a rating, ignore (pass to other handlers)
        pass

def start_scheduler(application):
    """Start all scheduled jobs"""
    # Auto cancel pending orders every 5 minutes
    scheduler.add_job(
        auto_cancel_pending_orders,
        trigger=IntervalTrigger(minutes=5),
        args=[application],
        id="auto_cancel"
    )
    
    # Check expiry notifications every hour
    scheduler.add_job(
        check_expiry_notifications,
        trigger=IntervalTrigger(hours=1),
        args=[application],
        id="expiry_check"
    )
    
    # Check feedback requests daily
    scheduler.add_job(
        check_feedback_requests,
        trigger=IntervalTrigger(days=1),
        args=[application],
        id="feedback_check"
    )
    
    scheduler.start()
    print("⏰ Scheduler started!")