from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from config import OUTLINE_PLANS, HIDDIFY_PLANS
from database.db_manager import get_referral_discount

# Logo Emojis / Stickers for VPN types
VPN_LOGOS = {
    "outline": "📡",      # Satellite antenna for Outline
    "hiddify": "🔐",      # Lock for Hiddify
}

# Payment method logos
PAYMENT_LOGOS = {
    "kpay": "💚",         # Green heart for KPay
    "wavepay": "💙",       # Blue heart for WavePay
}

async def show_vpn_selection(update: Update, context: ContextTypes.DEFAULT_TYPE, lang: str):
    """Show VPN type selection (Outline or Hiddify) with inline buttons"""
    if lang == "my":
        keyboard = [
            [InlineKeyboardButton(f"{VPN_LOGOS['outline']} Outline VPN", callback_data="vpn_outline")],
            [InlineKeyboardButton(f"{VPN_LOGOS['hiddify']} Hiddify VPN", callback_data="vpn_hiddify")],
            [InlineKeyboardButton("🔙 နောက်သို့", callback_data="back_main")]
        ]
        text = "VPN ဝန်ဆောင်မှုရွေးချယ်ပါ:"
    else:
        keyboard = [
            [InlineKeyboardButton(f"{VPN_LOGOS['outline']} Outline VPN", callback_data="vpn_outline")],
            [InlineKeyboardButton(f"{VPN_LOGOS['hiddify']} Hiddify VPN", callback_data="vpn_hiddify")],
            [InlineKeyboardButton("🔙 Back", callback_data="back_main")]
        ]
        text = "Select VPN Service:"
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    if update.callback_query:
        await update.callback_query.message.edit_text(text, reply_markup=reply_markup)
    else:
        await update.message.reply_text(text, reply_markup=reply_markup)

async def show_outline_plans(update: Update, context: ContextTypes.DEFAULT_TYPE, lang: str, user_id: int):
    """Show Outline VPN plans with logos"""
    discount = get_referral_discount(user_id)
    keyboard = []
    
    # Plan display names with icons
    plan_icons = {
        "20GB": "📱",
        "50GB": "💻",
        "100GB": "🚀",
        "Unlimited": "🌟"
    }
    
    for plan_name, plan_data in OUTLINE_PLANS.items():
        price = plan_data["price"]
        icon = plan_icons.get(plan_name, "📡")
        
        if discount > 0:
            discounted_price = price - (price * discount / 100)
            if lang == "my":
                button_text = f"{icon} {plan_name} - {price:,.0f}Ks ({discount}% off → {discounted_price:,.0f}Ks)"
            else:
                button_text = f"{icon} {plan_name} - {price:,.0f}Ks ({discount}% off → {discounted_price:,.0f}Ks)"
        else:
            button_text = f"{icon} {plan_name} - {price:,.0f}Ks"
        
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
    """Show Hiddify VPN plans with logos"""
    discount = get_referral_discount(user_id)
    
    plan_display = {
        "1month": "1 Month",
        "3months": "3 Months", 
        "6months": "6 Months",
        "1year": "1 Year"
    }
    
    # Plan icons
    plan_icons = {
        "1month": "📅",
        "3months": "🗓️",
        "6months": "📆",
        "1year": "🎯"
    }
    
    keyboard = []
    
    for plan_name, plan_data in HIDDIFY_PLANS.items():
        price = plan_data["price"]
        display_name = plan_display.get(plan_name, plan_name)
        icon = plan_icons.get(plan_name, "🔐")
        
        if discount > 0:
            discounted_price = price - (price * discount / 100)
            button_text = f"{icon} {display_name} - {price:,.0f}Ks ({discount}% off → {discounted_price:,.0f}Ks)"
        else:
            button_text = f"{icon} {display_name} - {price:,.0f}Ks"
        
        keyboard.append([InlineKeyboardButton(button_text, callback_data=f"plan_hiddify_{plan_name}")])
    
    back_text = "🔙 Back" if lang == "en" else "🔙 နောက်သို့"
    keyboard.append([InlineKeyboardButton(back_text, callback_data="back_vpn_selection")])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    text = "Select Hiddify Plan:" if lang == "en" else "Hiddify VPN Plan ရွေးချယ်ပါ:"
    
    if update.callback_query:
        await update.callback_query.message.edit_text(text, reply_markup=reply_markup)
    else:
        await update.message.reply_text(text, reply_markup=reply_markup)