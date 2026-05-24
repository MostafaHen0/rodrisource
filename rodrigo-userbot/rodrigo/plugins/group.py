from telethon import events
from telethon.tl.functions.channels import (
    EditTitleRequest, EditPhotoRequest, EditBannedRequest,
    GetParticipantsRequest
)
from telethon.tl.functions.messages import ExportChatInviteRequest
from telethon.tl.types import ChatBannedRights, ChannelParticipantsSearch
from rodrigo.__main__ import client
from rodrigo.config import Config
from rodrigo.helpers import is_sudo

PREFIX = Config.PREFIX

@client.on(events.NewMessage(pattern=rf"\{PREFIX}settitle(?: |$)(.*)", outgoing=True))
async def set_title(event):
    if not is_sudo(event.sender_id):
        return
    title = event.pattern_match.group(1).strip()
    if not title:
        return await event.edit("❌ الاستخدام: `.settitle الاسم الجديد`")
    try:
        await client(EditTitleRequest(event.chat_id, title))
        await event.edit(f"✅ **تم تغيير اسم الجروب إلى:** {title}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}setdesc(?: |$)(.*)", outgoing=True))
async def set_desc(event):
    if not is_sudo(event.sender_id):
        return
    desc = event.pattern_match.group(1).strip()
    try:
        from telethon.tl.functions.messages import EditChatAboutRequest
        await client(EditChatAboutRequest(event.chat_id, desc))
        await event.edit(f"✅ **تم تغيير وصف الجروب**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}setphoto$", outgoing=True))
async def set_photo(event):
    if not is_sudo(event.sender_id):
        return
    if not event.reply_to_msg_id:
        return await event.edit("❌ رد على صورة")
    msg = await event.get_reply_message()
    if not msg.photo:
        return await event.edit("❌ الرسالة مش صورة")
    try:
        photo = await client.upload_file(await msg.download_media(bytes))
        await client(EditPhotoRequest(event.chat_id, photo))
        await event.edit(f"✅ **تم تغيير صورة الجروب**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}members$", outgoing=True))
async def get_members(event):
    await event.edit("⏳ جاري حساب الأعضاء...")
    count = 0
    bots = 0
    async for user in client.iter_participants(event.chat_id):
        count += 1
        if user.bot:
            bots += 1
    humans = count - bots
    await event.edit(
        f"👥 **أعضاء الجروب**\n\n"
        f"👤 إجمالي: `{count}`\n"
        f"🧑 بشر: `{humans}`\n"
        f"🤖 بوتات: `{bots}`\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}link$", outgoing=True))
async def get_link(event):
    try:
        invite = await client(ExportChatInviteRequest(event.chat_id))
        await event.edit(
            f"🔗 **رابط الدعوة:**\n\n{invite.link}\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}leave$", outgoing=True))
async def leave_chat(event):
    if not is_sudo(event.sender_id):
        return
    await event.edit("👋 مع السلامة!")
    await client.delete_dialog(event.chat_id)

@client.on(events.NewMessage(pattern=rf"\{PREFIX}chats$", outgoing=True))
async def list_chats(event):
    await event.edit("⏳ جاري جلب قائمة الجروبات...")
    chats = []
    async for dialog in client.iter_dialogs():
        if dialog.is_group or dialog.is_channel:
            chats.append(f"• {dialog.title} (`{dialog.id}`)")
        if len(chats) >= 30:
            break
    text = f"💬 **الجروبات والقنوات ({len(chats)}):**\n\n"
    text += "\n".join(chats)
    text += f"\n\n🔥 **Rodrigo** | {Config.CHANNEL}"
    await event.edit(text)

@client.on(events.NewMessage(pattern=rf"\{PREFIX}lock(?: |$)(.*)", outgoing=True))
async def lock_chat(event):
    if not is_sudo(event.sender_id):
        return
    lock_type = event.pattern_match.group(1).strip()
    rights_map = {
        "msg": ChatBannedRights(until_date=None, send_messages=True),
        "media": ChatBannedRights(until_date=None, send_media=True),
        "sticker": ChatBannedRights(until_date=None, send_stickers=True),
        "gif": ChatBannedRights(until_date=None, send_gifs=True),
        "game": ChatBannedRights(until_date=None, send_games=True),
        "inline": ChatBannedRights(until_date=None, send_inline=True),
        "all": ChatBannedRights(
            until_date=None, send_messages=True, send_media=True,
            send_stickers=True, send_gifs=True, send_games=True, send_inline=True
        ),
    }
    if lock_type not in rights_map:
        return await event.edit(
            f"❌ اختار نوع الحظر: `msg`, `media`, `sticker`, `gif`, `game`, `inline`, `all`"
        )
    try:
        from telethon.tl.functions.messages import EditChatDefaultBannedRightsRequest
        await client(EditChatDefaultBannedRightsRequest(event.chat_id, rights_map[lock_type]))
        await event.edit(f"🔒 **تم قفل:** `{lock_type}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}unlock$", outgoing=True))
async def unlock_chat(event):
    if not is_sudo(event.sender_id):
        return
    try:
        from telethon.tl.functions.messages import EditChatDefaultBannedRightsRequest
        await client(EditChatDefaultBannedRightsRequest(
            event.chat_id, ChatBannedRights(until_date=None)
        ))
        await event.edit(f"🔓 **تم فتح الجروب**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}gban(?: |$)(.*)", outgoing=True))
async def global_ban(event):
    if not is_sudo(event.sender_id):
        return
    user_id_str = event.pattern_match.group(1).strip()
    if event.reply_to_msg_id:
        msg = await event.get_reply_message()
        user_id = msg.sender_id
    elif user_id_str:
        user_id = int(user_id_str.split()[0])
    else:
        return await event.edit("❌ حدد يوزر")
    Database_import = __import__('rodrigo.database', fromlist=['Database'])
    Database_import.Database.set_gban(user_id)
    await event.edit(
        f"🌐 **Global Ban**\n\n"
        f"🔨 تم جبان {user_id} من كل الجروبات\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

from rodrigo.database import Database

@client.on(events.NewMessage(pattern=rf"\{PREFIX}ungban(?: |$)(.*)", outgoing=True))
async def global_unban(event):
    if not is_sudo(event.sender_id):
        return
    user_id_str = event.pattern_match.group(1).strip()
    if event.reply_to_msg_id:
        msg = await event.get_reply_message()
        user_id = msg.sender_id
    elif user_id_str:
        user_id = int(user_id_str.split()[0])
    else:
        return await event.edit("❌ حدد يوزر")
    Database.del_gban(user_id)
    await event.edit(f"✅ **تم إلغاء الجبان:** {user_id}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}gbanlist$", outgoing=True))
async def gban_list(event):
    if not is_sudo(event.sender_id):
        return
    gbans = Database.get_all_gbans()
    if not gbans:
        return await event.edit("📭 قائمة الجبان فارغة\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    text = "🌐 **قائمة الجبان:**\n\n"
    for k in list(gbans.keys())[:20]:
        uid = k.replace("gban_", "")
        text += f"• `{uid}`\n"
    text += f"\n🔥 **Rodrigo** | {Config.CHANNEL}"
    await event.edit(text)
