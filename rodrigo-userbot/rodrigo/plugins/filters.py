from telethon import events
from rodrigo.__main__ import client
from rodrigo.config import Config
from rodrigo.database import Database

PREFIX = Config.PREFIX

@client.on(events.NewMessage(pattern=rf"\{PREFIX}filter(?: |$)(.*)", outgoing=True))
async def add_filter(event):
    args = event.text.split(None, 2)
    if len(args) < 3:
        return await event.edit("❌ الاستخدام: `.filter كلمة الرد`")
    keyword = args[1].lower()
    response = args[2]
    Database.add_filter(event.chat_id, keyword, response)
    await event.edit(
        f"✅ **تم إضافة الفلتر**\n\n"
        f"🔑 الكلمة: `{keyword}`\n"
        f"💬 الرد: {response[:100]}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}filters$", outgoing=True))
async def list_filters(event):
    filters = Database.get_filters(event.chat_id)
    if not filters:
        return await event.edit("📭 مفيش فلاتر في الشات ده")
    text = "📋 **الفلاتر:**\n\n"
    for kw in filters:
        text += f"• `{kw}`\n"
    text += f"\n🔥 **Rodrigo** | {Config.CHANNEL}"
    await event.edit(text)

@client.on(events.NewMessage(pattern=rf"\{PREFIX}stop(?: |$)(.*)", outgoing=True))
async def del_filter(event):
    keyword = event.pattern_match.group(1).strip().lower()
    if not keyword:
        return await event.edit("❌ الاستخدام: `.stop كلمة`")
    Database.del_filter(event.chat_id, keyword)
    await event.edit(f"🗑️ **تم حذف الفلتر:** `{keyword}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}stopall$", outgoing=True))
async def del_all_filters(event):
    from rodrigo.database import _load, _save
    data = _load()
    data.pop(f"filters_{event.chat_id}", None)
    _save(data)
    await event.edit(f"🗑️ **تم حذف كل الفلاتر**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(incoming=True))
async def check_filters(event):
    if event.out:
        return
    filters = Database.get_filters(event.chat_id)
    if not filters:
        return
    text = (event.text or "").lower()
    for keyword, response in filters.items():
        if keyword in text:
            await event.reply(response)
            break

@client.on(events.NewMessage(pattern=rf"\{PREFIX}blacklist(?: |$)(.*)", outgoing=True))
async def add_blacklist(event):
    word = event.pattern_match.group(1).strip().lower()
    if not word:
        return await event.edit("❌ الاستخدام: `.blacklist كلمة`")
    Database.add_blacklist(event.chat_id, word)
    await event.edit(f"🚫 **تم إضافة للبلاكليست:** `{word}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}unblacklist(?: |$)(.*)", outgoing=True))
async def del_blacklist(event):
    word = event.pattern_match.group(1).strip().lower()
    if not word:
        return await event.edit("❌ الاستخدام: `.unblacklist كلمة`")
    Database.del_blacklist(event.chat_id, word)
    await event.edit(f"✅ **تم الحذف من البلاكليست:** `{word}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}blacklists$", outgoing=True))
async def list_blacklist(event):
    words = Database.get_blacklist(event.chat_id)
    if not words:
        return await event.edit("📭 مفيش بلاكليست")
    text = "🚫 **البلاكليست:**\n\n"
    for w in words:
        text += f"• `{w}`\n"
    text += f"\n🔥 **Rodrigo** | {Config.CHANNEL}"
    await event.edit(text)

@client.on(events.NewMessage(incoming=True))
async def check_blacklist(event):
    if event.out:
        return
    words = Database.get_blacklist(event.chat_id)
    if not words:
        return
    text = (event.text or "").lower()
    for word in words:
        if word in text:
            try:
                await event.delete()
            except:
                pass
            break
