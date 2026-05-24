import asyncio
from telethon import events
from telethon.tl.types import ChannelParticipantsSearch
from telethon.errors import FloodWaitError
from rodrigo.__main__ import client
from rodrigo.config import Config
from rodrigo.helpers import is_sudo

PREFIX = Config.PREFIX

@client.on(events.NewMessage(pattern=rf"\{PREFIX}tagall(?: |$)(.*)", outgoing=True))
async def tag_all(event):
    if not is_sudo(event.sender_id):
        return
    msg_text = event.pattern_match.group(1).strip() or "📢 تاق للجميع"
    await event.delete()
    members = []
    try:
        async for user in client.iter_participants(event.chat_id):
            if not user.bot and not user.deleted:
                members.append(user)
    except:
        return await client.send_message(event.chat_id, "❌ ما قدرت أجيب الأعضاء")
    chunk_size = 5
    for i in range(0, len(members), chunk_size):
        chunk = members[i:i+chunk_size]
        mentions = " ".join(f"[‌](tg://user?id={u.id})" for u in chunk)
        text = f"{msg_text}\n{mentions}" if i == 0 else mentions
        await client.send_message(event.chat_id, text)
        await asyncio.sleep(1)

@client.on(events.NewMessage(pattern=rf"\{PREFIX}tagadmins$", outgoing=True))
async def tag_admins(event):
    if not is_sudo(event.sender_id):
        return
    await event.delete()
    admins = []
    try:
        async for admin in client.iter_participants(event.chat_id, filter=ChannelParticipantsSearch("")):
            part = await client.get_permissions(event.chat_id, admin)
            if part and part.is_admin:
                admins.append(admin)
    except:
        pass
    if not admins:
        return await client.send_message(event.chat_id, "❌ مفيش أدمنز")
    mentions = " ".join(f"[‌](tg://user?id={a.id})" for a in admins)
    await client.send_message(
        event.chat_id,
        f"👑 **تاق الأدمنز:**\n{mentions}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}tagbots$", outgoing=True))
async def tag_bots(event):
    if not is_sudo(event.sender_id):
        return
    bots = []
    try:
        async for user in client.iter_participants(event.chat_id):
            if user.bot:
                bots.append(user)
    except:
        pass
    if not bots:
        return await event.edit("❌ مفيش بوتات في الجروب")
    mentions = "\n".join(f"• @{b.username or b.id}" for b in bots)
    await event.edit(
        f"🤖 **البوتات في الجروب ({len(bots)}):**\n\n{mentions}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}mentionme$", outgoing=True))
async def mention_me(event):
    me = await client.get_me()
    name = me.first_name
    await event.edit(f"[{name}](tg://user?id={me.id})")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}mention(?: |$)(.*)", outgoing=True))
async def mention_user(event):
    args = event.pattern_match.group(1).strip().split(None, 1)
    if not event.reply_to_msg_id and not args:
        return await event.edit("❌ رد على شخص أو اكتب `.mention @username`")
    if event.reply_to_msg_id:
        msg = await event.get_reply_message()
        user = msg.sender
        name = user.first_name if user else "المستخدم"
        uid = user.id if user else 0
    else:
        try:
            username = args[0].replace("@", "")
            user = await client.get_entity(username)
            name = user.first_name
            uid = user.id
        except:
            return await event.edit("❌ مش لاقي اليوزر")
    display = args[1] if len(args) > 1 else name
    await event.edit(f"[{display}](tg://user?id={uid})")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}members$", outgoing=True))
async def get_members_count(event):
    try:
        chat = await event.get_chat()
        count = 0
        online = 0
        bots = 0
        async for user in client.iter_participants(event.chat_id):
            count += 1
            if user.bot:
                bots += 1
            elif hasattr(user.status, 'was_online'):
                pass
        await event.edit(
            f"👥 **أعضاء الجروب**\n\n"
            f"📊 الإجمالي: **{count}**\n"
            f"🤖 البوتات: **{bots}**\n"
            f"👤 البشر: **{count - bots}**\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}inactive(?: |$)(\d*)", outgoing=True))
async def find_inactive(event):
    if not is_sudo(event.sender_id):
        return
    days = int(event.pattern_match.group(1) or 30)
    await event.edit(f"🔍 البحث عن غير النشطين ({days} يوم)...")
    import time
    inactive = []
    try:
        async for user in client.iter_participants(event.chat_id):
            if user.bot or user.deleted:
                continue
            if hasattr(user.status, 'was_online'):
                last_seen = user.status.was_online
                if (time.time() - last_seen.timestamp()) > days * 86400:
                    inactive.append(user)
    except Exception as e:
        return await event.edit(f"❌ {e}")
    await event.edit(
        f"💤 **غير النشطين ({days}+ يوم):**\n\n"
        f"👤 العدد: **{len(inactive)}**\n\n"
        f"للكيك: `.kickinactive`\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}poll(?: |$)(.*)", outgoing=True))
async def create_poll(event):
    args = event.pattern_match.group(1).strip().split("\n")
    if len(args) < 3:
        return await event.edit(
            "❌ الاستخدام:\n"
            "`.poll السؤال\n"
            "الخيار 1\n"
            "الخيار 2\n"
            "الخيار 3`"
        )
    question = args[0]
    options = args[1:]
    if len(options) > 10:
        options = options[:10]
    from telethon.tl.functions.messages import SendPollRequest
    from telethon.tl.types import InputPollAnswer, Poll
    poll = Poll(
        id=random.randint(1, 999999),
        question=question,
        answers=[
            InputPollAnswer(text=opt, option=str(i).encode())
            for i, opt in enumerate(options)
        ]
    )
    try:
        await client(SendPollRequest(
            peer=event.chat_id,
            poll=poll,
            reply_to_msg_id=event.reply_to_msg_id
        ))
        await event.delete()
    except Exception as e:
        await event.edit(
            f"📊 **استفتاء: {question}**\n\n"
            + "\n".join(f"{i+1}. {opt}" for i, opt in enumerate(options))
            + f"\n\n🔥 **Rodrigo** | {Config.CHANNEL}"
        )

import random
