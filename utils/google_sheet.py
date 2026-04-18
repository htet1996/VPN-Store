import gspread
from oauth2client.service_account import ServiceAccountCredentials
from datetime import datetime
import os

# Google Sheets setup
SHEET_NAME = "VPN Store Orders"
CREDENTIALS_FILE = "google_credentials.json"  # သင်ဒေါင်းလုဒ်လုပ်ထားတဲ့ JSON ဖိုင်

def get_sheet():
    """Get Google Sheet worksheet"""
    try:
        # Check if credentials file exists
        if not os.path.exists(CREDENTIALS_FILE):
            print(f"⚠️ Google credentials file not found: {CREDENTIALS_FILE}")
            return None
        
        # Setup credentials
        scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
        creds = ServiceAccountCredentials.from_json_keyfile_name(CREDENTIALS_FILE, scope)
        client = gspread.authorize(creds)
        
        # Open sheet
        sheet = client.open(SHEET_NAME).sheet1
        return sheet
    except Exception as e:
        print(f"❌ Google Sheet error: {e}")
        return None

def add_order_to_sheet(order, user):
    """Add order to Google Sheet"""
    sheet = get_sheet()
    if not sheet:
        return False
    
    try:
        # Get the key value if approved
        from database.db_manager import get_key_by_order
        key_obj = get_key_by_order(order.id)
        key_value = key_obj.key_value if key_obj else ""
        
        # Prepare row data
        row = [
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),  # Timestamp
            order.order_no,                                 # Order No
            order.user_id,                                  # User ID
            user.username if user else "",                  # Username
            user.first_name if user else "",                # Name
            order.plan_name,                                # Plan
            order.final_price,                              # Amount
            order.payment_method.upper(),                   # Payment
            order.status,                                   # Status
            key_value                                       # Key
        ]
        
        # Append to sheet
        sheet.append_row(row)
        print(f"✅ Order {order.order_no} added to Google Sheet")
        return True
    except Exception as e:
        print(f"❌ Failed to add to Google Sheet: {e}")
        return False

def update_order_status_in_sheet(order_no, new_status, key_value=""):
    """Update order status in Google Sheet"""
    sheet = get_sheet()
    if not sheet:
        return False
    
    try:
        # Get all records
        records = sheet.get_all_records()
        
        # Find the row with matching order number
        for i, record in enumerate(records, start=2):  # Start from row 2 (after header)
            if str(record.get("Order No")) == str(order_no):
                # Update Status column (column H = 8)
                sheet.update_cell(i, 9, new_status)  # Column I = 9
                
                # Update Key column if provided
                if key_value:
                    sheet.update_cell(i, 10, key_value)  # Column J = 10
                
                print(f"✅ Order {order_no} status updated to {new_status} in Google Sheet")
                return True
        
        print(f"⚠️ Order {order_no} not found in Google Sheet")
        return False
    except Exception as e:
        print(f"❌ Failed to update Google Sheet: {e}")
        return False

def get_pending_orders_from_sheet():
    """Get pending orders from Google Sheet (for admin to review)"""
    sheet = get_sheet()
    if not sheet:
        return []
    
    try:
        records = sheet.get_all_records()
        pending_orders = []
        
        for record in records:
            if record.get("Status") == "pending":
                pending_orders.append({
                    "order_no": record.get("Order No"),
                    "user_id": record.get("User ID"),
                    "username": record.get("Username"),
                    "name": record.get("Name"),
                    "plan": record.get("Plan"),
                    "amount": record.get("Amount"),
                    "payment": record.get("Payment"),
                    "timestamp": record.get("Timestamp")
                })
        
        return pending_orders
    except Exception as e:
        print(f"❌ Failed to get pending orders: {e}")
        return []

def init_sheet_headers():
    """Initialize sheet headers if not exists"""
    sheet = get_sheet()
    if not sheet:
        return
    
    try:
        # Check if sheet is empty
        if not sheet.get_all_values():
            headers = ["Timestamp", "Order No", "User ID", "Username", "Name", "Plan", "Amount", "Payment", "Status", "Key"]
            sheet.append_row(headers)
            print("✅ Google Sheet headers initialized")
    except Exception as e:
        print(f"❌ Failed to initialize sheet headers: {e}")