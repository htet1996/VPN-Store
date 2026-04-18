from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from database.models import User, Order, Key, ReferralUsage
from config import DATABASE_URL
from datetime import datetime

# Create engine and session
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False} if "sqlite" in DATABASE_URL else {})
SessionLocal = sessionmaker(bind=engine)

def get_session():
    return SessionLocal()

# ============ USER FUNCTIONS ============

def create_user(user_id, username, first_name, language, referral_code):
    """Create a new user - check if exists first"""
    session = get_session()
    try:
        existing = session.query(User).filter(User.user_id == user_id).first()
        if existing:
            return existing
        
        user = User(
            user_id=user_id,
            username=username,
            first_name=first_name,
            language=language,
            referral_code=referral_code
        )
        session.add(user)
        session.commit()
        return user
    except Exception as e:
        session.rollback()
        print(f"Error creating user: {e}")
        return None
    finally:
        session.close()

def get_user(user_id):
    """Get user by telegram user_id"""
    session = get_session()
    try:
        return session.query(User).filter(User.user_id == user_id).first()
    finally:
        session.close()

def update_user_language(user_id, language):
    """Update user's language preference"""
    session = get_session()
    try:
        user = session.query(User).filter(User.user_id == user_id).first()
        if user:
            user.language = language
            session.commit()
            return True
        return False
    finally:
        session.close()

def get_user_by_referral_code(referral_code):
    """Get user by referral code"""
    session = get_session()
    try:
        return session.query(User).filter(User.referral_code == referral_code).first()
    finally:
        session.close()

def apply_referral(new_user_id, referrer_code):
    """Apply referral when new user signs up"""
    session = get_session()
    try:
        referrer = session.query(User).filter(User.referral_code == referrer_code).first()
        if referrer:
            new_user = session.query(User).filter(User.user_id == new_user_id).first()
            if new_user:
                new_user.referred_by = referrer.user_id
                session.commit()
                return True
        return False
    finally:
        session.close()

# ============ ORDER FUNCTIONS ============

def create_order(order_no, user_id, vpn_type, plan_name, price, discount_applied, final_price, payment_method, screenshot_file_id=None):
    """Create a new order - return order_id only"""
    session = get_session()
    try:
        order = Order(
            order_no=order_no,
            user_id=user_id,
            vpn_type=vpn_type,
            plan_name=plan_name,
            price=price,
            discount_applied=discount_applied,
            final_price=final_price,
            payment_method=payment_method,
            screenshot_file_id=screenshot_file_id,
            status="pending",
            created_at=datetime.now()
        )
        session.add(order)
        session.commit()
        
        # Add to Google Sheet
        try:
            from utils.google_sheet import add_order_to_sheet
            user = get_user(user_id)
            add_order_to_sheet(order, user)
        except Exception as e:
            print(f"Google Sheet error (non-critical): {e}")
        
        return order.id
    except Exception as e:
        session.rollback()
        print(f"Error creating order: {e}")
        return None
    finally:
        session.close()

def get_order(order_id):
    """Get order by ID"""
    session = get_session()
    try:
        return session.query(Order).filter(Order.id == order_id).first()
    finally:
        session.close()

def get_order_by_no(order_no):
    """Get order by order number"""
    session = get_session()
    try:
        return session.query(Order).filter(Order.order_no == order_no).first()
    finally:
        session.close()

def get_pending_orders():
    """Get all pending orders"""
    session = get_session()
    try:
        return session.query(Order).filter(Order.status == "pending").all()
    finally:
        session.close()

def get_user_orders(user_id):
    """Get all orders for a user"""
    session = get_session()
    try:
        return session.query(Order).filter(Order.user_id == user_id).order_by(Order.created_at.desc()).all()
    finally:
        session.close()

def update_order_status(order_id, status, approved_at=None):
    """Update order status"""
    session = get_session()
    try:
        order = session.query(Order).filter(Order.id == order_id).first()
        if order:
            order.status = status
            if approved_at:
                order.approved_at = approved_at
            session.commit()
            return True
        return False
    finally:
        session.close()

def update_order_screenshot(order_id, screenshot_file_id):
    """Update order with screenshot file ID"""
    session = get_session()
    try:
        order = session.query(Order).filter(Order.id == order_id).first()
        if order:
            order.screenshot_file_id = screenshot_file_id
            session.commit()
            return True
        return False
    finally:
        session.close()

def update_order_expiry(order_id, expiry_date):
    """Update order expiry date"""
    session = get_session()
    try:
        order = session.query(Order).filter(Order.id == order_id).first()
        if order:
            order.expiry_date = expiry_date
            session.commit()
            return True
        return False
    finally:
        session.close()

# ============ KEY FUNCTIONS ============

def save_key(order_id, user_id, vpn_type, key_value, expiry_date):
    """Save VPN key to database"""
    session = get_session()
    try:
        key = Key(
            order_id=order_id,
            user_id=user_id,
            vpn_type=vpn_type,
            key_value=key_value,
            expiry_date=expiry_date,
            is_active=True
        )
        session.add(key)
        session.commit()
        update_order_expiry(order_id, expiry_date)
        return key
    finally:
        session.close()

def get_user_keys(user_id):
    """Get all active keys for a user"""
    session = get_session()
    try:
        return session.query(Key).filter(Key.user_id == user_id, Key.is_active == True).all()
    finally:
        session.close()

def get_key_by_order(order_id):
    """Get key by order ID"""
    session = get_session()
    try:
        return session.query(Key).filter(Key.order_id == order_id).first()
    finally:
        session.close()

def deactivate_key(key_id):
    """Deactivate a key"""
    session = get_session()
    try:
        key = session.query(Key).filter(Key.id == key_id).first()
        if key:
            key.is_active = False
            session.commit()
            return True
        return False
    finally:
        session.close()

# ============ REFERRAL FUNCTIONS ============

def save_referral_usage(referrer_user_id, referred_user_id, order_id, discount_percent=10):
    """Save referral usage record"""
    session = get_session()
    try:
        usage = ReferralUsage(
            referrer_user_id=referrer_user_id,
            referred_user_id=referred_user_id,
            order_id=order_id,
            discount_percent=discount_percent
        )
        session.add(usage)
        referrer = session.query(User).filter(User.user_id == referrer_user_id).first()
        if referrer:
            referrer.total_orders += 1
        session.commit()
        return usage
    finally:
        session.close()

def get_referral_discount(user_id):
    """Check if user gets referral discount (10% off)"""
    session = get_session()
    try:
        user = session.query(User).filter(User.user_id == user_id).first()
        if user and user.referred_by:
            used = session.query(ReferralUsage).filter(ReferralUsage.referred_user_id == user_id).first()
            if not used:
                return 10
        return 0
    finally:
        session.close()