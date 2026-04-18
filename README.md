# 🔥 VPN Store Bot 🔥

<div align="center">

[![Telegram](https://img.shields.io/badge/Telegram-Bot-blue?logo=telegram)](https://t.me/your_bot_username)
[![Python](https://img.shields.io/badge/Python-3.10+-yellow?logo=python)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Status](https://img.shields.io/badge/Status-Online-brightgreen)]()

### 🚀 Complete Telegram VPN Store Bot with Auto Key Generation

</div>

---

## 📌 Features

### 👤 User Features
| Feature | Description |
|---------|-------------|
| 🛒 **Buy VPN** | Purchase Outline & Hiddify VPN plans |
| 💳 **Payment** | KPay / WavePay with QR codes |
| 📸 **Screenshot Upload** | Upload payment proof |
| 🔑 **My Keys** | View all your active VPN keys |
| 📜 **My Orders** | View order history |
| 📞 **Contact Admin** | Direct message to admin |
| ❌ **Cancel Order** | Cancel pending orders |
| 🔗 **Referral System** | Get 10% discount for referrals |
| 🔐 **Hiddify Expiry** | Check your Hiddify VPN expiry |
| ⭐ **Feedback** | Rate the service after 5 days |

### 👨‍💼 Admin Features
| Feature | Description |
|---------|-------------|
| 👥 **User List** | View all registered users |
| 📊 **Statistics** | Basic & detailed analytics |
| ⏳ **Pending Orders** | Approve/Reject orders with screenshot |
| 📢 **Broadcast** | Send message to all users |
| 💬 **Reply to User** | Direct reply to users |
| 📥 **Export CSV** | Export user data to CSV |

### 🤖 Auto Features
| Feature | Description |
|---------|-------------|
| ⏰ **Auto Cancel** | Cancel orders after 15 minutes |
| 📧 **Expiry Notification** | Notify 24h before key expires |
| 📝 **Feedback Request** | Ask for rating after 5 days |

---

## 📦 VPN Plans

### Outline VPN

| Plan | Price | Data Limit |
|------|-------|------------|
| 20GB | 3,000 Ks | 20 GB |
| 50GB | 5,000 Ks | 50 GB |
| 100GB | 8,000 Ks | 100 GB |
| Unlimited | 15,000 Ks | Unlimited (30 days) |

### Hiddify VPN

| Plan | Price | Duration |
|------|-------|----------|
| 1 Month | 5,000 Ks | 30 days |
| 3 Months | 14,000 Ks | 90 days |
| 6 Months | 27,000 Ks | 180 days |
| 1 Year | 50,000 Ks | 365 days |

---

## 🛠️ Installation

### Prerequisites
- Python 3.10+
- Telegram Bot Token (from [@BotFather](https://t.me/BotFather))
- Outline Server (DigitalOcean One-Click)
- KPay/WavePay QR Codes

### Local Setup

```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/vpn-store-bot.git
cd vpn-store-bot

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env with your credentials

# Initialize database
python -c "from database.init_db import init_database; init_database()"

# Run bot
python main.py