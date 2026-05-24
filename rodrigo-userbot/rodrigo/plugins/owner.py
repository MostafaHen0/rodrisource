import asyncio
from telethon import events
from rodrigo.__main__ import client
from rodrigo.config import Config
from rodrigo.helpers import is_owner, is_sudo
from rodrigo.database import Database

PREFIX = Config.PREFIX

@client.on(events.NewMessage(pattern=rf"\{PREFIX}broadcast(?: |$)(.*)", outgoing=True))
async def broadcast(event):
    if not is_owner(event.sender_id):
        return
    text = event.pattern_match.group(1).strip()
    if event.reply_to_msg_id and not text:
        msg = await event.get_reply_message()
        text = msg.text
    if not text:
        return await event.edit("❌ الاستخدام: `.broadcast الرسالة`")
    await event.edit("📢 جاري الإرسال...")
    count = 0
    failed = 0
    async for dialog in client.iter_dialogs():
        if dialog.is_group or dialog.is_channel:
            try:
                await client.send_message(dialog.id, text)
                count += 1
                await asyncio.sleep(1)
            except:
                failed += 1
    await event.edit(
        f"📢 **تم البرودكاست**\n\n"
        f"✅ نجح: `{count}`\n"
        f"❌ فشل: `{failed}`\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}addsudo(?: |$)(.*)", outgoing=True))
async def add_sudo(event):
    if not is_owner(event.sender_id):
        return
    if event.reply_to_msg_id:
        msg = await event.get_reply_message()
        user_id = msg.sender_id
    else:
        try:
            user_id = int(event.pattern_match.group(1).strip())
        except:
            return await event.edit("❌ حدد أيدي المستخدم")
    Database.add_sudo(user_id)
    await event.edit(f"✅ **تم إضافة {user_id} كـ Sudo**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}delsudo(?: |$)(.*)", outgoing=True))
async def del_sudo(event):
    if not is_owner(event.sender_id):
        return
    if event.reply_to_msg_id:
        msg = await event.get_reply_message()
        user_id = msg.sender_id
    else:
        try:
            user_id = int(event.pattern_match.group(1).strip())
        except:
            return await event.edit("❌ حدد أيدي المستخدم")
    Database.del_sudo(user_id)
    await event.edit(f"✅ **تم حذف {user_id} من Sudo**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}sudos$", outgoing=True))
async def list_sudos(event):
    if not is_owner(event.sender_id):
        return
    sudos = Database.get_sudo_users()
    if not sudos:
        return await event.edit(f"📭 مفيش Sudo users\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    text = "👑 **Sudo Users:**\n\n"
    for uid in sudos:
        text += f"• `{uid}`\n"
    text += f"\n🔥 **Rodrigo** | {Config.CHANNEL}"
    await event.edit(text)

@client.on(events.NewMessage(pattern=rf"\{PREFIX}block(?: |$)(.*)", outgoing=True))
async def block_user(event):
    if not is_owner(event.sender_id):
        return
    if event.reply_to_msg_id:
        msg = await event.get_reply_message()
        user_id = msg.sender_id
    else:
        try:
            user_id = await client.get_entity(event.pattern_match.group(1).strip())
            user_id = user_id.id
        except:
            return await event.edit("❌ حدد يوزر")
    from telethon.tl.functions.contacts import BlockRequest
    await client(BlockRequest(user_id))
    await event.edit(f"🚫 **تم البلوك:** `{user_id}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}unblock(?: |$)(.*)", outgoing=True))
async def unblock_user(event):
    if not is_owner(event.sender_id):
        return
    if event.reply_to_msg_id:
        msg = await event.get_reply_message()
        user_id = msg.sender_id
    else:
        try:
            user_id = await client.get_entity(event.pattern_match.group(1).strip())
            user_id = user_id.id
        except:
            return await event.edit("❌ حدد يوزر")
    from telethon.tl.functions.contacts import UnblockRequest
    await client(UnblockRequest(user_id))
    await event.edit(f"✅ **تم فك البلوك:** `{user_id}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}stats$", outgoing=True))
async def stats(event):
    if not is_sudo(event.sender_id):
        return
    dialogs = 0
    groups = 0
    channels = 0
    privates = 0
    async for d in client.iter_dialogs():
        dialogs += 1
        if d.is_group:
            groups += 1
        elif d.is_channel:
            channels += 1
        else:
            privates += 1
    await event.edit(
        f"📊 **الإحصائيات**\n\n"
        f"💬 الكل: `{dialogs}`\n"
        f"👥 جروبات: `{groups}`\n"
        f"📢 قنوات: `{channels}`\n"
        f"👤 محادثات: `{privates}`\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}leaveall$", outgoing=True))
async def leave_all(event):
    if not is_owner(event.sender_id):
        return
    await event.edit("⚠️ جاري المغادرة من كل الجروبات...")
    count = 0
    async for dialog in client.iter_dialogs():
        if dialog.is_group:
            try:
                await client.delete_dialog(dialog.id)
                count += 1
                await asyncio.sleep(0.5)
            except:
                pass
    await client.send_message("me", f"✅ غادرت {count} جروب\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}users$", outgoing=True))
async def get_all_users(event):
    if not is_sudo(event.sender_id):
        return
    await event.edit("⏳ جاري حساب جهات الاتصال...")
    from telethon.tl.functions.contacts import GetContactsRequest
    contacts = await client(GetContactsRequest(hash=0))
    await event.edit(
        f"👤 **جهات الاتصال:** `{len(contacts.users)}`\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )
