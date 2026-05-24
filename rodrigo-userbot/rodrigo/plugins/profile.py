import asyncio
from telethon import events
from telethon.tl.functions.account import UpdateProfileRequest, UpdateUsernameRequest
from telethon.tl.functions.photos import UploadProfilePhotoRequest, DeletePhotosRequest
from telethon.tl.types import InputPhoto
from rodrigo.__main__ import client
from rodrigo.config import Config
from rodrigo.helpers import is_owner

PREFIX = Config.PREFIX

@client.on(events.NewMessage(pattern=rf"\{PREFIX}setbio(?: |$)(.*)", outgoing=True))
async def set_bio(event):
    if not is_owner(event.sender_id):
        return
    bio = event.pattern_match.group(1).strip()
    if not bio:
        return await event.edit("❌ `.setbio النص`")
    try:
        await client(UpdateProfileRequest(about=bio))
        await event.edit(
            f"✅ **تم تحديث البايو**\n\n"
            f"💬 {bio}\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}setname(?: |$)(.*)", outgoing=True))
async def set_name(event):
    if not is_owner(event.sender_id):
        return
    args = event.pattern_match.group(1).strip().split(None, 1)
    if not args:
        return await event.edit("❌ `.setname الاسم الأول [الأخير]`")
    first = args[0]
    last = args[1] if len(args) > 1 else ""
    try:
        await client(UpdateProfileRequest(first_name=first, last_name=last))
        await event.edit(
            f"✅ **تم تغيير الاسم**\n\n"
            f"👤 {first} {last}\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}setusername(?: |$)(.*)", outgoing=True))
async def set_username(event):
    if not is_owner(event.sender_id):
        return
    username = event.pattern_match.group(1).strip().replace("@", "")
    if not username:
        return await event.edit("❌ `.setusername اسم_المستخدم`")
    try:
        await client(UpdateUsernameRequest(username))
        await event.edit(
            f"✅ **تم تغيير الاسم**\n\n"
            f"👤 @{username}\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}setpic$", outgoing=True))
async def set_profile_pic(event):
    if not is_owner(event.sender_id):
        return
    if not event.reply_to_msg_id:
        return await event.edit("❌ رد على صورة")
    msg = await event.get_reply_message()
    if not msg.photo:
        return await event.edit("❌ الرسالة مش صورة")
    try:
        photo = await client.download_media(msg, bytes)
        await client(UploadProfilePhotoRequest(
            file=await client.upload_file(photo, file_name="photo.jpg")
        ))
        await event.edit(
            f"✅ **تم تغيير صورة البروفايل**\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}delpic$", outgoing=True))
async def del_profile_pic(event):
    if not is_owner(event.sender_id):
        return
    try:
        photos = await client.get_profile_photos("me")
        if not photos:
            return await event.edit("❌ مفيش صور بروفايل")
        await client(DeletePhotosRequest(photos[:1]))
        await event.edit(
            f"✅ **تم حذف صورة البروفايل**\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}myphotos$", outgoing=True))
async def my_photos(event):
    if not is_owner(event.sender_id):
        return
    try:
        photos = await client.get_profile_photos("me")
        await event.edit(
            f"📸 **صور بروفايلك**\n\n"
            f"📷 العدد: **{len(photos)}**\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}autoname$", outgoing=True))
async def auto_name_info(event):
    if not is_owner(event.sender_id):
        return
    me = await client.get_me()
    await event.edit(
        f"👤 **معلومات حسابك**\n\n"
        f"📛 الاسم: **{me.first_name} {me.last_name or ''}**\n"
        f"🔗 اليوزرنيم: @{me.username or 'غير محدد'}\n"
        f"🆔 الأيدي: `{me.id}`\n"
        f"📱 الهاتف: `{me.phone or 'مخفي'}`\n"
        f"🤖 بوت: {'نعم' if me.bot else 'لا'}\n"
        f"⭐ بريميوم: {'نعم' if me.premium else 'لا'}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}appear(?: |$)(.*)", outgoing=True))
async def set_appearance(event):
    if not is_owner(event.sender_id):
        return
    mode = event.pattern_match.group(1).strip().lower()
    await event.edit(
        f"👁️ **وضع الظهور**\n\n"
        f"💡 هذه الميزة تتطلب Telegram Premium\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}colorname(?: |$)(.*)", outgoing=True))
async def color_name(event):
    if not is_owner(event.sender_id):
        return
    name = event.pattern_match.group(1).strip() or "Rodrigo"
    colors = ["🔴", "🟠", "🟡", "🟢", "🔵", "🟣"]
    colored = "".join(colors[i % len(colors)] + c for i, c in enumerate(name))
    try:
        await client(UpdateProfileRequest(first_name=name))
        await event.edit(
            f"✅ **تم تحديث الاسم**\n\n"
            f"{colored}\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")
