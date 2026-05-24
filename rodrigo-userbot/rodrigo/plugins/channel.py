import asyncio
from telethon import events
from telethon.tl.functions.channels import (
    EditPhotoRequest, EditTitleRequest, EditAdminRequest,
    GetParticipantsRequest, InviteToChannelRequest
)
from telethon.tl.types import (
    ChatAdminRights, ChannelParticipantsSearch,
    InputChatUploadedPhoto
)
from rodrigo.__main__ import client
from rodrigo.config import Config
from rodrigo.helpers import is_sudo

PREFIX = Config.PREFIX

@client.on(events.NewMessage(pattern=rf"\{PREFIX}broadcast(?: |$)(.*)", outgoing=True))
async def broadcast_msg(event):
    if not is_sudo(event.sender_id):
        return
    text = event.pattern_match.group(1).strip()
    if not text and not event.reply_to_msg_id:
        return await event.edit("❌ `.broadcast النص` أو رد على رسالة")
    if event.reply_to_msg_id:
        msg = await event.get_reply_message()
        text = msg.text or ""
    sent = 0
    failed = 0
    await event.edit("📡 جاري الإرسال لكل الشاتات...")
    async for dialog in client.iter_dialogs():
        if dialog.is_group or dialog.is_channel:
            try:
                await client.send_message(dialog.id, text)
                sent += 1
                await asyncio.sleep(1)
            except:
                failed += 1
    await event.edit(
        f"📡 **Broadcast منتهي**\n\n"
        f"✅ أُرسل: {sent}\n"
        f"❌ فشل: {failed}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}chats$", outgoing=True))
async def list_chats(event):
    groups = 0
    channels = 0
    private = 0
    bots = 0
    async for dialog in client.iter_dialogs():
        if dialog.is_group:
            groups += 1
        elif dialog.is_channel:
            channels += 1
        elif dialog.is_user:
            if dialog.entity.bot:
                bots += 1
            else:
                private += 1
    await event.edit(
        f"💬 **قائمة الشاتات**\n\n"
        f"👥 المجموعات: **{groups}**\n"
        f"📢 القنوات: **{channels}**\n"
        f"💬 الخاص: **{private}**\n"
        f"🤖 البوتات: **{bots}**\n"
        f"📊 الإجمالي: **{groups + channels + private + bots}**\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}leaveall$", outgoing=True))
async def leave_all_confirm(event):
    if not is_sudo(event.sender_id):
        return
    await event.edit(
        f"⚠️ **تحذير!**\n\n"
        f"هذا الأمر سيغادر كل المجموعات\n"
        f"للتأكيد: `.leaveall confirm`\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}leaveall confirm$", outgoing=True))
async def leave_all_execute(event):
    if not is_sudo(event.sender_id):
        return
    left = 0
    await event.edit("⏳ جاري المغادرة...")
    async for dialog in client.iter_dialogs():
        if dialog.is_group:
            try:
                await client.delete_dialog(dialog.id)
                left += 1
                await asyncio.sleep(1)
            except:
                pass
    await event.edit(
        f"✅ **غادرت {left} مجموعة**\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}changetitle(?: |$)(.*)", outgoing=True))
async def change_title(event):
    if not is_sudo(event.sender_id):
        return
    title = event.pattern_match.group(1).strip()
    if not title:
        return await event.edit("❌ `.changetitle العنوان الجديد`")
    try:
        await client(EditTitleRequest(channel=event.chat_id, title=title))
        await event.edit(
            f"✅ **تم تغيير العنوان**\n\n"
            f"📛 {title}\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}invitelink$", outgoing=True))
async def get_invite_link(event):
    try:
        chat = await event.get_chat()
        link = await client.export_chat_invite_link(event.chat_id)
        await event.edit(
            f"🔗 **لينك الدعوة**\n\n"
            f"`{link}`\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}revokeinvite$", outgoing=True))
async def revoke_invite(event):
    if not is_sudo(event.sender_id):
        return
    try:
        link = await client.export_chat_invite_link(event.chat_id)
        await event.edit(
            f"🔄 **تم تجديد لينك الدعوة**\n\n"
            f"`{link}`\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}chatpic$", outgoing=True))
async def get_chat_pic(event):
    if not event.reply_to_msg_id:
        return await event.edit("❌ رد على رسالة")
    msg = await event.get_reply_message()
    if not msg.photo:
        return await event.edit("❌ الرسالة مش صورة")
    try:
        await client(EditPhotoRequest(
            channel=event.chat_id,
            photo=await client.upload_file(
                await client.download_media(msg, bytes),
                file_name="chat.jpg"
            )
        ))
        await event.edit(
            f"✅ **تم تغيير صورة الجروب**\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}groupid$", outgoing=True))
async def get_group_id(event):
    chat = await event.get_chat()
    await event.edit(
        f"🆔 **أيدي الجروب**\n\n"
        f"`{event.chat_id}`\n\n"
        f"📛 الاسم: {chat.title if hasattr(chat, 'title') else 'خاص'}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}exportmembers$", outgoing=True))
async def export_members(event):
    if not is_sudo(event.sender_id):
        return
    await event.edit("⏳ جاري تصدير الأعضاء...")
    members = []
    try:
        async for user in client.iter_participants(event.chat_id):
            if not user.deleted:
                username = f"@{user.username}" if user.username else "—"
                members.append(f"{user.id} | {user.first_name} | {username}")
    except Exception as e:
        return await event.edit(f"❌ {e}")
    output = "\n".join(members[:100])
    await event.edit(
        f"📋 **الأعضاء ({len(members)}):**\n\n"
        f"```\n{output[:3000]}\n```\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )
