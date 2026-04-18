from datetime import datetime, timedelta
import random

def generate_order_no():
    """Generate order number: 20260418001 format"""
    today = datetime.now().strftime("%Y%m%d")
    return f"{today}{random.randint(100, 999)}"

def get_expiry_date(plan_name, vpn_type):
    """Calculate expiry date based on plan"""
    # Only Unlimited plan has expiry date
    if vpn_type == "outline":
        if plan_name == "Unlimited":
            expiry_date = datetime.now() + timedelta(days=30)
            return expiry_date
        else:
            # 20GB, 50GB, 100GB - no expiry
            return None
    else:  # hiddify - all plans have expiry
        days_map = {"1month": 30, "3months": 90, "6months": 180, "1year": 365}
        days = days_map.get(plan_name, 30)
        expiry_date = datetime.now() + timedelta(days=days)
        return expiry_date