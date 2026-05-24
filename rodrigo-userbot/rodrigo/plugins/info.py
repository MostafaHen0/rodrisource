import platform
import psutil
import time
from telethon import events
from telethon.tl.types import User, Channel, Chat, UserStatusOnline, UserStatusOffline
from rodrigo.__main__ import client
from rodrigo.config import Config
from rodrigo.helpers import get_uptime, human_size

PREFIX = Config.PREFIX

@client.on(events.NewMessage(pattern=rf"\{PREFIX}id$", outgoing=True))
async def get_id(event):
    text = f"**🆔 معلومات الأيدي**\n\n"
    text += f"💬 الشات: `{event.chat_id}`\n"
    if event.reply_to_msg_id:
        msg = await event.get_reply_message()
        text += f"👤 المستخدم: `{msg.sender_id}`\n"
        text += f"📩 رقم الرسالة: `{msg.id}`\n"
    else:
        text += f"👤 أنت: `{event.sender_id}`\n"
    text += f"\n🔥 **Rodrigo** | {Config.CHANNEL}"
    await event.edit(text)

@client.on(events.NewMessage(pattern=rf"\{PREFIX}userinfo(?: |$)(.*)", outgoing=True))
async def user_info(event):
    if event.reply_to_msg_id:
        msg = await event.get_reply_message()
        user = msg.sender
    else:
        try:
            arg = event.text.split(None, 1)[1].strip()
            user = await client.get_entity(arg)
        except:
            user = await client.get_me()

    if not isinstance(user, User):
        return await event.edit("❌ ده مش يوزر")

    status = "غير معروف"
    if user.status:
        if isinstance(user.status, UserStatusOnline):
            status = "🟢 أونلاين"
        elif isinstance(user.status, UserStatusOffline):
            status = "🔴 أوفلاين"

    text = (
        f"👤 **معلومات المستخدم**\n\n"
        f"📛 الاسم: **{user.first_name or ''} {user.last_name or ''}**\n"
        f"🆔 الأيدي: `{user.id}`\n"
        f"📱 يوزر: @{user.username or 'مفيش'}\n"
        f"📊 الحالة: {status}\n"
        f"🤖 بوت: {'نعم' if user.bot else 'لا'}\n"
        f"✅ مُحقق: {'نعم' if user.verified else 'لا'}\n"
        f"🔗 رابط: [اضغط هنا](tg://user?id={user.id})\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )
    await event.edit(text, parse_mode="md")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}chatinfo$", outgoing=True))
async def chat_info(event):
    chat = await event.get_chat()
    text = f"💬 **معلومات الجروب**\n\n"
    text += f"📛 الاسم: **{chat.title}**\n"
    text += f"🆔 الأيدي: `{chat.id}`\n"
    if hasattr(chat, 'username') and chat.username:
        text += f"🔗 يوزر: @{chat.username}\n"
    if hasattr(chat, 'participants_count') and chat.participants_count:
        text += f"👥 الأعضاء: {chat.participants_count}\n"
    if hasattr(chat, 'megagroup'):
        text += f"📢 سوبر جروب: {'نعم' if chat.megagroup else 'لا'}\n"
    text += f"\n🔥 **Rodrigo** | {Config.CHANNEL}"
    await event.edit(text, parse_mode="md")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}botinfo$", outgoing=True))
async def bot_info(event):
    me = await client.get_me()
    uptime = get_uptime()
    text = (
        f"🔥 **Rodrigo Userbot**\n\n"
        f"👤 الحساب: [{me.first_name}](tg://user?id={me.id})\n"
        f"🆔 الأيدي: `{me.id}`\n"
        f"📌 الإصدار: `{Config.VERSION}`\n"
        f"⏰ وقت التشغيل: `{uptime}`\n"
        f"🌐 المطور: {Config.OWNER_USERNAME}\n"
        f"📢 القناة: {Config.CHANNEL}\n"
        f"👥 الجروب: {Config.GROUP}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )
    await event.edit(text, parse_mode="md")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}sysinfo$", outgoing=True))
async def sys_info(event):
    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory()
    disk = psutil.disk_usage('/')
    text = (
        f"🖥️ **معلومات النظام**\n\n"
        f"💻 النظام: `{platform.system()} {platform.release()}`\n"
        f"🔧 CPU: `{cpu}%`\n"
        f"💾 RAM: `{human_size(ram.used)}/{human_size(ram.total)} ({ram.percent}%)`\n"
        f"💿 Disk: `{human_size(disk.used)}/{human_size(disk.total)} ({disk.percent}%)`\n"
        f"🐍 Python: `{platform.python_version()}`\n"
        f"⏰ Uptime: `{get_uptime()}`\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )
    await event.edit(text)

@client.on(events.NewMessage(pattern=rf"\{PREFIX}ping$", outgoing=True))
async def ping(event):
    start = time.time()
    msg = await event.edit("🏓 Ping...")
    end = time.time()
    ms = round((end - start) * 1000, 2)
    await msg.edit(
        f"🏓 **Pong!**\n\n"
        f"⚡ Speed: `{ms}ms`\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}dc$", outgoing=True))
async def get_dc(event):
    me = await client.get_me()
    dc_map = {
        1: "🇺🇸 MIA, Miami FL, USA",
        2: "🇳🇱 AMS, Amsterdam, Netherlands",
        3: "🇩🇪 FRA, Frankfurt, Germany",
        4: "🇳🇱 AMS, Amsterdam, Netherlands",
        5: "🇸🇬 SIN, Singapore, Singapore",
    }
    dc = getattr(me, 'photo', None)
    dc_id = getattr(dc, 'dc_id', 0) if dc else 0
    location = dc_map.get(dc_id, "غير معروف")
    await event.edit(
        f"🌐 **Telegram DC Info**\n\n"
        f"🖥️ DC ID: `{dc_id}`\n"
        f"📍 الموقع: {location}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}neofetch$", outgoing=True))
async def neofetch(event):
    me = await client.get_me()
    cpu = psutil.cpu_percent()
    ram = psutil.virtual_memory()
    uptime = get_uptime()
    text = (
        f"```\n"
        f"    🔥🔥🔥     User: {me.first_name}\n"
        f"   🔥     🔥   Version: {Config.VERSION}\n"
        f"  🔥  ROD🔥GO  OS: {platform.system()}\n"
        f"   🔥     🔥   CPU: {cpu}%\n"
        f"    🔥🔥🔥     RAM: {ram.percent}%\n"
        f"               Uptime: {uptime}\n"
        f"```\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )
    await event.edit(text)

@client.on(events.NewMessage(pattern=rf"\{PREFIX}uptime$", outgoing=True))
async def show_uptime(event):
    await event.edit(
        f"⏰ **وقت التشغيل:** `{get_uptime()}`\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}speedtest$", outgoing=True))
async def speedtest(event):
    await event.edit("🚀 جاري قياس السرعة...")
    try:
        import speedtest as st
        s = st.Speedtest()
        s.get_best_server()
        download = s.download() / 1_000_000
        upload = s.upload() / 1_000_000
        ping_val = s.results.ping
        await event.edit(
            f"🌐 **Speedtest**\n\n"
            f"📥 تنزيل: `{download:.2f} Mbps`\n"
            f"📤 رفع: `{upload:.2f} Mbps`\n"
            f"🏓 Ping: `{ping_val:.0f} ms`\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}\n\n💡 ثبّت speedtest-cli: `pip install speedtest-cli`")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}myid$", outgoing=True))
async def my_id(event):
    me = await client.get_me()
    await event.edit(f"🆔 **أيديك:** `{me.id}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}profile(?: |$)(.*)", outgoing=True))
async def show_profile(event):
    if event.reply_to_msg_id:
        msg = await event.get_reply_message()
        user = msg.sender
    else:
        try:
            arg = event.text.split(None, 1)
            user = await client.get_entity(arg[1].strip()) if len(arg) > 1 else await client.get_me()
        except:
            user = await client.get_me()
    try:
        photos = await client.get_profile_photos(user)
        if photos:
            await client.send_file(
                event.chat_id,
                photos[0],
                caption=f"📸 صورة البروفايل\n👤 {getattr(user, 'first_name', 'Unknown')}\n\n🔥 **Rodrigo** | {Config.CHANNEL}"
            )
            await event.delete()
        else:
            await event.edit("❌ مفيش صورة بروفايل")
    except Exception as e:
        await event.edit(f"❌ {e}")
