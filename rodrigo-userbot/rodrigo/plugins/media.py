import os
import asyncio
from telethon import events
from telethon.tl.types import DocumentAttributeSticker, DocumentAttributeAnimated
from rodrigo.__main__ import client
from rodrigo.config import Config

PREFIX = Config.PREFIX

@client.on(events.NewMessage(pattern=rf"\{PREFIX}kang(?: |$)(.*)", outgoing=True))
async def kang_sticker(event):
    if not event.reply_to_msg_id:
        return await event.edit("❌ رد على ستيكر أو صورة")
    await event.edit("⏳ جاري الكنج...")
    msg = await event.get_reply_message()
    emoji = event.pattern_match.group(1).strip() or "🔥"
    try:
        file = await msg.download_media(bytes)
        if not file:
            return await event.edit("❌ مش قادر أحمل الملف")
        me = await client.get_me()
        pack_name = f"rodrigo_{me.id}_pack"
        pack_title = "Rodrigo Pack 🔥"
        botuser = "@Stickers"
        await client.send_message(botuser, "/addsticker")
        await asyncio.sleep(1)
        await client.send_message(botuser, pack_name)
        await asyncio.sleep(1)
        import io
        await client.send_file(botuser, io.BytesIO(file), force_document=True)
        await asyncio.sleep(1)
        await client.send_message(botuser, emoji)
        await asyncio.sleep(1)
        await client.send_message(botuser, "/done")
        await event.edit(
            f"✅ **تم الكنج!**\n\n"
            f"📦 الباك: `{pack_name}`\n"
            f"😊 الإيموجي: {emoji}\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ خطأ: {e}\n\n💡 تأكد إن الباك موجود في @Stickers")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}tofile$", outgoing=True))
async def sticker_to_file(event):
    if not event.reply_to_msg_id:
        return await event.edit("❌ رد على ستيكر")
    msg = await event.get_reply_message()
    await event.edit("⏳ جاري التحويل...")
    try:
        file = await msg.download_media()
        await client.send_file(event.chat_id, file, force_document=True)
        await event.delete()
        if file and os.path.exists(file):
            os.remove(file)
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}togif$", outgoing=True))
async def to_gif(event):
    if not event.reply_to_msg_id:
        return await event.edit("❌ رد على ملف")
    msg = await event.get_reply_message()
    await event.edit("⏳ جاري التحويل لـ GIF...")
    try:
        file = await msg.download_media()
        await client.send_file(
            event.chat_id, file,
            attributes=[DocumentAttributeAnimated()]
        )
        await event.delete()
        if file and os.path.exists(file):
            os.remove(file)
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}dl(?: |$)(.*)", outgoing=True))
async def download_media(event):
    if not event.reply_to_msg_id:
        return await event.edit("❌ رد على رسالة فيها ميديا")
    await event.edit("⏳ جاري التحميل...")
    msg = await event.get_reply_message()
    try:
        path = await msg.download_media()
        size = os.path.getsize(path) if path else 0
        await event.edit(
            f"✅ **تم التحميل**\n\n"
            f"📁 الملف: `{path}`\n"
            f"📊 الحجم: `{round(size/1024/1024, 2)} MB`\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}forward$", outgoing=True))
async def forward_msg(event):
    if not event.reply_to_msg_id:
        return await event.edit("❌ رد على الرسالة اللي عايز تعيدها")
    args = event.text.split()
    if len(args) < 2:
        return await event.edit("❌ الاستخدام: `.forward @username أو chat_id`")
    try:
        target = await client.get_entity(args[1])
        msg = await event.get_reply_message()
        await client.forward_messages(target, msg)
        await event.edit(f"✅ **تم الإعادة**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}caption(?: |$)(.*)", outgoing=True))
async def set_caption(event):
    if not event.reply_to_msg_id:
        return await event.edit("❌ رد على رسالة ميديا")
    caption = event.pattern_match.group(1).strip()
    msg = await event.get_reply_message()
    try:
        await msg.edit(caption)
        await event.delete()
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}save$", outgoing=True))
async def save_media(event):
    if not event.reply_to_msg_id:
        return await event.edit("❌ رد على رسالة")
    msg = await event.get_reply_message()
    try:
        await client.forward_messages("me", msg)
        await event.edit(f"☁️ **تم الحفظ في المحفوظات**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}info$", outgoing=True))
async def media_info(event):
    if not event.reply_to_msg_id:
        return await event.edit("❌ رد على رسالة ميديا")
    msg = await event.get_reply_message()
    if not msg.media:
        return await event.edit("❌ الرسالة مش فيها ميديا")
    media = msg.media
    info = f"🎞️ **معلومات الميديا**\n\n"
    info += f"📁 النوع: `{type(media).__name__}`\n"
    if hasattr(media, 'document') and media.document:
        doc = media.document
        info += f"📊 الحجم: `{round(doc.size/1024/1024, 2)} MB`\n"
        info += f"🆔 الأيدي: `{doc.id}`\n"
        info += f"📅 التاريخ: `{doc.date}`\n"
    info += f"\n🔥 **Rodrigo** | {Config.CHANNEL}"
    await event.edit(info)

@client.on(events.NewMessage(pattern=rf"\{PREFIX}upload(?: |$)(.*)", outgoing=True))
async def upload_file(event):
    path = event.pattern_match.group(1).strip()
    if not path:
        return await event.edit("❌ الاستخدام: `.upload مسار/الملف`")
    if not os.path.exists(path):
        return await event.edit(f"❌ الملف مش موجود: `{path}`")
    await event.edit("⏳ جاري الرفع...")
    try:
        size = os.path.getsize(path)
        await client.send_file(
            event.chat_id, path,
            caption=f"📤 **تم الرفع**\n📁 `{path}`\n📊 {round(size/1024/1024,2)} MB\n\n🔥 **Rodrigo** | {Config.CHANNEL}",
            force_document=True
        )
        await event.delete()
    except Exception as e:
        await event.edit(f"❌ {e}")
