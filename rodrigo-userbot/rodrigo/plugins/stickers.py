import os
import io
from telethon import events
from rodrigo.__main__ import client
from rodrigo.config import Config

PREFIX = Config.PREFIX

@client.on(events.NewMessage(pattern=rf"\{PREFIX}sticker$", outgoing=True))
async def get_sticker_info(event):
    if not event.reply_to_msg_id:
        return await event.edit("❌ رد على ستيكر")
    msg = await event.get_reply_message()
    if not msg.sticker:
        return await event.edit("❌ الرسالة مش ستيكر")
    sticker = msg.sticker
    attrs = sticker.attributes
    sticker_set = None
    emoji = "🔥"
    for attr in attrs:
        from telethon.tl.types import DocumentAttributeSticker
        if isinstance(attr, DocumentAttributeSticker):
            sticker_set = attr.stickerset
            emoji = attr.alt or "🔥"
    await event.edit(
        f"🎨 **معلومات الستيكر**\n\n"
        f"😊 الإيموجي: {emoji}\n"
        f"📊 الحجم: `{round(sticker.size/1024, 2)} KB`\n"
        f"🆔 الأيدي: `{sticker.id}`\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}getsticker$", outgoing=True))
async def download_sticker(event):
    if not event.reply_to_msg_id:
        return await event.edit("❌ رد على ستيكر")
    msg = await event.get_reply_message()
    if not msg.sticker:
        return await event.edit("❌ الرسالة مش ستيكر")
    await event.edit("⏳ جاري التحميل...")
    try:
        file = await msg.download_media()
        await client.send_file(event.chat_id, file, force_document=True,
                               caption=f"🎨 الستيكر\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
        await event.delete()
        if file and os.path.exists(file):
            os.remove(file)
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}stickerpack$", outgoing=True))
async def get_sticker_pack(event):
    if not event.reply_to_msg_id:
        return await event.edit("❌ رد على ستيكر")
    msg = await event.get_reply_message()
    if not msg.sticker:
        return await event.edit("❌ الرسالة مش ستيكر")
    for attr in msg.sticker.attributes:
        from telethon.tl.types import DocumentAttributeSticker, InputStickerSetID
        if isinstance(attr, DocumentAttributeSticker) and attr.stickerset:
            ss = attr.stickerset
            link = f"https://t.me/addstickers/{ss.short_name if hasattr(ss, 'short_name') else 'Unknown'}"
            await event.edit(
                f"📦 **الباك:**\n\n"
                f"🔗 {link}\n\n"
                f"🔥 **Rodrigo** | {Config.CHANNEL}"
            )
            return
    await event.edit("❌ مش قادر أجيب الباك")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}stealsticker(?: |$)(.*)", outgoing=True))
async def steal_sticker(event):
    if not event.reply_to_msg_id:
        return await event.edit("❌ رد على ستيكر")
    msg = await event.get_reply_message()
    if not (msg.sticker or msg.photo):
        return await event.edit("❌ رد على ستيكر أو صورة")
    emoji = event.pattern_match.group(1).strip() or "🔥"
    await event.edit("⏳ جاري السرقة...")
    try:
        file = await msg.download_media()
        await client.send_file(
            event.chat_id, file,
            force_document=True,
            caption=f"😈 **تم السرقة!** {emoji}\n\n🔥 **Rodrigo** | {Config.CHANNEL}"
        )
        await event.delete()
        if file and os.path.exists(file):
            os.remove(file)
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}togif$", outgoing=True))
async def sticker_to_gif(event):
    if not event.reply_to_msg_id:
        return await event.edit("❌ رد على ستيكر متحرك")
    msg = await event.get_reply_message()
    await event.edit("⏳ جاري التحويل...")
    try:
        file = await msg.download_media()
        if file and file.endswith('.tgs'):
            await event.edit("❌ محتاج ffmpeg لتحويل TGS")
        else:
            await client.send_file(event.chat_id, file)
            await event.delete()
    except Exception as e:
        await event.edit(f"❌ {e}")
