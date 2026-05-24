from telethon import events
from telethon.tl.functions.channels import (
    EditBannedRequest, EditAdminRequest, GetParticipantRequest
)
from telethon.tl.functions.messages import DeleteChatUserRequest
from telethon.tl.types import (
    ChatBannedRights, ChatAdminRights, ChannelParticipantsAdmins
)
from telethon.errors import UserAdminInvalidError, ChatAdminRequiredError
from rodrigo.__main__ import client
from rodrigo.config import Config
from rodrigo.helpers import get_target_user, is_sudo, extract_user_and_reason
from rodrigo.database import Database

PREFIX = Config.PREFIX

BANNED_RIGHTS = ChatBannedRights(
    until_date=None,
    view_messages=True,
    send_messages=True,
    send_media=True,
    send_stickers=True,
    send_gifs=True,
    send_games=True,
    send_inline=True,
    embed_links=True,
)
UNMUTE_RIGHTS = ChatBannedRights(until_date=None)
MUTE_RIGHTS = ChatBannedRights(
    until_date=None,
    send_messages=True,
)

@client.on(events.NewMessage(pattern=rf"\{PREFIX}ban(?: |$)(.*)", outgoing=True))
async def ban_user(event):
    if not is_sudo(event.sender_id):
        return
    user_id, user = await get_target_user(event)
    if not user_id:
        return await event.edit("❌ حدد يوزر أو رد على رسالته")
    args = event.text.split(None, 2)
    reason = args[2] if len(args) > 2 else "بدون سبب"
    try:
        await client(EditBannedRequest(event.chat_id, user_id, BANNED_RIGHTS))
        await event.edit(f"🔨 **تم البان**\n👤 المستخدم: {user_id}\n📝 السبب: {reason}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ خطأ: {str(e)}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}unban(?: |$)(.*)", outgoing=True))
async def unban_user(event):
    if not is_sudo(event.sender_id):
        return
    user_id, user = await get_target_user(event)
    if not user_id:
        return await event.edit("❌ حدد يوزر أو رد على رسالته")
    try:
        await client(EditBannedRequest(event.chat_id, user_id, UNMUTE_RIGHTS))
        await event.edit(f"✅ **تم الأنبان**\n👤 المستخدم: {user_id}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ خطأ: {str(e)}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}kick(?: |$)(.*)", outgoing=True))
async def kick_user(event):
    if not is_sudo(event.sender_id):
        return
    user_id, user = await get_target_user(event)
    if not user_id:
        return await event.edit("❌ حدد يوزر أو رد على رسالته")
    try:
        await client.kick_participant(event.chat_id, user_id)
        await event.edit(f"👢 **تم الكيك**\n👤 المستخدم: {user_id}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ خطأ: {str(e)}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}mute(?: |$)(.*)", outgoing=True))
async def mute_user(event):
    if not is_sudo(event.sender_id):
        return
    user_id, user = await get_target_user(event)
    if not user_id:
        return await event.edit("❌ حدد يوزر أو رد على رسالته")
    try:
        await client(EditBannedRequest(event.chat_id, user_id, MUTE_RIGHTS))
        await event.edit(f"🔇 **تم الميوت**\n👤 المستخدم: {user_id}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ خطأ: {str(e)}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}unmute(?: |$)(.*)", outgoing=True))
async def unmute_user(event):
    if not is_sudo(event.sender_id):
        return
    user_id, user = await get_target_user(event)
    if not user_id:
        return await event.edit("❌ حدد يوزر أو رد على رسالته")
    try:
        await client(EditBannedRequest(event.chat_id, user_id, UNMUTE_RIGHTS))
        await event.edit(f"🔊 **تم الأنميوت**\n👤 المستخدم: {user_id}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ خطأ: {str(e)}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}promote(?: |$)(.*)", outgoing=True))
async def promote_user(event):
    if not is_sudo(event.sender_id):
        return
    user_id, user = await get_target_user(event)
    if not user_id:
        return await event.edit("❌ حدد يوزر أو رد على رسالته")
    try:
        await client(EditAdminRequest(
            event.chat_id, user_id,
            ChatAdminRights(
                change_info=True, delete_messages=True, ban_users=True,
                invite_users=True, pin_messages=True, add_admins=False
            ),
            rank="Admin"
        ))
        await event.edit(f"⭐ **تم الترقية**\n👤 المستخدم: {user_id}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ خطأ: {str(e)}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}demote(?: |$)(.*)", outgoing=True))
async def demote_user(event):
    if not is_sudo(event.sender_id):
        return
    user_id, user = await get_target_user(event)
    if not user_id:
        return await event.edit("❌ حدد يوزر أو رد على رسالته")
    try:
        await client(EditAdminRequest(
            event.chat_id, user_id,
            ChatAdminRights(), rank=""
        ))
        await event.edit(f"⬇️ **تم التنزيل**\n👤 المستخدم: {user_id}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ خطأ: {str(e)}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}pin$", outgoing=True))
async def pin_message(event):
    if not is_sudo(event.sender_id):
        return
    if not event.reply_to_msg_id:
        return await event.edit("❌ رد على الرسالة اللي عايز تبنها")
    await client.pin_message(event.chat_id, event.reply_to_msg_id, notify=False)
    await event.edit(f"📌 **تم التثبيت**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}unpin$", outgoing=True))
async def unpin_message(event):
    if not is_sudo(event.sender_id):
        return
    await client.unpin_message(event.chat_id)
    await event.edit(f"📌 **تم الإلغاء**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}unpinall$", outgoing=True))
async def unpin_all(event):
    if not is_sudo(event.sender_id):
        return
    await client.unpin_message(event.chat_id, message=None)
    await event.edit(f"📌 **تم إلغاء تثبيت كل الرسائل**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}del$", outgoing=True))
async def delete_message(event):
    if event.reply_to_msg_id:
        msg = await event.get_reply_message()
        await msg.delete()
    await event.delete()

@client.on(events.NewMessage(pattern=rf"\{PREFIX}purge$", outgoing=True))
async def purge_messages(event):
    if not is_sudo(event.sender_id):
        return
    if not event.reply_to_msg_id:
        return await event.edit("❌ رد على الرسالة اللي عايز تبدأ منها")
    await event.edit("🗑️ جاري الحذف...")
    msgs = []
    async for msg in client.iter_messages(
        event.chat_id,
        min_id=event.reply_to_msg_id - 1,
        max_id=event.id
    ):
        msgs.append(msg.id)
    await client.delete_messages(event.chat_id, msgs)

@client.on(events.NewMessage(pattern=rf"\{PREFIX}purgeme(?: |$)(\d*)", outgoing=True))
async def purge_me(event):
    count = int(event.pattern_match.group(1) or 10)
    msgs = []
    async for msg in client.iter_messages(
        event.chat_id, limit=count, from_user="me"
    ):
        msgs.append(msg.id)
    await client.delete_messages(event.chat_id, msgs)

@client.on(events.NewMessage(pattern=rf"\{PREFIX}warn(?: |$)(.*)", outgoing=True))
async def warn_user(event):
    if not is_sudo(event.sender_id):
        return
    user_id, user = await get_target_user(event)
    if not user_id:
        return await event.edit("❌ حدد يوزر أو رد على رسالته")
    args = event.text.split(None, 2)
    reason = args[2] if len(args) > 2 else "بدون سبب"
    warns = Database.add_warn(event.chat_id, user_id)
    limit = Database.get(f"warnlimit_{event.chat_id}") or 3
    await event.edit(
        f"⚠️ **تحذير**\n"
        f"👤 المستخدم: {user_id}\n"
        f"📝 السبب: {reason}\n"
        f"🔢 عدد التحذيرات: {warns}/{limit}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )
    if warns >= limit:
        try:
            await client(EditBannedRequest(event.chat_id, user_id, BANNED_RIGHTS))
            await event.reply(f"🔨 تم بان {user_id} بسبب تجاوز الحد الأقصى من التحذيرات!")
        except:
            pass

@client.on(events.NewMessage(pattern=rf"\{PREFIX}unwarn(?: |$)(.*)", outgoing=True))
async def unwarn_user(event):
    if not is_sudo(event.sender_id):
        return
    user_id, user = await get_target_user(event)
    if not user_id:
        return await event.edit("❌ حدد يوزر أو رد على رسالته")
    Database.reset_warns(event.chat_id, user_id)
    await event.edit(f"✅ **تم إلغاء التحذيرات**\n👤 {user_id}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}warns(?: |$)(.*)", outgoing=True))
async def check_warns(event):
    user_id, user = await get_target_user(event)
    if not user_id:
        user_id = event.sender_id
    warns = Database.get_warns(event.chat_id, user_id)
    limit = Database.get(f"warnlimit_{event.chat_id}") or 3
    await event.edit(f"📊 **التحذيرات**\n👤 {user_id}\n🔢 {warns}/{limit}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}setwarnlimit(?: |$)(\d+)", outgoing=True))
async def set_warn_limit(event):
    if not is_sudo(event.sender_id):
        return
    limit = int(event.pattern_match.group(1))
    Database.set(f"warnlimit_{event.chat_id}", limit)
    await event.edit(f"✅ **تم تعيين حد التحذيرات:** {limit}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}adminlist$", outgoing=True))
async def admin_list(event):
    await event.edit("⏳ جاري جلب الأدمنز...")
    admins = []
    async for admin in client.iter_participants(event.chat_id, filter=ChannelParticipantsAdmins):
        name = admin.first_name or "Unknown"
        admins.append(f"• [{name}](tg://user?id={admin.id})")
    text = f"👑 **قائمة الأدمنز:**\n\n" + "\n".join(admins) + f"\n\n🔥 **Rodrigo** | {Config.CHANNEL}"
    await event.edit(text, parse_mode="md")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}kickme$", outgoing=True))
async def kickme(event):
    await client.kick_participant(event.chat_id, "me")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}banall$", outgoing=True))
async def ban_all(event):
    if not is_sudo(event.sender_id):
        return
    await event.edit("⚠️ جاري بان الكل... (سيستغرق وقتاً)")
    count = 0
    async for user in client.iter_participants(event.chat_id):
        if not user.bot and user.id != event.sender_id:
            try:
                await client(EditBannedRequest(event.chat_id, user.id, BANNED_RIGHTS))
                count += 1
            except:
                pass
    await event.edit(f"🔨 **تم بان {count} مستخدم**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}muteall$", outgoing=True))
async def mute_all(event):
    if not is_sudo(event.sender_id):
        return
    await event.edit("⚠️ جاري ميوت الكل...")
    count = 0
    async for user in client.iter_participants(event.chat_id):
        if not user.bot and user.id != event.sender_id:
            try:
                await client(EditBannedRequest(event.chat_id, user.id, MUTE_RIGHTS))
                count += 1
            except:
                pass
    await event.edit(f"🔇 **تم ميوت {count} مستخدم**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}unmuteall$", outgoing=True))
async def unmute_all(event):
    if not is_sudo(event.sender_id):
        return
    await event.edit("⚠️ جاري فك الميوت عن الكل...")
    count = 0
    async for user in client.iter_participants(event.chat_id):
        if not user.bot and user.id != event.sender_id:
            try:
                await client(EditBannedRequest(event.chat_id, user.id, UNMUTE_RIGHTS))
                count += 1
            except:
                pass
    await event.edit(f"🔊 **تم فك الميوت عن {count} مستخدم**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}setrank(?: |$)(.*)", outgoing=True))
async def set_rank(event):
    if not is_sudo(event.sender_id):
        return
    user_id, user = await get_target_user(event)
    if not user_id:
        return await event.edit("❌ حدد يوزر")
    args = event.text.split(None, 3)
    rank = args[3] if len(args) > 3 else "Admin"
    try:
        await client(EditAdminRequest(
            event.chat_id, user_id,
            ChatAdminRights(
                change_info=True, delete_messages=True, ban_users=True,
                invite_users=True, pin_messages=True, add_admins=False
            ),
            rank=rank
        ))
        await event.edit(f"✅ **تم تعيين الرتبة:** {rank}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}report$", outgoing=True))
async def report_user(event):
    if not event.reply_to_msg_id:
        return await event.edit("❌ رد على رسالة عشان تبلغ")
    msg = await event.get_reply_message()
    admins = []
    async for admin in client.iter_participants(event.chat_id, filter=ChannelParticipantsAdmins):
        if not admin.bot:
            admins.append(f"[{admin.first_name}](tg://user?id={admin.id})")
    await event.edit(
        f"🚨 **بلاغ** | {' '.join(admins[:5])}\n\n"
        f"تم الإبلاغ عن رسالة من المستخدم {msg.sender_id}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}",
        parse_mode="md"
    )
