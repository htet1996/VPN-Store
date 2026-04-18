from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from database.db_manager import get_session, get_user
from database.models import Order
from config import ADMIN_IDS
from datetime import datetime, timedelta

async def check_and_send_feedback_reminder(context: ContextTypes.DEFAULT_TYPE):
    session = get_session()
    try:
        cutoff_date = datetime.now() - timedelta(days=5)
        
        orders = session.query(Order).filter(
            Order.status == "approved",
            Order.approved_at <= cutoff_date,
            Order.rating.is_(None),
            Order.approved_at > datetime.now() - timedelta(days=6)
        ).all()
        
        for order in orders:
            user = get_user(order.user_id)
            lang = user.language if user else "en"
            
            if lang == "my":
                text = (
                    "📝 *သင်၏ VPN ဝန်ဆောင်မှုကို အကဲဖြတ်ပေးပါ*\n\n"
                    f"သင်ဝယ်ယူထားသော *{order.plan_name}* VPN ဝန်ဆောင်မှုကို ကျေနပ်ပါသလား။\n\n"
                    "ကျေးဇူးပြု၍ အကဲဖြတ်ချက်ပေးပါ။\n\n"
                    "⭐ 1 - အလွန်ဆိုး\n"
                    "⭐⭐ 2 - ဆိုး\n"
                    "⭐⭐⭐ 3 - ကောင်း\n"
                    "⭐⭐⭐⭐ 4 - အလွန်ကောင်း\n"
                    "⭐⭐⭐⭐⭐ 5 - အလွန်အထူးကောင်း\n\n"
                    "နံပါတ်တစ်ခုခုကို ရိုက်ထည့်ပါ။"
                )
            else:
                text = (
                    "📝 *Rate your VPN service*\n\n"
                    f"Are you satisfied with your *{order.plan_name}* VPN?\n\n"
                    "Please rate us:\n\n"
                    "⭐ 1 - Very Bad\n"
                    "⭐⭐ 2 - Bad\n"
                    "⭐⭐⭐ 3 - Good\n"
                    "⭐⭐⭐⭐ 4 - Very Good\n"
                    "⭐⭐⭐⭐⭐ 5 - Excellent\n\n"
                    "Send a number 1-5"
                )
            
            keyboard = [[InlineKeyboardButton("⭐ Rate Now", callback_data="rate_now")]]
            reply_markup = InlineKeyboardMarkup(keyboard)
            
            await context.bot.send_message(chat_id=order.user_id, text=text, parse_mode="Markdown", reply_markup=reply_markup)
            print(f"📝 Feedback reminder sent to user {order.user_id}")
            
    finally:
        session.close()

async def handle_rating(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    text = update.message.text.strip()
    
    if text not in ["1", "2", "3", "4", "5"]:
        return
    
    rating = int(text)
    
    session = get_session()
    try:
        order = session.query(Order).filter(
            Order.user_id == user.id,
            Order.status == "approved",
            Order.rating.is_(None)
        ).order_by(Order.approved_at.desc()).first()
        
        if order:
            order.rating = rating
            session.commit()
            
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
                        text=f"📝 *NEW FEEDBACK*\n\n"
                             f"👤 User: {user.first_name} (@{user.username})\n"
                             f"🆔 ID: `{user.id}`\n"
                             f"📦 Plan: {order.plan_name}\n"
                             f"⭐ Rating: {rating_text.get(rating, rating)}\n"
                             f"📅 Date: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
                        parse_mode="Markdown"
                    )
                except:
                    pass
            
            db_user = get_user(user.id)
            lang = db_user.language if db_user else "en"
            
            if lang == "my":
                await update.message.reply_text("✅ *ကျေးဇူးတင်ပါသည်။* သင်၏ အကဲဖြတ်ချက်အတွက် ကျေးဇူးတင်ပါသည်။", parse_mode="Markdown")
            else:
                await update.message.reply_text("✅ *Thank you!* Your feedback is greatly appreciated.", parse_mode="Markdown")
            
    finally:
        session.close()

async def show_rating_stats(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    
    if user_id not in ADMIN_IDS:
        if update.callback_query:
            await update.callback_query.message.reply_text("⛔ Not authorized.")
        else:
            await update.message.reply_text("⛔ Not authorized.")
        return
    
    session = get_session()
    try:
        from sqlalchemy import func
        
        total_ratings = session.query(Order).filter(Order.rating.isnot(None)).count()
        avg_rating = session.query(func.avg(Order.rating)).filter(Order.rating.isnot(None)).scalar() or 0
        
        rating_counts = {}
        for i in range(1, 6):
            count = session.query(Order).filter(Order.rating == i).count()
            rating_counts[i] = count
        
        text = f"📊 *Rating Statistics*\n\n"
        text += f"📝 Total Ratings: {total_ratings}\n"
        text += f"⭐ Average Rating: {avg_rating:.1f}/5.0\n\n"
        text += f"*Distribution:*\n"
        text += f"⭐ 5 stars: {rating_counts.get(5, 0)} ({round(rating_counts.get(5, 0)/total_ratings*100, 1) if total_ratings > 0 else 0}%)\n"
        text += f"⭐⭐ 4 stars: {rating_counts.get(4, 0)}\n"
        text += f"⭐⭐⭐ 3 stars: {rating_counts.get(3, 0)}\n"
        text += f"⭐⭐⭐⭐ 2 stars: {rating_counts.get(2, 0)}\n"
        text += f"⭐⭐⭐⭐⭐ 1 star: {rating_counts.get(1, 0)}"
        
        if update.callback_query:
            await update.callback_query.message.edit_text(text, parse_mode="Markdown")
        else:
            await update.message.reply_text(text, parse_mode="Markdown")
        
    finally:
        session.close()