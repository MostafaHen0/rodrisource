"""
🔥 Rodrigo Userbot - أداة الحصول على Session String
استخدم هذا السكريبت مرة واحدة للحصول على SESSION_STRING
ثم أضفها في config.env
"""

import asyncio
from telethon.sync import TelegramClient
from telethon.sessions import StringSession

print("""
╔══════════════════════════════════════╗
║     🔥  RODRIGO - Session Generator  ║
║   المطور: @M_A_171 | @x_aa_a        ║
╚══════════════════════════════════════╝

📌 هتلاقي API_ID و API_HASH على:
   https://my.telegram.org
""")

api_id = int(input("🔑 API_ID: "))
api_hash = input("🔑 API_HASH: ")
phone = input("📱 رقم التليفون (مع كود الدولة، مثال: +201234567890): ")

with TelegramClient(StringSession(), api_id, api_hash) as client:
    client.connect()
    if not client.is_user_authorized():
        client.send_code_request(phone)
        code = input("📩 أدخل الكود اللي جالك: ")
        try:
            client.sign_in(phone, code)
        except Exception:
            password = input("🔐 أدخل كلمة مرور التحقق بخطوتين: ")
            client.sign_in(password=password)
    session = client.session.save()
    print(f"""
╔══════════════════════════════════════╗
║  ✅ تم الحصول على الجلسة بنجاح!     ║
╚══════════════════════════════════════╝

🔑 SESSION_STRING:
{session}

📋 انسخ السطر ده وحطه في config.env

⚠️ تحذير: لا تشارك هذا مع أي أحد!

🔥 Rodrigo | @x_aa_a
""")
