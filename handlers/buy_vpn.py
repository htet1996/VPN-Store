from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from config import OUTLINE_PLANS, HIDDIFY_PLANS
from database.db_manager import get_referral_discount

async def show_vpn_selection(update: Update, context: ContextTypes.DEFAULT_TYPE, lang: str):
    """Show VPN type selection"""
    keyboard = [
        [InlineKeyboardButton("📡 Outline VPN", callback_data="vpn_outline")],
        [InlineKeyboardButton("🔐 Hiddify VPN", callback_data="vpn_hiddify")],
        [InlineKeyboardButton("🔙 Back" if lang == "en" else "🔙 နောက်သို့", callback_data="back_main")]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    text = "Select VPN Service:" if lang == "en" else "VPN ဝန်ဆောင်မှုရွေးချယ်ပါ:"
    
    if update.callback_query:
        await update.callback_query.message.edit_text(text, reply_markup=reply_markup)
    else:
        await update.message.reply_text(text, reply_markup=reply_markup)

async def show_outline_plans(update: Update, context: ContextTypes.DEFAULT_TYPE, lang: str, user_id: int):
    """Show Outline VPN plans"""
    discount = get_referral_discount(user_id)
    keyboard = []
    
    for plan_name, plan_data in OUTLINE_PLANS.items():
        price = plan_data["price"]
        if discount > 0:
            discounted_price = price - (price * discount / 100)
            button_text = f"{plan_name} - {price:,.0f}Ks ({discount}% off → {discounted_price:,.0f}Ks)"
        else:
            button_text = f"{plan_name} - {price:,.0f}Ks"
        keyboard.append([InlineKeyboardButton(button_text, callback_data=f"plan_outline_{plan_name}")])
    
    back_text = "🔙 Back" if lang == "en" else "🔙 နောက်သို့"
    keyboard.append([InlineKeyboardButton(back_text, callback_data="back_vpn_selection")])
    reply_markup = InlineKeyboardMarkup(keyboard)
    text = "Select Outline Plan:" if lang == "en" else "Outline VPN Plan ရွေးချယ်ပါ:"
    
    if update.callback_query:
        await update.callback_query.message.edit_text(text, reply_markup=reply_markup)
    else:
        await update.message.reply_text(text, reply_markup=reply_markup)

async def show_hiddify_plans(update: Update, context: ContextTypes.DEFAULT_TYPE, lang: str, user_id: int):
    """Show Hiddify VPN plans"""
    discount = get_referral_discount(user_id)
    plan_display = {"1month": "1 Month", "3months": "3 Months", "6months": "6 Months", "1year": "1 Year"}
    keyboard = []
    
    for plan_name, plan_data in HIDDIFY_PLANS.items():
        price = plan_data["price"]
        display_name = plan_display.get(plan_name, plan_name)
        if discount > 0:
            discounted_price = price - (price * discount / 100)
            button_text = f"{display_name} - {price:,.0f}Ks ({discount}% off → {discounted_price:,.0f}Ks)"
        else:
            button_text = f"{display_name} - {price:,.0f}Ks"
        keyboard.append([InlineKeyboardButton(button_text, callback_data=f"plan_hiddify_{plan_name}")])
    
    back_text = "🔙 Back" if lang == "en" else "🔙 နောက်သို့"
    keyboard.append([InlineKeyboardButton(back_text, callback_data="back_vpn_selection")])
    reply_markup = InlineKeyboardMarkup(keyboard)
    text = "Select Hiddify Plan:" if lang == "en" else "Hiddify VPN Plan ရွေးချယ်ပါ:"
    
    if update.callback_query:
        await update.callback_query.message.edit_text(text, reply_markup=reply_markup)
    else:
        await update.message.reply_text(text, reply_markup=reply_markup)