from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ContextTypes
from config import ADMIN_IDS, OUTLINE_API_URL
import requests
import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

async def show_server_status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    
    if user_id not in ADMIN_IDS:
        if update.callback_query:
            await update.callback_query.message.reply_text("⛔ Not authorized.")
        else:
            await update.message.reply_text("⛔ Not authorized.")
        return
    
    # Send initial message
    if update.callback_query:
        await update.callback_query.message.edit_text("🔄 *Checking server status...*", parse_mode="Markdown")
    else:
        await update.message.reply_text("🔄 *Checking server status...*", parse_mode="Markdown")
    
    outline_status = await check_outline_server()
    
    text = "🖥️ *Server Status Dashboard*\n\n"
    
    if outline_status["status"] == "online":
        text += f"📡 *Outline Server:* ✅ ONLINE\n"
        text += f"   📊 Keys: {outline_status.get('keys_count', 0)}\n"
    else:
        text += f"📡 *Outline Server:* ❌ OFFLINE\n"
        text += f"   ⚠️ Error: {outline_status.get('error', 'Unknown')}\n"
    
    text += f"\n📅 *Last Check:* {__import__('datetime').datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
    
    keyboard = [[InlineKeyboardButton("🔄 Refresh", callback_data="refresh_status")]]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    if update.callback_query:
        await update.callback_query.message.edit_text(text, parse_mode="Markdown", reply_markup=reply_markup)
    else:
        await update.message.reply_text(text, parse_mode="Markdown", reply_markup=reply_markup)

async def check_outline_server():
    try:
        response = requests.get(
            f"{OUTLINE_API_URL}access-keys",
            verify=False,
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            keys = data.get('accessKeys', [])
            return {
                "status": "online",
                "keys_count": len(keys)
            }
        else:
            return {
                "status": "offline",
                "error": f"HTTP {response.status_code}"
            }
    except requests.exceptions.Timeout:
        return {"status": "offline", "error": "Timeout"}
    except requests.exceptions.ConnectionError:
        return {"status": "offline", "error": "Connection failed"}
    except Exception as e:
        return {"status": "offline", "error": str(e)[:50]}

async def refresh_server_status(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await show_server_status(update, context)