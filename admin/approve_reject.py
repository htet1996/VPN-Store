from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from datetime import datetime

# Store pending hiddify keys waiting for input
pending_hiddify_keys = {}

async def send_to_admin_for_approval(bot, admin_id, order, user, screenshot_file_id):
    print(f"📤 send_to_admin_for_approval called for admin {admin_id}")
    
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
        await bot.send_photo(chat_id=admin_id, photo=screenshot_file_id, caption=text, reply_markup=reply_markup)
        print(f"✅ Screenshot sent to admin {admin_id}")
    except Exception as e:
        print(f"❌ Failed: {e}")
        try:
            await bot.send_photo(chat_id=admin_id, photo=screenshot_file_id, reply_markup=reply_markup)
            await bot.send_message(chat_id=admin_id, text=text)
            print(f"✅ Sent separately")
        except Exception as e2:
            print(f"❌ Both failed: {e2}")

async def handle_approve_reject(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data
    print(f"🔔 Clicked: {data}")
    
    if data.startswith("approve_order_"):
        order_id = int(data.replace("approve_order_", ""))
        await approve_order(update, context, order_id)
    elif data.startswith("reject_order_"):
        order_id = int(data.replace("reject_order_", ""))
        await reject_order(update, context, order_id)

async def approve_order(update: Update, context: ContextTypes.DEFAULT_TYPE, order_id: int):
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
        key_value, key_id = create_outline_key(order.plan_name, order.order_no)
        if key_value:
            expiry_date = get_expiry_date(order.plan_name, "outline")
            save_key(order_id, order.user_id, "outline", key_value, expiry_date)
            await send_key_to_user(context.bot, order.user_id, key_value, expiry_date, "outline", order.plan_name)
            
            # Update Google Sheet
            try:
                from utils.google_sheet import update_order_status_in_sheet
                update_order_status_in_sheet(order.order_no, "approved", key_value)
            except Exception as e:
                print(f"Google Sheet update error: {e}")
            
            expiry_text = f"Expires: {expiry_date.strftime('%Y-%m-%d')}" if expiry_date else "No expiry"
            await context.bot.send_message(
                chat_id=update.effective_user.id,
                text=f"✅ ORDER APPROVED\nOrder: {order.order_no}\nUser: {user.first_name}\nPlan: {order.plan_name}\n{expiry_text}"
            )
        else:
            await context.bot.send_message(
                chat_id=update.effective_user.id,
                text=f"❌ Failed to generate key for order {order.order_no}"
            )
    else:
        # Hiddify - ask for key
        context.user_data['pending_hiddify_order_id'] = order_id
        context.user_data['pending_hiddify_user_id'] = order.user_id
        context.user_data['pending_hiddify_order_no'] = order.order_no
        
        await context.bot.send_message(
            chat_id=update.effective_user.id,
            text=f"✅ ORDER APPROVED - NEED HIDDIFY KEY\n\n"
                 f"Order No: {order.order_no}\n"
                 f"User ID: {order.user_id}\n"
                 f"Plan: {order.plan_name}\n\n"
                 f"Please send the Hiddify key in this format:\n"
                 f"KEY_VALUE|EXPIRY_DATE\n\n"
                 f"Example: ss://example@server:port|2026-05-18"
        )

async def reject_order(update: Update, context: ContextTypes.DEFAULT_TYPE, order_id: int):
    from database.db_manager import get_order, update_order_status, get_user
    
    order = get_order(order_id)
    if not order:
        await update.callback_query.message.reply_text("Order not found.")
        return
    
    update_order_status(order_id, "rejected")
    user = get_user(order.user_id)
    
    # Update Google Sheet
    try:
        from utils.google_sheet import update_order_status_in_sheet
        update_order_status_in_sheet(order.order_no, "rejected")
    except Exception as e:
        print(f"Google Sheet update error: {e}")
    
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

async def receive_hiddify_key(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Receive Hiddify key from admin and send to user"""
    user_id = update.effective_user.id
    
    pending_order_id = context.user_data.get('pending_hiddify_order_id')
    if not pending_order_id:
        return False
    
    text = update.message.text.strip()
    
    if "|" not in text:
        await update.message.reply_text(
            "❌ Invalid format!\n\n"
            "Please use: KEY|EXPIRY_DATE\n\n"
            "Example: ss://example@server:port|2026-05-18"
        )
        return True
    
    parts = text.split("|", 1)
    key_value = parts[0].strip()
    expiry_date_str = parts[1].strip()
    
    try:
        expiry_date = datetime.strptime(expiry_date_str, "%Y-%m-%d")
    except:
        await update.message.reply_text("❌ Invalid date format!\n\nUse YYYY-MM-DD format.\nExample: 2026-05-18")
        return True
    
    from database.db_manager import get_order, save_key, get_user
    
    order = get_order(pending_order_id)
    if not order:
        await update.message.reply_text(f"Order {pending_order_id} not found.")
        context.user_data.pop('pending_hiddify_order_id', None)
        return True
    
    # Save key
    save_key(pending_order_id, order.user_id, "hiddify", key_value, expiry_date)
    
    # Update Google Sheet
    try:
        from utils.google_sheet import update_order_status_in_sheet
        update_order_status_in_sheet(order.order_no, "approved", key_value)
    except Exception as e:
        print(f"Google Sheet update error: {e}")
    
    # Send key to user
    await send_key_to_user(context.bot, order.user_id, key_value, expiry_date, "hiddify", order.plan_name)
    
    await update.message.reply_text(f"✅ Hiddify key sent to user {order.user_id} for order {order.order_no}")
    
    context.user_data.pop('pending_hiddify_order_id', None)
    context.user_data.pop('pending_hiddify_user_id', None)
    context.user_data.pop('pending_hiddify_order_no', None)
    
    return True

async def send_key_to_user(bot, user_id, key_value, expiry_date, vpn_type, plan_name):
    from database.db_manager import get_user
    from keyboards.reply_buttons import get_main_menu
    
    user = get_user(user_id)
    days_left = (expiry_date - datetime.now()).days if expiry_date else None
    
    keyboard = InlineKeyboardMarkup([
        [InlineKeyboardButton("🛒 Buy VPN", callback_data="main_buy")],
        [InlineKeyboardButton("🔑 How to Add VPN Key", callback_data="main_howto")],
        [InlineKeyboardButton("❓ Help", callback_data="main_help")]
    ])
    
    # Use HTML parse_mode for better copy support
    if vpn_type == "outline" and plan_name != "Unlimited":
        message = (
            f"✅ <b>Your VPN Key is ready!</b>\n\n"
            f"<b>VPN Type:</b> {vpn_type.upper()}\n"
            f"<b>Plan:</b> {plan_name}\n\n"
            f"<b>Key (click to copy):</b>\n"
            f"<code>{key_value}</code>\n\n"
            f"<i>For installation instructions, click 'How to Add VPN Key' button.</i>\n\n"
            f"<b>Thank you!</b>"
        )
    else:
        message = (
            f"✅ <b>Your VPN Key is ready!</b>\n\n"
            f"<b>VPN Type:</b> {vpn_type.upper()}\n"
            f"<b>Plan:</b> {plan_name}\n\n"
            f"<b>Key (click to copy):</b>\n"
            f"<code>{key_value}</code>\n\n"
            f"<b>Expiry Date:</b> {expiry_date.strftime('%Y-%m-%d')}\n"
            f"<b>Days Left:</b> {days_left} days\n\n"
            f"<i>For installation instructions, click 'How to Add VPN Key' button.</i>\n\n"
            f"<b>Thank you!</b>"
        )
    
    await bot.send_message(
        chat_id=user_id, 
        text=message, 
        parse_mode="HTML",
        reply_markup=keyboard
    )
    print(f"Key sent to user {user_id}")

async def ask_for_hiddify_key(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Ask admin to enter Hiddify key"""
    query = update.callback_query
    await query.answer()
    
    data = query.data
    order_id = int(data.replace("enter_key_", ""))
    
    context.user_data['pending_hiddify_order_id'] = order_id
    
    await query.message.edit_text(
        f"🔑 ENTER HIDDIFY KEY\n\n"
        f"Order ID: {order_id}\n\n"
        f"Please send the Hiddify key in this format:\n\n"
        f"KEY|EXPIRY_DATE\n\n"
        f"Example:\n"
        f"ss://Y2hhY2hhMjAtaWV0Zi1wb2x5MTMwNTp...@152.42.181.16:18354|2026-05-18"
    )