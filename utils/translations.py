# translations.py - Full Multi-Language Support

TRANSLATIONS = {
    "en": {
        # Welcome & Main Menu
        "welcome": "🎉 *Welcome to VPN Store Bot!*",
        "welcome_back": "🎉 *Welcome back!*",
        "select_language": "🌐 *Please select your language:*",
        "language_changed": "✅ *Language changed to English!*",
        "main_menu": "🎉 *Welcome!*\n\nPlease select a service from the menu below.",
        "please_use_buttons": "Please use the buttons below.",
        
        # Menu Buttons
        "btn_buy_vpn": "🛒 Buy VPN",
        "btn_how_to": "🔑 How to Add VPN Key",
        "btn_help": "❓ Help",
        
        # VPN Selection
        "select_vpn": "Select VPN Service:",
        "outline_vpn": "📡 Outline VPN",
        "hiddify_vpn": "🔐 Hiddify VPN",
        
        # Plans
        "select_plan": "Select {} Plan:",
        "plan_outline": "Outline VPN Plan",
        "plan_hiddify": "Hiddify VPN Plan",
        
        # Payment
        "select_payment": "Select payment method:",
        "plan_label": "📦 Plan: {}",
        "price_label": "💰 Price: {} Ks",
        "final_amount": "💵 Final Amount: {} Ks",
        "referral_discount": "🎉 Referral Discount: {}% off",
        "pay_kpay": "💚 KPay",
        "pay_wavepay": "💙 WavePay",
        "cancel_order": "❌ Cancel Order",
        
        # Payment Info
        "order_no": "📋 *Order No:* `{}`",
        "send_payment_to": "*Please send payment to:*",
        "phone_label": "📞 *Phone:* `{}`",
        "name_label": "👤 *Name:* {}",
        "amount_label": "💰 *Amount:* `{} Ks`",
        "bill_note_warning": "⚠️ *IMPORTANT - BILL NOTE:*\nPlease write `BILL` in the note/remark field.\n❌ DO NOT write anything else (no order number, no name).",
        "after_payment": "_After payment, please send the screenshot._",
        "auto_cancel_warning": "_⚠️ Order will auto-cancel in 15 minutes._",
        "session_expired": "_Session expired. Please start over._",
        "order_failed": "_Failed to create order. Please try again._",
        
        # Screenshot
        "screenshot_received": "✅ *Screenshot received!*\n\n_Please wait. Admin will verify and send your VPN Key shortly._",
        "no_pending_order": "❌ *No pending order found.*\n\n_Please start over with /start_",
        "send_screenshot": "_Please send a screenshot image._",
        "order_not_found": "_Order not found._",
        
        # Key Message
        "key_ready": "✅ <b>Your VPN Key is ready!</b>",
        "vpn_type_label": "<b>VPN Type:</b> {}",
        "plan_label_html": "<b>Plan:</b> {}",
        "key_label": "<b>Key (click to copy):</b>",
        "expiry_label": "<b>Expiry Date:</b> {}",
        "days_left_label": "<b>Days Left:</b> {} days",
        "no_expiry": "Data limit plan (no expiry)",
        "thank_you": "<b>Thank you!</b>",
        "install_instruction": "<i>For installation instructions, click 'How to Add VPN Key' button.</i>",
        
        # Help Menu
        "help_menu": "❓ *Help Menu*\n\nSelect an option below:",
        "my_keys": "📋 My Keys",
        "my_orders": "📜 My Orders",
        "usage_stats": "📊 Usage Statistics",
        "invoice": "🧾 Invoice",
        "faq": "❓ FAQ",
        "referral_link": "🔗 Referral Link",
        "change_language": "🌐 Change Language",
        "contact_admin": "📞 Contact Admin",
        "back": "🔙 Back",
        
        # My Keys
        "no_keys": "🔑 *No Active Keys*\n\n_You don't have any active VPN keys._\n\nBuy a VPN to get a key!",
        "your_keys": "🔑 *YOUR ACTIVE KEYS*\n\n",
        "vpn": "📡 VPN: {}",
        "key_value": "🔑 Key:",
        "expires": "📅 Expires: {}",
        "status_expired": "⏳ Status: ❌ Expired",
        "status_today": "⏳ Status: ⚠️ Expires today",
        "days_left": "⏳ Days Left: {} days",
        "type_data_limit": "📊 Type: Data limit plan (no expiry)",
        
        # My Orders
        "no_orders": "📜 *No Orders Found*\n\n_You haven't placed any orders yet._",
        "your_orders": "📜 *YOUR ORDER HISTORY*\n\n",
        "order_no_label": "📋 Order: {}",
        "order_plan": "📦 Plan: {}",
        "order_amount": "💰 Amount: {} Ks",
        "order_date": "📅 Date: {}",
        "order_status": "📊 Status: {}",
        "status_pending": "⏳ PENDING",
        "status_approved": "✅ APPROVED",
        "status_rejected": "❌ REJECTED",
        "status_cancelled": "🚫 CANCELLED",
        
        # Usage Statistics
        "usage_stats_title": "📊 *Your Usage Statistics*\n\n",
        "active_keys": "🔑 *Active Keys:* {}",
        "expired_keys": "⏰ *Expired Keys:* {}",
        "total_spent": "💰 *Total Spent:* {} Ks",
        "total_orders": "📦 *Total Orders:* {}",
        "outline_keys": "📡 *Outline Keys:* {}",
        "hiddify_keys": "🔐 *Hiddify Keys:* {}",
        
        # Invoice
        "invoice_title": "🧾 *INVOICE*\n━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n",
        "invoice_order_no": "📋 *Order No:* `{}`",
        "invoice_date": "📅 *Date:* {}",
        "invoice_name": "👤 *Name:* {}",
        "invoice_plan": "📦 *Plan:* {}",
        "invoice_amount": "💰 *Amount:* {} Ks",
        "invoice_payment": "💳 *Payment:* {}",
        "invoice_status": "📊 *Status:* {}",
        "invoice_approved": "📅 *Approved:* {}",
        "invoice_thank_you": "━━━━━━━━━━━━━━━━━━━━━━━━━━\n*Thank you!*",
        "download_invoice": "📥 Download as Text",
        
        # FAQ
        "faq_title": "❓ *Frequently Asked Questions*\n\nSelect a question:",
        "faq_how_to_add": "🔑 How to Add Key",
        "faq_payment_methods": "💳 Payment Methods",
        "faq_refund": "❌ Refund Policy",
        "faq_speed": "🚀 Speed Issues",
        "faq_expired": "⚠️ Expired Key",
        "faq_back": "🔙 Back to FAQ",
        
        # FAQ Answers
        "faq_how_to_add_answer": "🔑 HOW TO ADD VPN KEY\n\nOutline VPN:\n1. Download Outline app\n2. Open app, click '+'\n3. Copy and paste your key\n4. Click Connect\n\nHiddify VPN:\n1. Download Hiddify app\n2. Open app, click '+'\n3. Copy and paste your key\n4. Click Connect",
        "faq_payment_answer": "💳 PAYMENT METHODS\n\nWe accept:\n• KPay - 09420974005\n• WavePay - 09420974005\n\nAfter payment, send screenshot with order number.",
        "faq_refund_answer": "❌ REFUND POLICY\n\nNo refunds after VPN key is delivered.\nPlease test with a small plan first.",
        "faq_speed_answer": "🚀 SPEED ISSUES\n\nIf you experience slow speed:\n1. Try changing server\n2. Check your internet connection\n3. Contact admin for assistance",
        "faq_expired_answer": "⚠️ EXPIRED KEY\n\nYour key is still active.\nThis FAQ is for general information.\nCheck your key expiry in 'My Keys' section.",
        
        # Contact Admin
        "contact_admin_title": "📞 *CONTACT ADMIN*\n\n_Please type your message below._\n_Admin will reply as soon as possible._\n\nType /cancel to cancel.",
        "message_sent": "✅ *Message sent to admin!*\n\n_You will receive a reply shortly._",
        "admin_reply": "📩 *ADMIN REPLY*\n\n{}\n\n_This is an automated reply._",
        "reply_usage": "📝 *Usage:* `/reply [user_id] [message]`",
        "reply_sent": "✅ *Reply sent to user* `{}`",
        
        # Referral
        "referral_title": "🔗 *REFERRAL PROGRAM*\n\nInvite friends and get 10% OFF!",
        "how_it_works": "*How it works:*\n• Share your unique link with friends\n• When they sign up and buy, you get 10% OFF on ALL your purchases\n• Your friend gets 10% OFF on their FIRST purchase",
        "your_link": "*Your Referral Link:*\n`{}`",
        "your_stats": "*Your Stats:*\n👥 Friends referred: {}\n🎉 Discount: 10% OFF on all your purchases",
        "share_link": "📤 Share Link",
        
        # Admin Panel
        "admin_panel": "🔧 **Admin Panel**\n\nSelect an option:",
        "admin_users": "👥 User List",
        "admin_stats": "📊 Statistics",
        "admin_detailed_stats": "📈 Detailed Stats",
        "admin_rating_stats": "⭐ Rating Stats",
        "admin_server_status": "🖥️ Server Status",
        "admin_pending": "⏳ Pending Orders",
        "admin_broadcast": "📢 Broadcast",
        "admin_reply_user": "💬 Reply to User",
        "admin_export_csv": "📥 Export Users CSV",
        "admin_google_sheet": "📊 Google Sheet",
        "admin_close": "❌ Close",
        
        # Server Status
        "checking_status": "🔄 *Checking server status...*",
        "server_status_title": "🖥️ *Server Status Dashboard*\n\n",
        "outline_online": "📡 *Outline Server:* ✅ ONLINE\n   📊 Keys: {}",
        "outline_offline": "📡 *Outline Server:* ❌ OFFLINE\n   ⚠️ Error: {}",
        "last_check": "📅 *Last Check:* {}",
        "refresh": "🔄 Refresh",
        
        # Rating Stats
        "rating_stats_title": "📊 *Rating Statistics*\n\n",
        "total_ratings": "📝 Total Ratings: {}",
        "avg_rating": "⭐ Average Rating: {:.1f}/5.0",
        "distribution": "*Distribution:*",
        "stars_5": "⭐ 5 stars: {} ({:.1f}%)",
        "stars_4": "⭐⭐ 4 stars: {}",
        "stars_3": "⭐⭐⭐ 3 stars: {}",
        "stars_2": "⭐⭐⭐⭐ 2 stars: {}",
        "stars_1": "⭐⭐⭐⭐⭐ 1 star: {}",
        
        # Feedback
        "feedback_request": "📝 *Rate your VPN service*\n\nAre you satisfied with your *{}* VPN?\n\nPlease rate us:\n\n⭐ 1 - Very Bad\n⭐⭐ 2 - Bad\n⭐⭐⭐ 3 - Good\n⭐⭐⭐⭐ 4 - Very Good\n⭐⭐⭐⭐⭐ 5 - Excellent\n\nSend a number 1-5",
        "feedback_thanks": "✅ *Thank you!* Your feedback is greatly appreciated.",
        
        # Broadcast
        "broadcast_mode": "📢 **Broadcast Mode**\n\nPlease send me the message you want to broadcast to all users.\n\nType /cancel to cancel broadcast.",
        "broadcast_complete": "✅ *Broadcast completed!*\n\n📤 Sent to: {} users\n❌ Failed: {} users",
        
        # Expiry Notification
        "expiry_warning": "⚠️ *Your VPN Key is expiring soon!*\n\n📦 VPN: {}\n📅 Expiry Date: {}\n⏳ Days Left: {} days\n\nPlease purchase a new plan with /start",
        
        # Auto Cancel
        "auto_cancelled": "❌ Your order #{} has been automatically cancelled.\n\nReason: No screenshot received within 15 minutes.\n\nPlease start a new purchase with /start",
    },
    
    "my": {
        # Welcome & Main Menu
        "welcome": "🎉 *VPN Store Bot* မှ ကြိုဆိုပါသည်။",
        "welcome_back": "🎉 *ပြန်လည်ကြိုဆိုပါသည်။*",
        "select_language": "🌐 *ကျေးဇူးပြု၍ ဘာသာစကားရွေးချယ်ပါ။*",
        "language_changed": "✅ *ဘာသာစကားကို မြန်မာသို့ ပြောင်းလိုက်ပါပြီ။*",
        "main_menu": "🎉 *ကြိုဆိုပါသည်။*\n\nအောက်ပါ menu များမှ သင်လိုအပ်သော ဝန်ဆောင်မှုကို ရွေးချယ်နိုင်ပါသည်။",
        "please_use_buttons": "ကျေးဇူးပြု၍ အောက်ပါခလုတ်များကိုသာ နှိပ်ပါ။",
        
        # Menu Buttons
        "btn_buy_vpn": "🛒 VPN ဝယ်ယူရန်",
        "btn_how_to": "🔑 VPN Key ထည့်နည်း",
        "btn_help": "❓ အကူအညီ",
        
        # VPN Selection
        "select_vpn": "VPN ဝန်ဆောင်မှုရွေးချယ်ပါ:",
        "outline_vpn": "📡 Outline VPN",
        "hiddify_vpn": "🔐 Hiddify VPN",
        
        # Plans
        "select_plan": "{} Plan ရွေးချယ်ပါ:",
        "plan_outline": "Outline VPN Plan",
        "plan_hiddify": "Hiddify VPN Plan",
        
        # Payment
        "select_payment": "ငွေပေးချေမည့်နည်းလမ်းရွေးချယ်ပါ:",
        "plan_label": "📦 Plan: {}",
        "price_label": "💰 စျေးနှုန်း: {} Ks",
        "final_amount": "💵 ပေးရမည့်ငွေ: {} Ks",
        "referral_discount": "🎉 Referral Discount: {}% off",
        "pay_kpay": "💚 KPay",
        "pay_wavepay": "💙 WavePay",
        "cancel_order": "❌ အော်ဒါဖျက်မည်",
        
        # Payment Info
        "order_no": "📋 *အော်ဒါအမှတ်:* `{}`",
        "send_payment_to": "*အောက်ပါအကောင့်သို့ ငွေလွှဲပါ:*",
        "phone_label": "📞 *ဖုန်း:* `{}`",
        "name_label": "👤 *အမည်:* {}",
        "amount_label": "💰 *လွှဲရမည့်ငွေ:* `{} Ks`",
        "bill_note_warning": "⚠️ *အရေးကြီး - BILL NOTE:*\nnote/remark နေရာတွင် `BILL` လို့သာ ရေးပါ။\n❌ အခြားဘာမှ ထပ်မရေးပါနှင့် (အော်ဒါအမှတ်၊ နာမည် မထည့်ရ)။",
        "after_payment": "_ငွေလွှဲပြီးပါက screenshot ပို့ပေးပါ။_",
        "auto_cancel_warning": "_⚠️ 15 မိနစ်အတွင်း Screenshot မပို့ပါက အော်ဒါအလိုအလျောက်ပျက်သွားမည်။_",
        "session_expired": "_အချိန်ကုန်သွားပါပြီ။ /start နှိပ်ပြီး ပြန်စပါ။_",
        "order_failed": "_အော်ဒါမအောင်မြင်ပါ။ ကျေးဇူးပြု၍ ပြန်လည်ကြိုးစားပါ။_",
        
        # Screenshot
        "screenshot_received": "✅ *Screenshot လက်ခံရရှိပါပြီ။*\n\n_ကျေးဇူးပြု၍ ခေတ္တစောင့်ဆိုင်းပါ။ Admin မှ အတည်ပြုပြီးပါက VPN Key ပို့ပေးပါမည်။_",
        "no_pending_order": "❌ *ဆိုင်းငံ့ထားသော အော်ဒါမရှိပါ။*\n\n_/start နှိပ်ပြီး ပြန်လည်စတင်ပါ။_",
        "send_screenshot": "_ကျေးဇူးပြု၍ screenshot ပုံကို ပို့ပေးပါ။_",
        "order_not_found": "_အော်ဒါမတွေ့ပါ။_",
        
        # Key Message
        "key_ready": "✅ <b>သင်၏ VPN Key ရောက်ရှိပါပြီ။</b>",
        "vpn_type_label": "<b>VPN Type:</b> {}",
        "plan_label_html": "<b>Plan:</b> {}",
        "key_label": "<b>Key (Click to copy):</b>",
        "expiry_label": "<b>သက်တမ်းကုန်ဆုံးမည့်ရက်:</b> {}",
        "days_left_label": "<b>ကျန်ရှိသည့်ရက်:</b> {} ရက်",
        "no_expiry": "Data limit plan (သက်တမ်းမရှိ)",
        "thank_you": "<b>ကျေးဇူးတင်ပါသည်။</b>",
        "install_instruction": "<i>Key ထည့်သွင်းနည်းအတွက် 'VPN Key ထည့်နည်း' ခလုတ်ကို နှိပ်ပါ။</i>",
        
        # Help Menu
        "help_menu": "❓ *အကူအညီမီနူး*\n\nအောက်ပါရွေးချယ်စရာများထဲမှ တစ်ခုကို ရွေးချယ်ပါ။",
        "my_keys": "📋 ကျွန်ုပ်၏ Keys",
        "my_orders": "📜 ကျွန်ုပ်၏ Orders",
        "usage_stats": "📊 အသုံးပြုမှုစာရင်း",
        "invoice": "🧾 ငွေတောင်းခံလွှာ",
        "faq": "❓ အမေးအဖြေများ",
        "referral_link": "🔗 မိတ်ဆက်လင့်ခ်",
        "change_language": "🌐 ဘာသာစကားပြောင်းရန်",
        "contact_admin": "📞 Admin ကိုဆက်သွယ်ရန်",
        "back": "🔙 နောက်သို့",
        
        # My Keys
        "no_keys": "🔑 *သက်ဝင် Key မရှိပါ*\n\n_သင့်တွင် သက်ဝင် VPN Key မရှိပါ။_\n\nVPN ဝယ်ယူရန် /start နှိပ်ပါ။",
        "your_keys": "🔑 *သင်၏ သက်ဝင် Keys များ*\n\n",
        "vpn": "📡 VPN: {}",
        "key_value": "🔑 Key:",
        "expires": "📅 သက်တမ်းကုန်ဆုံးရက်: {}",
        "status_expired": "⏳ အခြေအနေ: ❌ သက်တမ်းကုန်ပြီ",
        "status_today": "⏳ အခြေအနေ: ⚠️ ဒီနေ့ သက်တမ်းကုန်မည်",
        "days_left": "⏳ ကျန်ရက်များ: {} ရက်",
        "type_data_limit": "📊 အမျိုးအစား: Data limit plan (သက်တမ်းမရှိ)",
        
        # My Orders
        "no_orders": "📜 *အော်ဒါမရှိပါ*\n\n_သင်သည် အော်ဒါတစ်ခုမှ မထားရှိသေးပါ။_",
        "your_orders": "📜 *သင်၏ အော်ဒါမှတ်တမ်း*\n\n",
        "order_no_label": "📋 အော်ဒါအမှတ်: {}",
        "order_plan": "📦 Plan: {}",
        "order_amount": "💰 ပမာဏ: {} Ks",
        "order_date": "📅 ရက်စွဲ: {}",
        "order_status": "📊 အခြေအနေ: {}",
        "status_pending": "⏳ ဆိုင်းငံ့",
        "status_approved": "✅ အတည်ပြု",
        "status_rejected": "❌ ငြင်းပယ်",
        "status_cancelled": "🚫 ဖျက်သိမ်း",
        
        # Usage Statistics
        "usage_stats_title": "📊 *သင်၏ အသုံးပြုမှု စာရင်းအင်း*\n\n",
        "active_keys": "🔑 *သက်ဝင် Keys:* {}",
        "expired_keys": "⏰ *သက်တမ်းကုန် Keys:* {}",
        "total_spent": "💰 *စုစုပေါင်းသုံးစွဲမှု:* {} Ks",
        "total_orders": "📦 *စုစုပေါင်း Orders:* {}",
        "outline_keys": "📡 *Outline Keys:* {}",
        "hiddify_keys": "🔐 *Hiddify Keys:* {}",
        
        # Invoice
        "invoice_title": "🧾 *ငွေတောင်းခံလွှာ / INVOICE*\n━━━━━━━━━━━━━━━━━━━━━━━━━━\n\n",
        "invoice_order_no": "📋 *အော်ဒါအမှတ်:* `{}`",
        "invoice_date": "📅 *ရက်စွဲ:* {}",
        "invoice_name": "👤 *အမည်:* {}",
        "invoice_plan": "📦 *Plan:* {}",
        "invoice_amount": "💰 *ပမာဏ:* {} Ks",
        "invoice_payment": "💳 *ငွေပေးချေနည်း:* {}",
        "invoice_status": "📊 *အခြေအနေ:* {}",
        "invoice_approved": "📅 *အတည်ပြုရက်:* {}",
        "invoice_thank_you": "━━━━━━━━━━━━━━━━━━━━━━━━━━\n*ကျေးဇူးတင်ပါသည်။*",
        "download_invoice": "📥 စာသားဖိုင်ဒေါင်းလုဒ်",
        
        # FAQ
        "faq_title": "❓ *အမေးအဖြေများ*\n\nမေးခွန်းတစ်ခုကို ရွေးချယ်ပါ။",
        "faq_how_to_add": "🔑 Key ထည့်သွင်းနည်း",
        "faq_payment_methods": "💳 ငွေပေးချေနည်းများ",
        "faq_refund": "❌ ငွေပြန်အမ်းမူဝါဒ",
        "faq_speed": "🚀 အမြန်နှုန်းပြဿနာများ",
        "faq_expired": "⚠️ သက်တမ်းကုန်ဆုံးခြင်း",
        "faq_back": "🔙 အမေးအဖြေများသို့",
        
        # FAQ Answers
        "faq_how_to_add_answer": "🔑 VPN KEY ထည့်သွင်းနည်း\n\nOutline VPN:\n1. Outline အက်ပ်ကို ဒေါင်းလုဒ်လုပ်ပါ\n2. အက်ပ်ဖွင့်ပြီး '+' ကိုနှိပ်ပါ\n3. သင့် Key ကို ကူးထည့်ပါ\n4. Connect ကိုနှိပ်ပါ\n\nHiddify VPN:\n1. Hiddify အက်ပ်ကို ဒေါင်းလုဒ်လုပ်ပါ\n2. အက်ပ်ဖွင့်ပြီး '+' ကိုနှိပ်ပါ\n3. သင့် Key ကို ကူးထည့်ပါ\n4. Connect ကိုနှိပ်ပါ",
        "faq_payment_answer": "💳 ငွေပေးချေနည်းများ\n\nအောက်ပါနည်းလမ်းများဖြင့် ပေးချေနိုင်ပါသည်။\n• KPay - 09420974005\n• WavePay - 09420974005\n\nငွေလွှဲပြီးပါက အော်ဒါအမှတ်ဖြင့် screenshot ပို့ပါ။",
        "faq_refund_answer": "❌ ငွေပြန်အမ်းခြင်းမူဝါဒ\n\nVPN Key ပေးအပ်ပြီးပါက ငွေပြန်အမ်းခြင်း မရှိပါ။\nမသေချာပါက အသေးစား Plan ဖြင့် စမ်းသပ်ပါ။",
        "faq_speed_answer": "🚀 အမြန်နှုန်းပြဿနာများ\n\nအမြန်နှုန်းနှေးနေပါက:\n1. Server ပြောင်းကြည့်ပါ\n2. သင့်အင်တာနက်ချိတ်ဆက်မှုကို စစ်ဆေးပါ\n3. Admin ကို ဆက်သွယ်ပါ",
        "faq_expired_answer": "⚠️ သက်တမ်းကုန်ဆုံးခြင်း\n\nသင့် Key သည် အသုံးပြုနိုင်ဆဲဖြစ်သည်။\nဤ FAQ သည် ယေဘုယျအချက်အလက်အတွက်ဖြစ်သည်။\nသက်တမ်းကို 'My Keys' တွင် စစ်ဆေးပါ။",
        
        # Contact Admin
        "contact_admin_title": "📞 *ADMIN ကိုဆက်သွယ်ရန်*\n\n_ကျေးဇူးပြု၍ သင့်စာကို အောက်တွင်ရိုက်ထည့်ပါ။_\n_Admin မှ အမြန်ဆုံးပြန်လည်ဖြေကြားပါမည်။_\n\nType /cancel to cancel.",
        "message_sent": "✅ *စာပို့ပြီးပါပြီ။*\n\n_Admin မှ ပြန်လည်ဖြေကြားပါမည်။_",
        "admin_reply": "📩 *ADMIN REPLY*\n\n{}\n\n_ဤသည် အလိုအလျောက် ပြန်ကြားချက်ဖြစ်ပါသည်။_",
        "reply_usage": "📝 *အသုံးပြုနည်း:* `/reply [user_id] [message]`",
        "reply_sent": "✅ *အကြောင်းပြန်စာ ပို့ပြီးပါပြီ* `{}`",
        
        # Referral
        "referral_title": "🔗 *မိတ်ဆက်အစီအစဉ်*\n\nသူငယ်ချင်းများကို ဖိတ်ခေါ်ပြီး 10% လျှော့စျေးရယူလိုက်ပါ။",
        "how_it_works": "*ဘယ်လိုအလုပ်လုပ်လဲ:*\n• သင့် unique link ကို သူငယ်ချင်းများထံ မျှဝေပါ\n• သူတို့ sign up လုပ်ပြီး ဝယ်ယူပါက သင်သည် သင်ဝယ်ယူတိုင်း 10% လျှော့စျေးရမည်\n• သင့်သူငယ်ချင်းသည် ပထမဆုံးဝယ်ယူမှုအတွက် 10% လျှော့စျေးရမည်",
        "your_link": "*သင့် Referral Link:*\n`{}`",
        "your_stats": "*သင့်စာရင်းအင်း:*\n👥 ဖိတ်ခေါ်ပြီးသူများ: {}\n🎉 လျှော့စျေး: သင်ဝယ်ယူတိုင်း 10% off",
        "share_link": "📤 Link မျှဝေရန်",
        
        # Admin Panel
        "admin_panel": "🔧 **Admin Panel**\n\nရွေးချယ်စရာတစ်ခုခုကို ရွေးပါ:",
        "admin_users": "👥 အသုံးပြုသူစာရင်း",
        "admin_stats": "📊 စာရင်းအင်းများ",
        "admin_detailed_stats": "📈 အသေးစိတ်စာရင်းအင်း",
        "admin_rating_stats": "⭐ အကဲဖြတ်ချက်စာရင်း",
        "admin_server_status": "🖥️ Server အခြေအနေ",
        "admin_pending": "⏳ ဆိုင်းငံ့ထားသော Orders",
        "admin_broadcast": "📢 သတင်းပို့ရန်",
        "admin_reply_user": "💬 အသုံးပြုသူကိုပြန်ကြားရန်",
        "admin_export_csv": "📥 CSV ဖိုင်ထုတ်ရန်",
        "admin_google_sheet": "📊 Google Sheet",
        "admin_close": "❌ ပိတ်ရန်",
        
        # Server Status
        "checking_status": "🔄 *Server အခြေအနေ စစ်ဆေးနေသည်...*",
        "server_status_title": "🖥️ *Server အခြေအနေ*\n\n",
        "outline_online": "📡 *Outline Server:* ✅ အလုပ်လုပ်နေသည်\n   📊 Keys: {}",
        "outline_offline": "📡 *Outline Server:* ❌ အလုပ်မလုပ်ပါ\n   ⚠️ အမှား: {}",
        "last_check": "📅 *နောက်ဆုံးစစ်ဆေးချိန်:* {}",
        "refresh": "🔄 ပြန်လည်စစ်ဆေးရန်",
        
        # Rating Stats
        "rating_stats_title": "📊 *အကဲဖြတ်ချက်စာရင်းအင်း*\n\n",
        "total_ratings": "📝 စုစုပေါင်းအကဲဖြတ်ချက်များ: {}",
        "avg_rating": "⭐ ပျမ်းမျှအမှတ်: {:.1f}/5.0",
        "distribution": "*အမှတ်အလိုက် ဖြန့်ဝေမှု:*",
        "stars_5": "⭐ 5 မှတ်: {} ({:.1f}%)",
        "stars_4": "⭐⭐ 4 မှတ်: {}",
        "stars_3": "⭐⭐⭐ 3 မှတ်: {}",
        "stars_2": "⭐⭐⭐⭐ 2 မှတ်: {}",
        "stars_1": "⭐⭐⭐⭐⭐ 1 မှတ်: {}",
        
        # Feedback
        "feedback_request": "📝 *သင်၏ VPN ဝန်ဆောင်မှုကို အကဲဖြတ်ပေးပါ*\n\nသင်ဝယ်ယူထားသော *{}* VPN ဝန်ဆောင်မှုကို ကျေနပ်ပါသလား။\n\nကျေးဇူးပြု၍ အကဲဖြတ်ချက်ပေးပါ။\n\n⭐ 1 - အလွန်ဆိုး\n⭐⭐ 2 - ဆိုး\n⭐⭐⭐ 3 - ကောင်း\n⭐⭐⭐⭐ 4 - အလွန်ကောင်း\n⭐⭐⭐⭐⭐ 5 - အလွန်အထူးကောင်း\n\nနံပါတ်တစ်ခုခုကို ရိုက်ထည့်ပါ။",
        "feedback_thanks": "✅ *ကျေးဇူးတင်ပါသည်။* သင်၏ အကဲဖြတ်ချက်အတွက် ကျေးဇူးတင်ပါသည်။",
        
        # Broadcast
        "broadcast_mode": "📢 **သတင်းပို့ရန်**\n\nကျေးဇူးပြု၍ အသုံးပြုသူအားလုံးထံ ပို့လိုသော စာကို ရိုက်ထည့်ပါ။\n\nဖျက်သိမ်းရန် /cancel ရိုက်ပါ။",
        "broadcast_complete": "✅ *သတင်းပို့ခြင်း ပြီးစီးပါပြီ။*\n\n📤 ပို့ပြီးသူ: {} ဦး\n❌ မပို့ရသေးသူ: {} ဦး",
        
        # Expiry Notification
        "expiry_warning": "⚠️ *သင်၏ VPN Key သက်တမ်းကုန်ဆုံးတော့မည်။*\n\n📦 VPN: {}\n📅 သက်တမ်းကုန်ဆုံးမည့်ရက်: {}\n⏳ ကျန်ရှိသည့်ရက်: {} ရက်\n\nကျေးဇူးပြု၍ အသစ်ဝယ်ယူရန် /start ကိုနှိပ်ပါ။",
        
        # Auto Cancel
        "auto_cancelled": "❌ သင်၏ အော်ဒါအမှတ် #{} အား အလိုအလျောက် ဖျက်လိုက်ပါသည်။\n\nအကြောင်းရင်း: 15 မိနစ်အတွင်း Screenshot မပို့ပါ။\n\nကျေးဇူးပြု၍ /start နှိပ်ပြီး ပြန်လည်ဝယ်ယူနိုင်ပါသည်။",
    }
}

def get_text(key: str, lang: str = "en", **kwargs) -> str:
    """Get translated text by key"""
    text = TRANSLATIONS.get(lang, TRANSLATIONS["en"]).get(key, key)
    if kwargs:
        try:
            return text.format(**kwargs)
        except (IndexError, KeyError):
            return text
    return text