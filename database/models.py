from sqlalchemy import Column, Integer, String, Float, Boolean, DateTime, ForeignKey, Text
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, unique=True, nullable=False)
    username = Column(String, nullable=True)
    first_name = Column(String, nullable=True)
    language = Column(String, default="en")
    referral_code = Column(String, unique=True, nullable=False)
    referred_by = Column(Integer, nullable=True)
    total_orders = Column(Integer, default=0)
    total_discount_earned = Column(Float, default=0)
    created_at = Column(DateTime, default=datetime.now)

class Order(Base):
    __tablename__ = "orders"
    
    id = Column(Integer, primary_key=True)
    order_no = Column(String, unique=True, nullable=False)
    user_id = Column(Integer, nullable=False)
    vpn_type = Column(String, nullable=False)
    plan_name = Column(String, nullable=False)
    price = Column(Float, nullable=False)
    discount_applied = Column(Float, default=0)
    final_price = Column(Float, nullable=False)
    payment_method = Column(String, nullable=False)
    screenshot_file_id = Column(String, nullable=True)
    status = Column(String, default="pending")  # pending, approved, rejected, cancelled
    created_at = Column(DateTime, default=datetime.now)
    approved_at = Column(DateTime, nullable=True)
    expiry_date = Column(DateTime, nullable=True)
    rating = Column(Integer, nullable=True)  # 1-5 stars for feedback
    feedback = Column(String, nullable=True)

class Key(Base):
    __tablename__ = "keys"
    
    id = Column(Integer, primary_key=True)
    order_id = Column(Integer, nullable=False)
    user_id = Column(Integer, nullable=False)
    vpn_type = Column(String, nullable=False)
    key_value = Column(Text, nullable=False)
    expiry_date = Column(DateTime, nullable=True)  # Allow NULL for data-based plans
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.now)

class ReferralUsage(Base):
    __tablename__ = "referral_usage"
    
    id = Column(Integer, primary_key=True)
    referrer_user_id = Column(Integer, nullable=False)
    referred_user_id = Column(Integer, nullable=False)
    order_id = Column(Integer, nullable=False)
    discount_percent = Column(Float, default=10)
    created_at = Column(DateTime, default=datetime.now)