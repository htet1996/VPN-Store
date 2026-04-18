from telegram import InlineKeyboardButton, InlineKeyboardMarkup

def get_main_menu(language="en"):
    """Main menu as inline buttons - always English"""
    keyboard = [
        [InlineKeyboardButton("🛒 Buy VPN", callback_data="main_buy")],
        [InlineKeyboardButton("🔑 How to Add VPN Key", callback_data="main_howto")],
        [InlineKeyboardButton("❓ Help", callback_data="main_help")]
    ]
    return InlineKeyboardMarkup(keyboard)

def get_language_selection():
    """Keep for compatibility"""
    keyboard = [
        [
            InlineKeyboardButton("🇲🇲 မြန်မာ", callback_data="lang_my"),
            InlineKeyboardButton("🇬🇧 English", callback_data="lang_en")
        ]
    ]
    return InlineKeyboardMarkup(keyboard)