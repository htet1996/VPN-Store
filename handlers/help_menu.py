from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from database.db_manager import get_user_keys, get_user_orders, get_user, update_user_language
from config import ADMIN_IDS
from datetime import datetime
import asyncio

# FAQ Data
FAQ_EN = {
    "how to add key": "🔑 HOW TO ADD VPN KEY\n\n1. Download Outline VPN app\n2. Open app and click '+'\n3. Copy and paste your VPN key\n4. Click Connect\n\nFor Hiddify, download Hiddify app and follow same steps.",
    "payment method": "💳 PAYMENT METHODS\n\nWe accept:\n• KPay - 09420974005\n• WavePay - 09420974005\n\nAfter payment, send screenshot with order number.",
    "refund policy": "❌ REFUND POLICY\n\nNo refunds after VPN key is delivered.\nPlease test with a small plan first if you're unsure.",
    "speed issue": "🚀 SPEED ISSUES\n\nIf you experience slow speed:\n1. Try changing server\n2. Check your internet connection\n3. Contact admin for assistance",
    "expired key": "⚠️ EXPIRED KEY\n\nYour key is still active.\nThis FAQ is for general information.\nCheck your key expiry in 'My Keys' section.",
}

FAQ_MY = {
    "how to add key": "🔑 VPN KEY ထည့်သွင်းနည်း\n\n1. Outline VPN အက်ပ်ကို ဒေါင်းလုဒ်လုပ်ပါ\n2. အက်ပ်ဖွင့်ပြီး '+' ကိုနှိပ်ပါ\n3. သင့် VPN Key ကို ကူးထည့်ပါ\n4. Connect ကိုနှိပ်ပါ\n\nHiddify အတွက် အက်ပ်ဒေါင်းလုဒ်လုပ်ပြီး အလားတူလုပ်ဆောင်ပါ။",
    "payment method": "💳 ငွေပေးချေနည်းများ\n\nအောက်ပါနည်းလမ်းများဖြင့် ပေးချေနိုင်ပါသည်။\n• KPay - 09420974005\n• WavePay - 09420974005\n\nငွေလွှဲပြီးပါက အော်ဒါအမှတ်ဖြင့် screenshot ပို့ပါ။",
    "refund policy": "❌ ငွေပြန်အမ်းခြင်းမူဝါဒ\n\nVPN Key ပေးအပ်ပြီးပါက ငွေပြန်အမ်းခြင်း မရှိပါ။\nမသေချာပါက အသေးစား Plan ဖြင့် စမ်းသပ်ပါ။",
    "speed issue": "🚀 အမြန်နှုန်းပြဿနာများ\n\nအမြန်နှုန်းနှေးနေပါက:\n1. Server ပြောင်းကြည့်ပါ\n2. သင့်အင်တာနက်ချိတ်ဆက်မှုကို စစ်ဆေးပါ\n3. Admin ကို ဆက်သွယ်ပါ",
    "expired key": "⚠️ သက်တမ်းကုန်ဆုံးခြင်း\n\nသင့် Key သည် အသုံးပြုနိုင်ဆဲဖြစ်သည်။\nဤ FAQ သည် ယေဘုယျအချက်အလက်အတွက်ဖြစ်သည်။\nသက်တမ်းကို 'My Keys' တွင် စစ်ဆေးပါ။",
}

async def show_key_instruction(update: Update, context: ContextTypes.DEFAULT_TYPE, lang: str):
    if lang == "my":
        text = "🔑 VPN KEY ထည့်သွင်းနည်း\n\nOutline VPN:\n1. Outline အက်ပ်ကို ဒေါင်းလုဒ်လုပ်ပါ\n2. အက်ပ်ဖွင့်ပြီး '+' ကိုနှိပ်ပါ\n3. သင့် Key ကို ကူးထည့်ပါ\n4. Connect ကိုနှိပ်ပါ\n\nHiddify VPN:\n1. Hiddify အက်ပ်ကို ဒေါင်းလုဒ်လုပ်ပါ\n2. အက်ပ်ဖွင့်ပြီး '+' ကိုနှိပ်ပါ\n3. သင့် Key ကို ကူးထည့်ပါ\n4. Connect ကိုနှိပ်ပါ"
    else:
        text = "🔑 HOW TO ADD VPN KEY\n\nOutline VPN:\n1. Download Outline app\n2. Open app, click '+'\n3. Copy and paste your key\n4. Click Connect\n\nHiddify VPN:\n1. Download Hiddify app\n2. Open app, click '+'\n3. Copy and paste your key\n4. Click Connect"
    
    keyboard = [[InlineKeyboardButton("🔙 Back" if lang != "my" else "🔙 နောက်သို့", callback_data="back_main")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    if update.callback_query:
        await update.callback_query.message.edit_text(text, reply_markup=reply_markup)
    else:
        await update.message.reply_text(text, reply_markup=reply_markup)

async def show_help_menu(update: Update, context: ContextTypes.DEFAULT_TYPE, lang: str):
    if lang == "my":
        keyboard = [
            [InlineKeyboardButton("📋 ကျွန်ုပ်၏ Keys", callback_data="help_mykeys")],
            [InlineKeyboardButton("📜 ကျွန်ုပ်၏ Orders", callback_data="help_orders")],
            [InlineKeyboardButton("📊 အသုံးပြုမှုစာရင်း", callback_data="help_usage")],
            [InlineKeyboardButton("🧾 ငွေတောင်းခံလွှာ", callback_data="help_invoice")],
            [InlineKeyboardButton("❓ အမေးအဖြေများ", callback_data="help_faq")],
            [InlineKeyboardButton("🔗 မိတ်ဆက်လင့်ခ်", callback_data="help_referral")],
            [InlineKeyboardButton("🌐 ဘာသာစကားပြောင်းရန်", callback_data="help_language")],
            [InlineKeyboardButton("📞 Admin ကိုဆက်သွယ်ရန်", callback_data="help_contact")],
            [InlineKeyboardButton("🔙 နောက်သို့", callback_data="back_main")]
        ]
        text = "❓ *အကူအညီမီနူး*\n\nအောက်ပါရွေးချယ်စရာများထဲမှ တစ်ခုကို ရွေးချယ်ပါ။"
    else:
        keyboard = [
            [InlineKeyboardButton("📋 My Keys", callback_data="help_mykeys")],
            [InlineKeyboardButton("📜 My Orders", callback_data="help_orders")],
            [InlineKeyboardButton("📊 Usage Statistics", callback_data="help_usage")],
            [InlineKeyboardButton("🧾 Invoice", callback_data="help_invoice")],
            [InlineKeyboardButton("❓ FAQ", callback_data="help_faq")],
            [InlineKeyboardButton("🔗 Referral Link", callback_data="help_referral")],
            [InlineKeyboardButton("🌐 Change Language", callback_data="help_language")],
            [InlineKeyboardButton("📞 Contact Admin", callback_data="help_contact")],
            [InlineKeyboardButton("🔙 Back", callback_data="back_main")]
        ]
        text = "❓ *Help Menu*\n\nSelect an option below:"
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    if update.callback_query:
        await update.callback_query.message.edit_text(text, parse_mode="Markdown", reply_markup=reply_markup)
    else:
        await update.message.reply_text(text, parse_mode="Markdown", reply_markup=reply_markup)

async def show_faq(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    db_user = get_user(user.id)
    lang = db_user.language if db_user else "en"
    
    if lang == "my":
        keyboard = [
            [InlineKeyboardButton("🔑 Key ထည့်သွင်းနည်း", callback_data="faq_add_key")],
            [InlineKeyboardButton("💳 ငွေပေးချေနည်းများ", callback_data="faq_payment")],
            [InlineKeyboardButton("❌ ငွေပြန်အမ်းမူဝါဒ", callback_data="faq_refund")],
            [InlineKeyboardButton("🚀 အမြန်နှုန်းပြဿနာများ", callback_data="faq_speed")],
            [InlineKeyboardButton("⚠️ သက်တမ်းကုန်ဆုံးခြင်း", callback_data="faq_expired")],
            [InlineKeyboardButton("🔙 နောက်သို့", callback_data="main_help")]
        ]
        text = "❓ *အမေးအဖြေများ*\n\nမေးခွန်းတစ်ခုကို ရွေးချယ်ပါ။"
    else:
        keyboard = [
            [InlineKeyboardButton("🔑 How to Add Key", callback_data="faq_add_key")],
            [InlineKeyboardButton("💳 Payment Methods", callback_data="faq_payment")],
            [InlineKeyboardButton("❌ Refund Policy", callback_data="faq_refund")],
            [InlineKeyboardButton("🚀 Speed Issues", callback_data="faq_speed")],
            [InlineKeyboardButton("⚠️ Expired Key", callback_data="faq_expired")],
            [InlineKeyboardButton("🔙 Back", callback_data="main_help")]
        ]
        text = "❓ *Frequently Asked Questions*\n\nSelect a question:"
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.callback_query.message.edit_text(text, parse_mode="Markdown", reply_markup=reply_markup)

async def show_faq_answer(update: Update, context: ContextTypes.DEFAULT_TYPE, answer_key: str):
    user = update.effective_user
    db_user = get_user(user.id)
    lang = db_user.language if db_user else "en"
    
    if lang == "my":
        text = FAQ_MY.get(answer_key, "အချက်အလက်မရှိပါ။")
    else:
        text = FAQ_EN.get(answer_key, "Information not available.")
    
    back_text = "🔙 Back to FAQ" if lang != "my" else "🔙 အမေးအဖြေများသို့"
    keyboard = [[InlineKeyboardButton(back_text, callback_data="help_faq")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.callback_query.message.edit_text(text, parse_mode="Markdown", reply_markup=reply_markup)

async def show_language_selection(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("🇬🇧 English", callback_data="help_lang_en")],
        [InlineKeyboardButton("🇲🇲 မြန်မာ", callback_data="help_lang_my")],
        [InlineKeyboardButton("🔙 Back", callback_data="main_help")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    text = "🌐 Select your language / ဘာသာစကားရွေးချယ်ပါ"
    
    await update.callback_query.message.edit_text(text, parse_mode="Markdown", reply_markup=reply_markup)

async def change_language_from_help(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    user = update.effective_user
    data = query.data
    
    if data == "help_lang_en":
        lang = "en"
        msg = "✅ Language changed to English!"
    else:
        lang = "my"
        msg = "✅ ဘာသာစကားကို မြန်မာသို့ ပြောင်းလိုက်ပါပြီ။"
    
    update_user_language(user.id, lang)
    
    await query.message.edit_text(msg, parse_mode="Markdown")
    
    await asyncio.sleep(1)
    
    from handlers.user import show_main_menu
    await show_main_menu(update, context, user.id, lang)

async def show_my_keys(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    db_user = get_user(user.id)
    lang = db_user.language if db_user else "en"
    keys = get_user_keys(user.id)
    
    if not keys:
        if lang == "my":
            text = "🔑 သက်ဝင် Key မရှိပါ\n\nသင့်တွင် သက်ဝင် VPN Key မရှိပါ။\n\nVPN ဝယ်ယူရန် /start နှိပ်ပါ။"
        else:
            text = "🔑 No Active Keys\n\nYou don't have any active VPN keys.\n\nBuy a VPN to get a key!"
    else:
        if lang == "my":
            text = "🔑 သင်၏ သက်ဝင် Keys များ\n\n"
        else:
            text = "🔑 YOUR ACTIVE KEYS\n\n"
        
        for key in keys:
            text += f"━━━━━━━━━━━━━━━━━━━━\n"
            text += f"📡 VPN: {key.vpn_type.upper()}\n"
            text += f"🔑 Key:\n{key.key_value}\n"
            if key.expiry_date:
                days_left = (key.expiry_date - datetime.now()).days
                if lang == "my":
                    text += f"📅 သက်တမ်းကုန်ဆုံးရက်: {key.expiry_date.strftime('%Y-%m-%d')}\n"
                    if days_left < 0:
                        text += f"⏳ အခြေအနေ: ❌ သက်တမ်းကုန်ပြီ\n"
                    elif days_left == 0:
                        text += f"⏳ အခြေအနေ: ⚠️ ဒီနေ့ သက်တမ်းကုန်မည်\n"
                    else:
                        text += f"⏳ ကျန်ရက်များ: {days_left} ရက်\n"
                else:
                    text += f"📅 Expires: {key.expiry_date.strftime('%Y-%m-%d')}\n"
                    if days_left < 0:
                        text += f"⏳ Status: ❌ Expired\n"
                    elif days_left == 0:
                        text += f"⏳ Status: ⚠️ Expires today\n"
                    else:
                        text += f"⏳ Days Left: {days_left} days\n"
            else:
                if lang == "my":
                    text += f"📊 အမျိုးအစား: Data limit plan (သက်တမ်းမရှိ)\n"
                else:
                    text += f"📊 Type: Data limit plan (no expiry)\n"
            text += f"━━━━━━━━━━━━━━━━━━━━\n"
    
    back_text = "🔙 Back" if lang != "my" else "🔙 နောက်သို့"
    keyboard = [[InlineKeyboardButton(back_text, callback_data="main_help")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.callback_query.message.edit_text(text, reply_markup=reply_markup)

async def show_my_orders(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    db_user = get_user(user.id)
    lang = db_user.language if db_user else "en"
    orders = get_user_orders(user.id)
    
    if not orders:
        if lang == "my":
            text = "📜 အော်ဒါမရှိပါ\n\nသင်သည် အော်ဒါတစ်ခုမှ မထားရှိသေးပါ။"
        else:
            text = "📜 No Orders Found\n\nYou haven't placed any orders yet."
    else:
        if lang == "my":
            text = "📜 သင်၏ အော်ဒါမှတ်တမ်း\n\n"
        else:
            text = "📜 YOUR ORDER HISTORY\n\n"
        
        for order in orders[:10]:
            status_emoji = {"pending": "⏳", "approved": "✅", "rejected": "❌", "cancelled": "🚫"}.get(order.status, "❓")
            if lang == "my":
                status_text = {"pending": "ဆိုင်းငံ့", "approved": "အတည်ပြု", "rejected": "ငြင်းပယ်", "cancelled": "ဖျက်သိမ်း"}.get(order.status, order.status)
            else:
                status_text = order.status.upper()
            
            text += f"━━━━━━━━━━━━━━━━━━━━\n"
            if lang == "my":
                text += f"📋 အော်ဒါအမှတ်: {order.order_no}\n"
            else:
                text += f"📋 Order: {order.order_no}\n"
            text += f"📦 Plan: {order.plan_name}\n"
            text += f"💰 Amount: {order.final_price:,.0f} Ks\n"
            text += f"📅 Date: {order.created_at.strftime('%Y-%m-%d')}\n"
            text += f"📊 Status: {status_emoji} {status_text}\n"
            text += f"━━━━━━━━━━━━━━━━━━━━\n"
    
    back_text = "🔙 Back" if lang != "my" else "🔙 နောက်သို့"
    keyboard = [[InlineKeyboardButton(back_text, callback_data="main_help")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.callback_query.message.edit_text(text, parse_mode="Markdown", reply_markup=reply_markup)

async def contact_admin(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    db_user = get_user(user.id)
    lang = db_user.language if db_user else "en"
    
    if lang == "my":
        text = "📞 ADMIN ကိုဆက်သွယ်ရန်\n\nကျေးဇူးပြု၍ သင့်စာကို အောက်တွင်ရိုက်ထည့်ပါ။\nAdmin မှ အမြန်ဆုံးပြန်လည်ဖြေကြားပါမည်။\n\nType /cancel to cancel."
    else:
        text = "📞 CONTACT ADMIN\n\nPlease type your message below.\nAdmin will reply as soon as possible.\n\nType /cancel to cancel."
    
    back_text = "🔙 Back" if lang != "my" else "🔙 နောက်သို့"
    keyboard = [[InlineKeyboardButton(back_text, callback_data="main_help")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.callback_query.message.edit_text(text, parse_mode="Markdown", reply_markup=reply_markup)
    context.user_data['waiting_for_admin_msg'] = True

async def handle_contact_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user = update.effective_user
    
    if context.user_data.get('waiting_for_admin_msg'):
        message_text = update.message.text
        
        for admin_id in ADMIN_IDS:
            try:
                await context.bot.send_message(
                    chat_id=admin_id,
                    text=f"📩 FROM USER\n\nUser: {user.first_name} (@{user.username})\nID: {user.id}\n\nMessage:\n{message_text}\n\nReply: /reply {user.id} [message]"
                )
            except:
                pass
        
        db_user = get_user(user.id)
        lang = db_user.language if db_user else "en"
        
        if lang == "my":
            msg = "✅ စာပို့ပြီးပါပြီ။\n\nAdmin မှ ပြန်လည်ဖြေကြားပါမည်။"
        else:
            msg = "✅ Message sent to admin!\n\nYou will receive a reply shortly."
        
        await update.message.reply_text(msg)
        context.user_data['waiting_for_admin_msg'] = False

async def handle_admin_reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    
    if user_id not in ADMIN_IDS:
        await update.message.reply_text("⛔ Not authorized.")
        return
    
    args = context.args
    if len(args) < 2:
        await update.message.reply_text("📝 Usage: /reply [user_id] [message]")
        return
    
    target_user_id = int(args[0])
    reply_message = " ".join(args[1:])
    
    try:
        await context.bot.send_message(
            chat_id=target_user_id,
            text=f"📩 ADMIN REPLY\n\n{reply_message}"
        )
        await update.message.reply_text(f"✅ Reply sent to user {target_user_id}")
    except Exception as e:
        await update.message.reply_text(f"❌ Failed to send reply: {e}")