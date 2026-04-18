from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from datetime import datetime
import asyncio

# Store pending hiddify keys waiting for input
pending_hiddify_keys = {}

async def send_to_admin_for_approval(bot, admin_id, order, user, screenshot_file_id):
    """Send order approval request to admin"""
    print(f"send_to_admin_for_approval called for admin {admin_id}")
    
    text = (
        f"🆕 NEW ORDER - PENDING APPROVAL\n\n"
        f"Order No: {order.order_no}\n"
        f"User ID: {order.user_id}\n"
        f"Username: @{user.username if user.username else 'N/A'}\n"
        f"Name: {user.first_name if user.first_name else 'N/A'}\n"
        f"VPN: {order.vpn_type.upper()}\n"
        f"Plan: {order.plan_name}\n"
        f"Amount: {order.final_price:,.0f} Ks\n"
        f"Payment: {order.payment_method.upper()}\n"
        f"Date: {order.created_at.strftime('%Y-%m-%d %H:%M')}\n\n"
        f"Please verify and approve/reject."
    )
    
    keyboard = [
        [
            InlineKeyboardButton("✅ Approve", callback_data=f"approve_order_{order.id}"),
            InlineKeyboardButton("❌ Reject", callback_data=f"reject_order_{order.id}")
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    try:
        await bot.send_photo(
            chat_id=admin_id,
            photo=screenshot_file_id,
            caption=text,
            reply_markup=reply_markup
        )
        print(f"Screenshot sent to admin {admin_id}")
    except Exception as e:
        print(f"Failed: {e}")
        try:
            await bot.send_photo(chat_id=admin_id, photo=screenshot_file_id, reply_markup=reply_markup)
            await bot.send_message(chat_id=admin_id, text=text)
            print(f"Sent separately")
        except Exception as e2:
            print(f"Both failed: {e2}")

async def handle_approve_reject(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle admin approve/reject"""
    query = update.callback_query
    await query.answer()
    
    data = query.data
    print(f"Clicked: {data}")
    
    if data.startswith("approve_order_"):
        order_id = int(data.replace("approve_order_", ""))
        await approve_order(update, context, order_id)
    elif data.startswith("reject_order_"):
        order_id = int(data.replace("reject_order_", ""))
        await reject_order(update, context, order_id)

async def approve_order(update: Update, context: ContextTypes.DEFAULT_TYPE, order_id: int):
    """Approve order"""
    from database.db_manager import get_order, update_order_status, save_key, get_user
    from utils.order_id_generator import get_expiry_date
    from utils.outline_api import create_outline_key
    
    order = get_order(order_id)
    if not order:
        await update.callback_query.message.reply_text("Order not found.")
        return
    
    print(f"Order: {order.order_no}, VPN: {order.vpn_type}, Plan: {order.plan_name}")
    
    update_order_status(order_id, "approved", datetime.now())
    user = get_user(order.user_id)
    
    try:
        await update.callback_query.message.delete()
    except:
        pass
    
    if order.vpn_type == "outline":
        # Auto generate Outline key
        key_value, key_id = create_outline_key(order.plan_name, order.order_no)
        
        if key_value:
            expiry_date = get_expiry_date(order.plan_name, "outline")
            save_key(order_id, order.user_id, "outline", key_value, expiry_date)
            await send_key_to_user(context.bot, order.user_id, key_value, expiry_date, "outline", order.plan_name)
            
            expiry_text = f"Expires: {expiry_date.strftime('%Y-%m-%d')}" if expiry_date else "No expiry (data limit)"
            await context.bot.send_message(
                chat_id=update.effective_user.id,
                text=f"✅ ORDER APPROVED\nOrder: {order.order_no}\nUser: {user.first_name}\nPlan: {order.plan_name}\n{expiry_text}"
            )
        else:
            await context.bot.send_message(
                chat_id=update.effective_user.id,
                text=f"❌ Failed to generate key for order {order.order_no}"
            )
    
    else:  # hiddify - ask for key via bot
        # Store that we need key for this order
        pending_hiddify_keys[update.effective_user.id] = {
            'order_id': order_id,
            'order_no': order.order_no,
            'user_id': order.user_id,
            'user_name': user.first_name,
            'plan_name': order.plan_name
        }
        
        # Create inline keyboard for entering key
        keyboard = [
            [InlineKeyboardButton("🔑 Enter Hiddify Key", callback_data=f"enter_key_{order_id}")],
            [InlineKeyboardButton("🔙 Back", callback_data="admin_back")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await context.bot.send_message(
            chat_id=update.effective_user.id,
            text=f"✅ ORDER APPROVED - NEED HIDDIFY KEY\n\n"
                 f"Order No: {order.order_no}\n"
                 f"User: {user.first_name}\n"
                 f"Plan: {order.plan_name}\n\n"
                 f"Click the button below to enter the Hiddify key.",
            reply_markup=reply_markup
        )

async def reject_order(update: Update, context: ContextTypes.DEFAULT_TYPE, order_id: int):
    """Reject order"""
    from database.db_manager import get_order, update_order_status, get_user
    
    order = get_order(order_id)
    if not order:
        await update.callback_query.message.reply_text("Order not found.")
        return
    
    update_order_status(order_id, "rejected")
    user = get_user(order.user_id)
    
    try:
        await update.callback_query.message.delete()
    except:
        pass
    
    await context.bot.send_message(
        chat_id=order.user_id,
        text=f"Your order {order.order_no} has been rejected.\nReason: Payment verification failed.\nPlease try again."
    )
    
    await context.bot.send_message(
        chat_id=update.effective_user.id,
        text=f"❌ ORDER REJECTED\nOrder: {order.order_no}\nUser: {user.first_name}"
    )

async def ask_for_hiddify_key(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Ask admin to enter Hiddify key"""
    query = update.callback_query
    await query.answer()
    
    data = query.data
    order_id = int(data.replace("enter_key_", ""))
    
    # Store that admin is entering key for this order
    context.user_data['entering_hiddify_key_for'] = order_id
    
    await query.message.edit_text(
        f"🔑 ENTER HIDDIFY KEY\n\n"
        f"Order ID: {order_id}\n\n"
        f"Please send the Hiddify key in this format:\n\n"
        f"<code>KEY|EXPIRY_DATE</code>\n\n"
        f"Example:\n"
        f"<code>ss://Y2hhY2hhMjAtaWV0Zi1wb2x5MTMwNTp...@152.42.181.16:18354|2026-05-18</code>\n\n"
        f"Type /cancel to cancel.",
        parse_mode="HTML"
    )

async def receive_hiddify_key(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Receive and process Hiddify key from admin"""
    user_id = update.effective_user.id
    
    # Check if admin is entering a key
    order_id = context.user_data.get('entering_hiddify_key_for')
    if not order_id:
        return False
    
    text = update.message.text
    
    if "|" not in text:
        await update.message.reply_text(
            "❌ Invalid format!\n\n"
            "Please use: KEY|EXPIRY_DATE\n\n"
            "Example: ss://example@server:port|2026-05-18"
        )
        return True
    
    # Parse key and expiry date
    parts = text.split("|", 1)
    key_value = parts[0].strip()
    expiry_date_str = parts[1].strip()
    
    # Validate expiry date
    try:
        expiry_date = datetime.strptime(expiry_date_str, "%Y-%m-%d")
    except:
        await update.message.reply_text(
            "❌ Invalid date format!\n\n"
            "Use YYYY-MM-DD format.\n"
            "Example: 2026-05-18"
        )
        return True
    
    # Save key to database
    from database.db_manager import get_order, save_key, get_user
    
    order = get_order(order_id)
    if not order:
        await update.message.reply_text(f"Order {order_id} not found.")
        context.user_data.pop('entering_hiddify_key_for', None)
        return True
    
    # Save key
    save_key(order_id, order.user_id, "hiddify", key_value, expiry_date)
    
    # Send key to user
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("🛒 Buy VPN", callback_data="main_buy")],
        [InlineKeyboardButton("🔑 How to Add VPN Key", callback_data="main_howto")],
        [InlineKeyboardButton("❓ Help", callback_data="main_help")]
    ])
    
    days_left = (expiry_date - datetime.now()).days
    
    user_message = (
        f"✅ Your Hiddify VPN Key is ready!\n\n"
        f"VPN Type: HIDDIFY\n"
        f"Plan: {order.plan_name}\n\n"
        f"Key (copy this):\n<code>{key_value}</code>\n\n"
        f"Expiry Date: {expiry_date.strftime('%Y-%m-%d')}\n"
        f"Days Left: {days_left} days\n\n"
        f"For installation instructions, click 'How to Add VPN Key' button.\n\n"
        f"Thank you!"
    )
    
    await context.bot.send_message(
        chat_id=order.user_id,
        text=user_message,
        parse_mode="HTML",
        reply_markup=keyboard
    )
    
    # Confirm to admin
    await update.message.reply_text(
        f"✅ Hiddify key sent to user {order.user_id} for order {order.order_no}\n\n"
        f"Key: {key_value[:50]}...\n"
        f"Expires: {expiry_date.strftime('%Y-%m-%d')}"
    )
    
    # Clear the entering key state
    context.user_data.pop('entering_hiddify_key_for', None)
    
    return True

async def send_key_to_user(bot, user_id, key_value, expiry_date, vpn_type, plan_name):
    """Send VPN key to user"""
    from database.db_manager import get_user
    
    user = get_user(user_id)
    days_left = (expiry_date - datetime.now()).days if expiry_date else None
    
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("🛒 Buy VPN", callback_data="main_buy")],
        [InlineKeyboardButton("🔑 How to Add VPN Key", callback_data="main_howto")],
        [InlineKeyboardButton("❓ Help", callback_data="main_help")]
    ])
    
    if vpn_type == "outline" and plan_name != "Unlimited":
        message = (
            f"✅ Your VPN Key is ready!\n\n"
            f"VPN Type: {vpn_type.upper()}\n"
            f"Plan: {plan_name}\n\n"
            f"Key (copy this):\n<code>{key_value}</code>\n\n"
            f"For installation instructions, click 'How to Add VPN Key' button.\n\n"
            f"Thank you!"
        )
    else:
        message = (
            f"✅ Your VPN Key is ready!\n\n"
            f"VPN Type: {vpn_type.upper()}\n"
            f"Plan: {plan_name}\n\n"
            f"Key (copy this):\n<code>{key_value}</code>\n\n"
            f"Expiry Date: {expiry_date.strftime('%Y-%m-%d')}\n"
            f"Days Left: {days_left} days\n\n"
            f"For installation instructions, click 'How to Add VPN Key' button.\n\n"
            f"Thank you!"
        )
    
    await bot.send_message(
        chat_id=user_id, 
        text=message, 
        parse_mode="HTML",
        reply_markup=keyboard
    )
    print(f"Key sent to user {user_id}")