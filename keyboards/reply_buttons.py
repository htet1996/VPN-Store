from telegram import InlineKeyboardButton, InlineKeyboardMarkup

def get_main_menu(language="en"):
    """Main menu as inline buttons"""
    if language == "my":
        keyboard = [
            [InlineKeyboardButton("🛒 VPN ဝယ်ယူရန်", callback_data="main_buy")],
            [InlineKeyboardButton("🔑 VPN Key ထည့်နည်း", callback_data="main_howto")],
            [InlineKeyboardButton("❓ အကူအညီ", callback_data="main_help")]
        ]
    else:
        keyboard = [
            [InlineKeyboardButton("🛒 Buy VPN", callback_data="main_buy")],
            [InlineKeyboardButton("🔑 How to Add VPN Key", callback_data="main_howto")],
            [InlineKeyboardButton("❓ Help", callback_data="main_help")]
        ]
    return InlineKeyboardMarkup(keyboard)

def get_language_selection():
    """Language selection as inline buttons"""
    keyboard = [
        [
            InlineKeyboardButton("🇬🇧 English", callback_data="lang_en"),
            InlineKeyboardButton("🇲🇲 မြန်မာ", callback_data="lang_my")
        ]
    ]
    return InlineKeyboardMarkup(keyboard)