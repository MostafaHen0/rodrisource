from telethon import events
from rodrigo.__main__ import client
from rodrigo.config import Config
from rodrigo.database import Database

PREFIX = Config.PREFIX

@client.on(events.NewMessage(pattern=rf"\{PREFIX}afk(?: |$)(.*)", outgoing=True))
async def set_afk(event):
    reason = event.pattern_match.group(1).strip() or "غايب"
    me = await client.get_me()
    Database.set_afk(me.id, reason)
    await event.edit(
        f"😴 **AFK** - غايب\n\n"
        f"📝 السبب: {reason}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}afkoff$", outgoing=True))
async def cancel_afk(event):
    me = await client.get_me()
    Database.del_afk(me.id)
    await event.edit(
        f"✅ **تم إلغاء AFK** - أنا هنا!\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(incoming=True))
async def check_afk(event):
    me = await client.get_me()
    afk_reason = Database.get_afk(me.id)
    if afk_reason and event.is_private:
        sender = await event.get_sender()
        if sender and sender.id != me.id:
            await event.reply(
                f"😴 **أنا حالياً غايب**\n\n"
                f"📝 السبب: {afk_reason}\n"
                f"💬 هرد عليك بدري إن شاء الله\n\n"
                f"🔥 **Rodrigo** | {Config.CHANNEL}"
            )

@client.on(events.NewMessage(outgoing=True))
async def auto_cancel_afk(event):
    if event.text and not event.text.startswith(f"{Config.PREFIX}afk"):
        me = await client.get_me()
        afk_reason = Database.get_afk(me.id)
        if afk_reason:
            Database.del_afk(me.id)
