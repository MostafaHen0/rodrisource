import asyncio
import re
from telethon import events
from telethon.tl.types import MessageEntityUrl, MessageEntityTextUrl
from rodrigo.__main__ import client
from rodrigo.config import Config
from rodrigo.helpers import is_sudo
from rodrigo.database import Database

PREFIX = Config.PREFIX

@client.on(events.NewMessage(pattern=rf"\{PREFIX}antilink(?: |$)(.*)", outgoing=True))
async def toggle_antilink(event):
    if not is_sudo(event.sender_id):
        return
    arg = event.pattern_match.group(1).strip().lower()
    if arg in ("on", "تفعيل", "1"):
        Database.set(f"antilink_{event.chat_id}", True)
        await event.edit(
            f"🔗 **Anti-Link: مفعّل** ✅\n\n"
            f"أي رابط يُرسل سيُحذف تلقائياً\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    else:
        Database.set(f"antilink_{event.chat_id}", False)
        await event.edit(
            f"🔗 **Anti-Link: معطّل** ❌\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )

@client.on(events.NewMessage(incoming=True))
async def check_antilink(event):
    if event.out:
        return
    if not Database.get(f"antilink_{event.chat_id}"):
        return
    msg_text = event.text or ""
    has_link = False
    if event.entities:
        for entity in event.entities:
            if isinstance(entity, (MessageEntityUrl, MessageEntityTextUrl)):
                has_link = True
                break
    if not has_link:
        url_pattern = re.compile(r'https?://\S+|www\.\S+|t\.me/\S+')
        if url_pattern.search(msg_text):
            has_link = True
    if has_link:
        try:
            await event.delete()
        except:
            pass

@client.on(events.NewMessage(pattern=rf"\{PREFIX}antiarab(?: |$)(.*)", outgoing=True))
async def toggle_antiarab(event):
    if not is_sudo(event.sender_id):
        return
    arg = event.pattern_match.group(1).strip().lower()
    state = arg in ("on", "تفعيل", "1")
    Database.set(f"antiarab_{event.chat_id}", state)
    status = "✅ مفعّل" if state else "❌ معطّل"
    await event.edit(
        f"🔤 **Anti-Arabic: {status}**\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(incoming=True))
async def check_antiarab(event):
    if event.out:
        return
    if not Database.get(f"antiarab_{event.chat_id}"):
        return
    text = event.text or ""
    arabic_pattern = re.compile(r'[\u0600-\u06FF]')
    if arabic_pattern.search(text):
        try:
            await event.delete()
        except:
            pass

@client.on(events.NewMessage(pattern=rf"\{PREFIX}antibot(?: |$)(.*)", outgoing=True))
async def toggle_antibot(event):
    if not is_sudo(event.sender_id):
        return
    arg = event.pattern_match.group(1).strip().lower()
    state = arg in ("on", "تفعيل", "1")
    Database.set(f"antibot_{event.chat_id}", state)
    status = "✅ مفعّل" if state else "❌ معطّل"
    await event.edit(
        f"🤖 **Anti-Bot: {status}**\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.ChatAction)
async def check_antibot(event):
    if event.user_joined or event.user_added:
        if not Database.get(f"antibot_{event.chat_id}"):
            return
        user = await event.get_user()
        if user and user.bot:
            try:
                await client.kick_participant(event.chat_id, user.id)
            except:
                pass

@client.on(events.NewMessage(pattern=rf"\{PREFIX}antiflood(?: |$)(.*)", outgoing=True))
async def toggle_antiflood(event):
    if not is_sudo(event.sender_id):
        return
    args = event.pattern_match.group(1).strip().split()
    if not args:
        current = Database.get(f"antiflood_{event.chat_id}")
        status = f"مفعّل ({current} رسائل)" if current else "معطّل"
        return await event.edit(
            f"🌊 **Anti-Flood:** {status}\n\n"
            f"لتفعيل: `.antiflood 5` (عدد الرسائل)\n"
            f"لتعطيل: `.antiflood off`\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    if args[0].lower() in ("off", "معطل", "0"):
        Database.delete(f"antiflood_{event.chat_id}")
        await event.edit(f"🌊 **Anti-Flood: معطّل**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    else:
        try:
            limit = int(args[0])
            Database.set(f"antiflood_{event.chat_id}", limit)
            await event.edit(
                f"🌊 **Anti-Flood: مفعّل** ({limit} رسائل/10ث)\n\n"
                f"🔥 **Rodrigo** | {Config.CHANNEL}"
            )
        except:
            await event.edit("❌ أدخل عدداً صحيحاً")

flood_count = {}

@client.on(events.NewMessage(incoming=True))
async def check_antiflood(event):
    if event.out:
        return
    limit = Database.get(f"antiflood_{event.chat_id}")
    if not limit:
        return
    key = f"{event.chat_id}_{event.sender_id}"
    flood_count[key] = flood_count.get(key, 0) + 1
    if flood_count[key] >= limit:
        flood_count[key] = 0
        try:
            from telethon.tl.functions.channels import EditBannedRequest
            from telethon.tl.types import ChatBannedRights
            import time
            mute_rights = ChatBannedRights(
                until_date=int(time.time()) + 60,
                send_messages=True
            )
            await client(EditBannedRequest(event.chat_id, event.sender_id, mute_rights))
        except:
            pass
    async def reset():
        await asyncio.sleep(10)
        flood_count.pop(key, None)
    asyncio.create_task(reset())

@client.on(events.NewMessage(pattern=rf"\{PREFIX}settings$", outgoing=True))
async def show_settings(event):
    al = "✅" if Database.get(f"antilink_{event.chat_id}") else "❌"
    aa = "✅" if Database.get(f"antiarab_{event.chat_id}") else "❌"
    ab = "✅" if Database.get(f"antibot_{event.chat_id}") else "❌"
    af = Database.get(f"antiflood_{event.chat_id}")
    afl = f"✅ ({af})" if af else "❌"
    wl = "✅" if Database.get_welcome(event.chat_id) else "❌"
    gl = "✅" if Database.get_goodbye(event.chat_id) else "❌"
    rl = "✅" if Database.get_rules(event.chat_id) else "❌"
    await event.edit(
        f"⚙️ **إعدادات الشات**\n\n"
        f"🔗 Anti-Link: {al}\n"
        f"🔤 Anti-Arabic: {aa}\n"
        f"🤖 Anti-Bot: {ab}\n"
        f"🌊 Anti-Flood: {afl}\n"
        f"👋 Welcome: {wl}\n"
        f"👋 Goodbye: {gl}\n"
        f"📋 Rules: {rl}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}antispam(?: |$)(.*)", outgoing=True))
async def toggle_antispam(event):
    if not is_sudo(event.sender_id):
        return
    arg = event.pattern_match.group(1).strip().lower()
    state = arg in ("on", "تفعيل", "1")
    Database.set(f"antispam_{event.chat_id}", state)
    status = "✅ مفعّل" if state else "❌ معطّل"
    await event.edit(
        f"🚫 **Anti-Spam: {status}**\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}captcha(?: |$)(.*)", outgoing=True))
async def toggle_captcha(event):
    if not is_sudo(event.sender_id):
        return
    arg = event.pattern_match.group(1).strip().lower()
    state = arg in ("on", "تفعيل", "1")
    Database.set(f"captcha_{event.chat_id}", state)
    status = "✅ مفعّل" if state else "❌ معطّل"
    await event.edit(
        f"🔐 **Captcha: {status}**\n\n"
        f"💡 الأعضاء الجدد يجب أن يحلوا كابتشا\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )
