from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
from database.db_manager import get_session
from database.models import User, Order, Key
from datetime import datetime, timedelta
import pandas as pd
import io

app = Flask(__name__)
CORS(app)

# Admin credentials (သင်ပြောင်းလို့ရပါတယ်)
ADMIN_USERNAME = "admin"
ADMIN_PASSWORD = "vpnstore2024"

def check_auth(username, password):
    return username == ADMIN_USERNAME and password == ADMIN_PASSWORD

@app.route('/')
def index():
    return render_template('dashboard.html')

@app.route('/api/login', methods=['POST'])
def login():
    data = request.json
    if check_auth(data.get('username'), data.get('password')):
        return jsonify({"success": True, "message": "Login successful"})
    return jsonify({"success": False, "message": "Invalid credentials"}), 401

@app.route('/api/stats')
def get_stats():
    session = get_session()
    try:
        from sqlalchemy import func
        
        total_users = session.query(User).count()
        total_orders = session.query(Order).count()
        pending_orders = session.query(Order).filter(Order.status == "pending").count()
        approved_orders = session.query(Order).filter(Order.status == "approved").count()
        rejected_orders = session.query(Order).filter(Order.status == "rejected").count()
        
        total_revenue = session.query(func.sum(Order.final_price)).filter(Order.status == "approved").scalar() or 0
        
        today = datetime.now().date()
        today_start = datetime(today.year, today.month, today.day)
        today_revenue = session.query(func.sum(Order.final_price)).filter(
            Order.status == "approved", Order.approved_at >= today_start
        ).scalar() or 0
        
        # Last 7 days orders
        last_7_days = []
        for i in range(6, -1, -1):
            day = datetime.now() - timedelta(days=i)
            day_start = datetime(day.year, day.month, day.day)
            day_end = day_start + timedelta(days=1)
            count = session.query(Order).filter(
                Order.created_at >= day_start,
                Order.created_at < day_end
            ).count()
            last_7_days.append({
                "date": day.strftime("%Y-%m-%d"),
                "count": count
            })
        
        # Outline vs Hiddify stats
        outline_orders = session.query(Order).filter(Order.vpn_type == "outline").count()
        hiddify_orders = session.query(Order).filter(Order.vpn_type == "hiddify").count()
        
        outline_revenue = session.query(func.sum(Order.final_price)).filter(
            Order.vpn_type == "outline", Order.status == "approved"
        ).scalar() or 0
        
        hiddify_revenue = session.query(func.sum(Order.final_price)).filter(
            Order.vpn_type == "hiddify", Order.status == "approved"
        ).scalar() or 0
        
        return jsonify({
            "total_users": total_users,
            "total_orders": total_orders,
            "pending_orders": pending_orders,
            "approved_orders": approved_orders,
            "rejected_orders": rejected_orders,
            "total_revenue": total_revenue,
            "today_revenue": today_revenue,
            "last_7_days": last_7_days,
            "outline_orders": outline_orders,
            "hiddify_orders": hiddify_orders,
            "outline_revenue": outline_revenue,
            "hiddify_revenue": hiddify_revenue
        })
    finally:
        session.close()

@app.route('/api/users')
def get_users():
    session = get_session()
    try:
        from sqlalchemy import func
        
        users = session.query(User).order_by(User.created_at.desc()).all()
        user_list = []
        for user in users:
            total_spent = session.query(func.sum(Order.final_price)).filter(
                Order.user_id == user.user_id,
                Order.status == "approved"
            ).scalar() or 0
            
            user_list.append({
                "id": user.user_id,
                "username": user.username or "",
                "first_name": user.first_name or "",
                "language": user.language,
                "referral_code": user.referral_code,
                "total_orders": user.total_orders,
                "total_spent": total_spent,
                "joined": user.created_at.strftime("%Y-%m-%d %H:%M")
            })
        return jsonify(user_list)
    finally:
        session.close()

@app.route('/api/orders')
def get_orders():
    session = get_session()
    try:
        orders = session.query(Order).order_by(Order.created_at.desc()).limit(200).all()
        order_list = []
        for order in orders:
            order_list.append({
                "id": order.id,
                "order_no": order.order_no,
                "user_id": order.user_id,
                "vpn_type": order.vpn_type,
                "plan_name": order.plan_name,
                "amount": order.final_price,
                "payment": order.payment_method,
                "status": order.status,
                "created_at": order.created_at.strftime("%Y-%m-%d %H:%M"),
                "approved_at": order.approved_at.strftime("%Y-%m-%d %H:%M") if order.approved_at else None,
                "screenshot": order.screenshot_file_id
            })
        return jsonify(order_list)
    finally:
        session.close()

@app.route('/api/order/<int:order_id>/status', methods=['POST'])
def update_order_status(order_id):
    from database.db_manager import update_order_status, get_order, get_user
    from datetime import datetime
    
    data = request.json
    new_status = data.get('status')
    
    if new_status not in ['approved', 'rejected']:
        return jsonify({"success": False, "message": "Invalid status"}), 400
    
    order = get_order(order_id)
    if not order:
        return jsonify({"success": False, "message": "Order not found"}), 404
    
    # Update status in database
    update_order_status(order_id, new_status, datetime.now() if new_status == 'approved' else None)
    
    # Update Google Sheet
    try:
        from utils.google_sheet import update_order_status_in_sheet
        update_order_status_in_sheet(order.order_no, new_status)
    except:
        pass
    
    return jsonify({"success": True, "message": f"Order {new_status}"})

@app.route('/api/export/users')
def export_users():
    session = get_session()
    try:
        from sqlalchemy import func
        
        users = session.query(User).all()
        data = []
        for user in users:
            total_spent = session.query(func.sum(Order.final_price)).filter(
                Order.user_id == user.user_id,
                Order.status == "approved"
            ).scalar() or 0
            
            data.append({
                "User ID": user.user_id,
                "Username": user.username or "",
                "Name": user.first_name or "",
                "Language": user.language,
                "Referral Code": user.referral_code,
                "Total Orders": user.total_orders,
                "Total Spent (Ks)": total_spent,
                "Join Date": user.created_at.strftime("%Y-%m-%d %H:%M")
            })
        
        df = pd.DataFrame(data)
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='Users', index=False)
        output.seek(0)
        
        return send_file(output, download_name=f"users_export_{datetime.now().strftime('%Y%m%d')}.xlsx", as_attachment=True)
    finally:
        session.close()

@app.route('/api/export/orders')
def export_orders():
    session = get_session()
    try:
        orders = session.query(Order).order_by(Order.created_at.desc()).all()
        data = []
        for order in orders:
            data.append({
                "Order No": order.order_no,
                "User ID": order.user_id,
                "VPN Type": order.vpn_type,
                "Plan": order.plan_name,
                "Amount (Ks)": order.final_price,
                "Payment": order.payment_method,
                "Status": order.status,
                "Created At": order.created_at.strftime("%Y-%m-%d %H:%M"),
                "Approved At": order.approved_at.strftime("%Y-%m-%d %H:%M") if order.approved_at else ""
            })
        
        df = pd.DataFrame(data)
        output = io.BytesIO()
        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            df.to_excel(writer, sheet_name='Orders', index=False)
        output.seek(0)
        
        return send_file(output, download_name=f"orders_export_{datetime.now().strftime('%Y%m%d')}.xlsx", as_attachment=True)
    finally:
        session.close()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)