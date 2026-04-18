"""
Text formatting utilities for Telegram messages
Supports: Bold, Italic, Code, Combined formatting
"""

from datetime import datetime
from typing import Optional, Union

# ============ BASIC FORMATTING ============

def bold(text: str) -> str:
    """
    Make text bold using Markdown
    
    Example:
        bold("Hello") -> "*Hello*"
    """
    return f"*{text}*"

def italic(text: str) -> str:
    """
    Make text italic using Markdown
    
    Example:
        italic("Hello") -> "_Hello_"
    """
    return f"_{text}_"

def bold_italic(text: str) -> str:
    """
    Make text bold and italic using Markdown
    
    Example:
        bold_italic("Hello") -> "*_Hello_*"
    """
    return f"*_{text}_*"

def code(text: str) -> str:
    """
    Format text as inline code (copyable)
    
    Example:
        code("ssh://example.com") -> "`ssh://example.com`"
    """
    return f"`{text}`"

def code_block(text: str, language: str = "") -> str:
    """
    Format text as code block (multi-line, copyable)
    
    Example:
        code_block(key, "ssh") -> "```ssh\nkey\n```"
    """
    if language:
        return f"```{language}\n{text}\n```"
    return f"```\n{text}\n```"


# ============ SPECIFIC FORMATTERS ============

def format_phone(phone: str) -> str:
    """
    Format phone number as code (copyable)
    
    Example:
        format_phone("09420974005") -> "`09420974005`"
    """
    return code(phone)

def format_price(price: int, with_bold: bool = True) -> str:
    """
    Format price with comma separator and optional bold
    
    Example:
        format_price(3000) -> "*3,000 Ks*"
        format_price(5000, False) -> "5,000 Ks"
    """
    formatted = f"{price:,.0f} Ks"
    if with_bold:
        return bold(formatted)
    return formatted

def format_discount(percent: int) -> str:
    """
    Format discount percentage
    
    Example:
        format_discount(10) -> "*10% OFF*"
    """
    return bold(f"{percent}% OFF")

def format_days_left(days: int) -> str:
    """
    Format days left with color emoji
    
    Example:
        format_days_left(10) -> "*10 days left*"
        format_days_left(0) -> "⚠️ *Expires today*"
        format_days_left(-5) -> "❌ *Expired*"
    """
    if days < 0:
        return f"❌ {bold('Expired')}"
    elif days == 0:
        return f"⚠️ {bold('Expires today')}"
    else:
        return bold(f"{days} days left")

def format_expiry_date(date: datetime, include_days: bool = True) -> str:
    """
    Format expiry date with optional days left
    
    Example:
        format_expiry_date(expiry_date) -> "📅 *Expires:* `2026-05-18`\n⏳ *Days Left:* 30 days"
    """
    days_left = (date - datetime.now()).days
    
    result = f"📅 {bold('Expires:')} {code(date.strftime('%Y-%m-%d'))}"
    if include_days:
        result += f"\n⏳ {bold('Days Left:')} {format_days_left(days_left)}"
    return result

def format_order_no(order_no: str) -> str:
    """
    Format order number as code
    
    Example:
        format_order_no("20260418001") -> "`20260418001`"
    """
    return code(order_no)

def format_amount(amount: float) -> str:
    """
    Format amount with bold
    
    Example:
        format_amount(3000) -> "*3,000 Ks*"
    """
    return bold(f"{amount:,.0f} Ks")

def format_vpn_type(vpn_type: str) -> str:
    """
    Format VPN type with emoji and bold
    
    Example:
        format_vpn_type("outline") -> "📡 *OUTLINE*"
        format_vpn_type("hiddify") -> "🔐 *HIDDIFY*"
    """
    emojis = {
        "outline": "📡",
        "hiddify": "🔐"
    }
    emoji = emojis.get(vpn_type.lower(), "🔒")
    return f"{emoji} {bold(vpn_type.upper())}"

def format_plan_name(plan_name: str, with_icon: bool = True) -> str:
    """
    Format plan name with icon
    
    Example:
        format_plan_name("20GB") -> "📱 20GB"
        format_plan_name("Unlimited") -> "🌟 Unlimited"
    """
    icons = {
        "20GB": "📱",
        "50GB": "💻",
        "100GB": "🚀",
        "Unlimited": "🌟",
        "1month": "📅",
        "3months": "🗓️",
        "6months": "📆",
        "1year": "🎯"
    }
    icon = icons.get(plan_name, "📦")
    if with_icon:
        return f"{icon} {plan_name}"
    return plan_name

def format_payment_method(method: str) -> str:
    """
    Format payment method with emoji and bold
    
    Example:
        format_payment_method("kpay") -> "💚 *KPay*"
        format_payment_method("wavepay") -> "💙 *WavePay*"
    """
    emojis = {
        "kpay": "💚",
        "wavepay": "💙"
    }
    emoji = emojis.get(method.lower(), "💳")
    name = "KPay" if method.lower() == "kpay" else "WavePay"
    return f"{emoji} {bold(name)}"

def format_status(status: str) -> str:
    """
    Format order status with emoji and bold
    
    Example:
        format_status("pending") -> "⏳ *PENDING*"
        format_status("approved") -> "✅ *APPROVED*"
        format_status("rejected") -> "❌ *REJECTED*"
        format_status("cancelled") -> "🚫 *CANCELLED*"
    """
    emojis = {
        "pending": "⏳",
        "approved": "✅",
        "rejected": "❌",
        "cancelled": "🚫"
    }
    emoji = emojis.get(status.lower(), "❓")
    return f"{emoji} {bold(status.upper())}"


# ============ COMPLEX FORMATTERS ============

def format_key_message(
    key_value: str,
    vpn_type: str,
    plan_name: str,
    expiry_date: Optional[datetime] = None
) -> str:
    """
    Format complete VPN key message for user
    
    Example:
        format_key_message(key, "outline", "20GB", expiry_date)
    """
    message = f"✅ {bold('Your VPN Key is ready!')}\n\n"
    message += f"{format_vpn_type(vpn_type)}\n"
    message += f"📌 {bold('Plan:')} {format_plan_name(plan_name)}\n\n"
    message += f"🔑 {bold('Key (Click to copy):')}\n"
    message += f"{code_block(key_value)}\n\n"
    
    if expiry_date:
        message += format_expiry_date(expiry_date)
        message += "\n\n"
    
    message += italic("For installation instructions, click 'How to Add VPN Key' button.\n\n")
    message += bold("Thank you!")
    
    return message

def format_order_summary(
    order_no: str,
    plan_name: str,
    amount: float,
    status: str,
    created_at: datetime
) -> str:
    """
    Format order summary for user
    
    Example:
        format_order_summary(order_no, "20GB", 3000, "pending", created_at)
    """
    message = f"📋 {bold('Order Details')}\n\n"
    message += f"📋 {bold('Order No:')} {format_order_no(order_no)}\n"
    message += f"📦 {bold('Plan:')} {format_plan_name(plan_name)}\n"
    message += f"💰 {bold('Amount:')} {format_price(amount)}\n"
    message += f"📅 {bold('Date:')} {code(created_at.strftime('%Y-%m-%d %H:%M'))}\n"
    message += f"📊 {bold('Status:')} {format_status(status)}\n"
    return message

def format_payment_info(
    order_no: str,
    phone: str,
    name: str,
    amount: float,
    payment_method: str
) -> str:
    """
    Format payment information for user
    
    Example:
        format_payment_info(order_no, "09420974005", "Htet Min Paing", 3000, "kpay")
    """
    message = f"📋 {bold('Order No:')} {format_order_no(order_no)}\n\n"
    message += f"{bold('Please send payment to:')}\n"
    message += f"📞 {bold('Phone:')} {format_phone(phone)}\n"
    message += f"👤 {bold('Name:')} {name}\n\n"
    message += f"💰 {bold('Amount:')} {format_amount(amount)}\n\n"
    message += italic("After payment, please send the screenshot.\n")
    message += italic("⚠️ Order will auto-cancel in 15 minutes if no screenshot is received.\n\n")
    message += f"📝 {bold('Note:')} Please write {format_order_no(order_no)} in the bill note field."
    
    return message


# ============ HELPER FUNCTIONS ============

def escape_markdown(text: str) -> str:
    """
    Escape special Markdown characters
    
    Characters escaped: _ * [ ] ( ) ~ ` > # + - = | { } . !
    """
    special_chars = ['_', '*', '[', ']', '(', ')', '~', '`', '>', '#', '+', '-', '=', '|', '{', '}', '.', '!']
    for char in special_chars:
        text = text.replace(char, f'\\{char}')
    return text

def truncate_text(text: str, max_length: int = 4000) -> str:
    """
    Truncate text to max length (Telegram message limit is 4096)
    """
    if len(text) <= max_length:
        return text
    return text[:max_length - 3] + "..."


# ============ TEST/EXAMPLE ============

if __name__ == "__main__":
    # Test all formatters
    print("=== Testing Formatters ===\n")
    
    print(f"Bold: {bold('Hello')}")
    print(f"Italic: {italic('Hello')}")
    print(f"Bold Italic: {bold_italic('Hello')}")
    print(f"Code: {code('ssh://example.com')}")
    print(f"Phone: {format_phone('09420974005')}")
    print(f"Price: {format_price(3000)}")
    print(f"Discount: {format_discount(10)}")
    print(f"Days Left: {format_days_left(10)}")
    print(f"Expired: {format_days_left(-5)}")
    print(f"VPN Type: {format_vpn_type('outline')}")
    print(f"Plan: {format_plan_name('20GB')}")
    print(f"Payment: {format_payment_method('kpay')}")
    print(f"Status: {format_status('pending')}")
    
    print("\n✅ All formatters working!")