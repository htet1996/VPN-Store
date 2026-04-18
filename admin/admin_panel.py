from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from config import ADMIN_IDS
from datetime import datetime, timedelta

async def admin_panel(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show admin panel"""
    user_id = update.effective_user.id
    
    # Check if user is admin
    if user_id not in ADMIN_IDS:
        await update.message.reply_text("⛔ You are not authorized to use this command.")
        return
    
    keyboard = [
        [InlineKeyboardButton("👥 User List", callback_data="admin_users")],
        [InlineKeyboardButton("📊 Statistics", callback_data="admin_stats")],
        [InlineKeyboardButton("📈 Detailed Stats", callback_data="admin_detailed_stats")],
        [InlineKeyboardButton("⏳ Pending Orders", callback_data="admin_pending")],
        [InlineKeyboardButton("📢 Broadcast", callback_data="admin_broadcast")],
        [InlineKeyboardButton("💬 Reply to User", callback_data="admin_reply")],
        [InlineKeyboardButton("📥 Export Users CSV", callback_data="admin_export_csv")],
        [InlineKeyboardButton("❌ Close", callback_data="admin_close")]
    ]
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    # Check if it's a callback or new message
    if update.callback_query:
        await update.callback_query.message.edit_text("🔧 **Admin Panel**\n\nSelect an option:", parse_mode="Markdown", reply_markup=reply_markup)
    else:
        await update.message.reply_text("🔧 **Admin Panel**\n\nSelect an option:", parse_mode="Markdown", reply_markup=reply_markup)

async def handle_admin_callback(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle admin panel callbacks"""
    query = update.callback_query
    await query.answer()
    
    user_id = update.effective_user.id
    
    # Check if user is admin
    if user_id not in ADMIN_IDS:
        await query.message.edit_text("⛔ Unauthorized.")
        return
    
    data = query.data
    
    if data == "admin_users":
        await show_user_list(update, context)
    
    elif data == "admin_stats":
        await show_statistics(update, context)
    
    elif data == "admin_detailed_stats":
        await show_detailed_statistics(update, context)
    
    elif data == "admin_pending":
        await show_pending_orders(update, context)
    
    elif data == "admin_broadcast":
        await start_broadcast(update, context)
    
    elif data == "admin_reply":
        await ask_for_user_id(update, context)
    
    elif data == "admin_export_csv":
        await export_users_csv(update, context)
    
    elif data == "admin_back":
        # Go back to admin panel
        await admin_panel(update, context)
    
    elif data == "admin_close":
        await query.message.delete()

async def show_user_list(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show list of all users"""
    from database.db_manager import get_session
    from database.models import User, Order
    from sqlalchemy import func
    
    session = get_session()
    try:
        users = session.query(User).order_by(User.created_at.desc()).limit(50).all()
        
        if not users:
            await update.callback_query.message.edit_text("No users found.")
            return
        
        text = "👥 **User List (Last 50)**\n\n"
        for user in users:
            # Get user's total spent
            total_spent = session.query(func.sum(Order.final_price)).filter(
                Order.user_id == user.user_id,
                Order.status == "approved"
            ).scalar() or 0
            
            text += f"🆔 ID: `{user.user_id}`\n"
            text += f"👤 Name: {user.first_name or 'N/A'}\n"
            text += f"🔗 Referral: `{user.referral_code}`\n"
            text += f"💰 Spent: {total_spent:,.0f} Ks\n"
            text += f"📅 Joined: {user.created_at.strftime('%Y-%m-%d')}\n"
            text += "─" * 20 + "\n"
        
        keyboard = [[InlineKeyboardButton("🔙 Back", callback_data="admin_back")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.callback_query.message.edit_text(text, parse_mode="Markdown", reply_markup=reply_markup)
    finally:
        session.close()

async def show_statistics(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show basic bot statistics"""
    from database.db_manager import get_session
    from database.models import User, Order
    from sqlalchemy import func
    
    session = get_session()
    try:
        total_users = session.query(User).count()
        total_orders = session.query(Order).count()
        pending_orders = session.query(Order).filter(Order.status == "pending").count()
        approved_orders = session.query(Order).filter(Order.status == "approved").count()
        rejected_orders = session.query(Order).filter(Order.status == "rejected").count()
        cancelled_orders = session.query(Order).filter(Order.status == "cancelled").count()
        
        total_revenue = session.query(func.sum(Order.final_price)).filter(Order.status == "approved").scalar() or 0
        
        # Today's revenue
        today = datetime.now().date()
        today_start = datetime(today.year, today.month, today.day)
        today_revenue = session.query(func.sum(Order.final_price)).filter(
            Order.status == "approved",
            Order.approved_at >= today_start
        ).scalar() or 0
        
        # This month's revenue
        month_start = datetime(today.year, today.month, 1)
        month_revenue = session.query(func.sum(Order.final_price)).filter(
            Order.status == "approved",
            Order.approved_at >= month_start
        ).scalar() or 0
        
        text = "📊 **Bot Statistics**\n\n"
        text += f"👥 Total Users: {total_users}\n"
        text += f"📦 Total Orders: {total_orders}\n"
        text += f"⏳ Pending Orders: {pending_orders}\n"
        text += f"✅ Approved Orders: {approved_orders}\n"
        text += f"❌ Rejected Orders: {rejected_orders}\n"
        text += f"🚫 Cancelled Orders: {cancelled_orders}\n\n"
        text += f"💰 Total Revenue: {total_revenue:,.0f} Ks\n"
        text += f"📅 Today's Revenue: {today_revenue:,.0f} Ks\n"
        text += f"📆 This Month: {month_revenue:,.0f} Ks\n"
        
        keyboard = [
            [InlineKeyboardButton("📈 More Details", callback_data="admin_detailed_stats")],
            [InlineKeyboardButton("🔙 Back", callback_data="admin_back")]
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.callback_query.message.edit_text(text, parse_mode="Markdown", reply_markup=reply_markup)
    finally:
        session.close()

async def show_detailed_statistics(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show detailed statistics"""
    from database.db_manager import get_session
    from database.models import User, Order
    from sqlalchemy import func
    
    session = get_session()
    try:
        total_users = session.query(User).count()
        
        # Orders by VPN type
        outline_orders = session.query(Order).filter(Order.vpn_type == "outline").count()
        hiddify_orders = session.query(Order).filter(Order.vpn_type == "hiddify").count()
        
        # Revenue by VPN type
        outline_revenue = session.query(func.sum(Order.final_price)).filter(
            Order.vpn_type == "outline",
            Order.status == "approved"
        ).scalar() or 0
        
        hiddify_revenue = session.query(func.sum(Order.final_price)).filter(
            Order.vpn_type == "hiddify",
            Order.status == "approved"
        ).scalar() or 0
        
        # Top 5 plans
        top_plans = session.query(
            Order.plan_name,
            func.count(Order.id).label('count'),
            func.sum(Order.final_price).label('revenue')
        ).filter(Order.status == "approved").group_by(Order.plan_name).order_by(func.count(Order.id).desc()).limit(5).all()
        
        text = "📈 **Detailed Statistics**\n\n"
        text += f"**By VPN Type:**\n"
        text += f"📡 Outline: {outline_orders} orders ({outline_revenue:,.0f} Ks)\n"
        text += f"🔐 Hiddify: {hiddify_orders} orders ({hiddify_revenue:,.0f} Ks)\n\n"
        
        text += f"**Top 5 Plans:**\n"
        for plan in top_plans:
            text += f"📌 {plan.plan_name}: {plan.count} orders ({plan.revenue:,.0f} Ks)\n"
        
        text += f"\n**Referral Stats:**\n"
        referred_users = session.query(User).filter(User.referred_by.isnot(None)).count()
        if total_users > 0:
            text += f"👥 Referred Users: {referred_users}\n"
            text += f"📊 Referral Rate: {round(referred_users/total_users*100, 1)}% of total\n"
        else:
            text += f"👥 Referred Users: {referred_users}\n"
        
        keyboard = [[InlineKeyboardButton("🔙 Back", callback_data="admin_back")]]
        reply_markup = InlineKeyboardMarkup(keyboard)
        
        await update.callback_query.message.edit_text(text, parse_mode="Markdown", reply_markup=reply_markup)
    finally:
        session.close()

async def show_pending_orders(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Show all pending orders"""
    from database.db_manager import get_pending_orders
    
    orders = get_pending_orders()
    
    if not orders:
        await update.callback_query.message.edit_text("No pending orders.")
        return
    
    # Store pending orders in context for navigation
    context.user_data['admin_pending_orders'] = [(o.id, o.order_no) for o in orders]
    context.user_data['admin_pending_index'] = 0
    
    await show_pending_order_detail(update, context, 0)

async def show_pending_order_detail(update: Update, context: ContextTypes.DEFAULT_TYPE, index: int):
    """Show specific pending order detail"""
    orders = context.user_data.get('admin_pending_orders', [])
    
    if not orders or index >= len(orders):
        await update.callback_query.message.edit_text("No more orders.")
        return
    
    order_id, order_no = orders[index]
    
    from database.db_manager import get_order_by_no, get_user
    order = get_order_by_no(order_no)
    
    if not order:
        await update.callback_query.message.edit_text("Order not found.")
        return
    
    # Get user info
    user = get_user(order.user_id)
    
    text = f"📋 **Order Details**\n\n"
    text += f"🆔 Order No: `{order.order_no}`\n"
    text += f"👤 User ID: `{order.user_id}`\n"
    text += f"👤 Username: @{user.username if user else 'N/A'}\n"
    text += f"👤 Name: {user.first_name if user else 'N/A'}\n"
    text += f"📦 VPN: {order.vpn_type.upper()}\n"
    text += f"📌 Plan: {order.plan_name}\n"
    text += f"💰 Price: {order.final_price:,.0f} Ks\n"
    text += f"💳 Payment: {order.payment_method.upper()}\n"
    text += f"📅 Date: {order.created_at.strftime('%Y-%m-%d %H:%M')}\n"
    text += f"⏳ Status: {order.status}\n"
    
    # Navigation buttons
    keyboard = []
    
    # Approve / Reject buttons
    keyboard.append([
        InlineKeyboardButton("✅ Approve", callback_data=f"approve_order_{order.id}"),
        InlineKeyboardButton("❌ Reject", callback_data=f"reject_order_{order.id}")
    ])
    
    # Navigation
    nav_buttons = []
    if index > 0:
        nav_buttons.append(InlineKeyboardButton("◀️ Previous", callback_data="admin_pending_prev"))
    if index < len(orders) - 1:
        nav_buttons.append(InlineKeyboardButton("Next ▶️", callback_data="admin_pending_next"))
    
    if nav_buttons:
        keyboard.append(nav_buttons)
    
    keyboard.append([InlineKeyboardButton("🔙 Back to Admin Panel", callback_data="admin_back")])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    # If there's a screenshot
    if order.screenshot_file_id:
        try:
            await update.callback_query.message.delete()
            await update.callback_query.message.reply_photo(
                photo=order.screenshot_file_id,
                caption=text,
                parse_mode="Markdown",
                reply_markup=reply_markup
            )
            return
        except:
            pass
    
    await update.callback_query.message.edit_text(text, parse_mode="Markdown", reply_markup=reply_markup)

async def start_broadcast(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Start broadcast process"""
    context.user_data['broadcast_mode'] = True
    await update.callback_query.message.edit_text(
        "📢 **Broadcast Mode**\n\n"
        "Please send me the message you want to broadcast to all users.\n\n"
        "Type /cancel to cancel broadcast.",
        parse_mode="Markdown"
    )

async def ask_for_user_id(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Ask for user ID to reply to"""
    context.user_data['reply_mode'] = True
    await update.callback_query.message.edit_text(
        "💬 **Reply to User**\n\n"
        "Please send me the User ID you want to reply to.\n\n"
        "Example: `123456789`\n\n"
        "Type /cancel to cancel.",
        parse_mode="Markdown"
    )

async def export_users_csv(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Export all users to CSV file"""
    from database.db_manager import get_session
    from database.models import User, Order
    from sqlalchemy import func
    import csv
    import io
    from datetime import datetime
    
    session = get_session()
    try:
        users = session.query(User).all()
        
        # Create CSV in memory
        output = io.StringIO()
        writer = csv.writer(output)
        
        # Write header
        writer.writerow(['User ID', 'Username', 'First Name', 'Referral Code', 'Referred By', 
                        'Total Orders', 'Total Spent', 'Join Date', 'Language'])
        
        for user in users:
            # Get total spent
            total_spent = session.query(func.sum(Order.final_price)).filter(
                Order.user_id == user.user_id,
                Order.status == "approved"
            ).scalar() or 0
            
            writer.writerow([
                user.user_id,
                user.username or '',
                user.first_name or '',
                user.referral_code,
                user.referred_by or '',
                user.total_orders,
                total_spent,
                user.created_at.strftime('%Y-%m-%d %H:%M:%S'),
                user.language
            ])
        
        # Send file to admin
        output.seek(0)
        await update.callback_query.message.reply_document(
            document=io.BytesIO(output.getvalue().encode('utf-8')),
            filename=f"users_export_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
            caption=f"📊 User Export - {len(users)} users"
        )
        
        await update.callback_query.message.reply_text("✅ CSV file sent!")
        
    except Exception as e:
        await update.callback_query.message.reply_text(f"❌ Error exporting users: {e}")
    finally:
        session.close()

# Navigation handlers
async def handle_pending_navigation(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Handle pending orders navigation"""
    query = update.callback_query
    await query.answer()
    
    data = query.data
    
    if data == "admin_pending_next":
        current_index = context.user_data.get('admin_pending_index', 0)
        new_index = current_index + 1
        context.user_data['admin_pending_index'] = new_index
        await show_pending_order_detail(update, context, new_index)
    
    elif data == "admin_pending_prev":
        current_index = context.user_data.get('admin_pending_index', 0)
        new_index = current_index - 1
        context.user_data['admin_pending_index'] = new_index
        await show_pending_order_detail(update, context, new_index)