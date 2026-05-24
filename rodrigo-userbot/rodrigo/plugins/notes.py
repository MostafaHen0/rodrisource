from telethon import events
from rodrigo.__main__ import client
from rodrigo.config import Config
from rodrigo.database import Database

PREFIX = Config.PREFIX

@client.on(events.NewMessage(pattern=rf"\{PREFIX}save(?: |$)(.*)", outgoing=True))
async def save_note(event):
    args = event.text.split(None, 2)
    if len(args) < 2:
        return await event.edit("❌ الاستخدام: `.save الاسم النص` أو رد على رسالة")
    name = args[1].lower()
    if event.reply_to_msg_id and len(args) < 3:
        msg = await event.get_reply_message()
        content = msg.text or "📎 محتوى ميديا"
    elif len(args) >= 3:
        content = args[2]
    else:
        return await event.edit("❌ أكتب النص أو رد على رسالة")
    Database.save_note(event.chat_id, name, content)
    await event.edit(
        f"📌 **تم الحفظ**\n\n"
        f"📝 الاسم: `{name}`\n"
        f"📄 المحتوى: {content[:100]}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}get(?: |$)(.*)", outgoing=True))
async def get_note(event):
    name = event.pattern_match.group(1).strip().lower()
    if not name:
        return await event.edit("❌ الاستخدام: `.get الاسم`")
    content = Database.get_note(event.chat_id, name)
    if not content:
        return await event.edit(f"❌ مفيش نوت باسم `{name}`")
    await event.edit(
        f"📌 **{name}**\n\n{content}\n\n🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}clear(?: |$)(.*)", outgoing=True))
async def clear_note(event):
    name = event.pattern_match.group(1).strip().lower()
    if not name:
        return await event.edit("❌ الاستخدام: `.clear الاسم`")
    Database.del_note(event.chat_id, name)
    await event.edit(f"🗑️ **تم حذف النوت:** `{name}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}notes$", outgoing=True))
async def list_notes(event):
    notes = Database.get_notes(event.chat_id)
    if not notes:
        return await event.edit("📭 مفيش نوتس محفوظة في الشات ده")
    text = "📋 **النوتس المحفوظة:**\n\n"
    for name in notes:
        text += f"• `{name}`\n"
    text += f"\n💡 استخدم `.get الاسم` للحصول على النوت\n\n🔥 **Rodrigo** | {Config.CHANNEL}"
    await event.edit(text)

@client.on(events.NewMessage(pattern=rf"\{PREFIX}clearall$", outgoing=True))
async def clear_all_notes(event):
    from rodrigo.database import _load, _save
    data = _load()
    key = f"notes_{event.chat_id}"
    data.pop(key, None)
    _save(data)
    await event.edit(f"🗑️ **تم حذف كل النوتس**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
