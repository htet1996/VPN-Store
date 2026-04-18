from utils.translations import get_text
from utils.order_id_generator import generate_order_no, get_expiry_date
from utils.outline_api import create_outline_key, delete_outline_key, list_outline_keys
from utils.formatter import (
    bold, italic, bold_italic, code, code_block,
    format_phone, format_price, format_discount, format_days_left,
    format_expiry_date, format_order_no, format_amount, format_vpn_type,
    format_plan_name, format_payment_method, format_status,
    format_key_message, format_order_summary, format_payment_info
)