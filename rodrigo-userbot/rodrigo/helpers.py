import asyncio
import time
import re
from telethon import events
from telethon.tl.types import (
    User, Chat, Channel, MessageMediaPhoto,
    MessageMediaDocument, DocumentAttributeAnimated,
    DocumentAttributeVideo, DocumentAttributeAudio,
    DocumentAttributeSticker
)
from .config import Config
from .database import Database

START_TIME = time.time()

def get_uptime():
    secs = int(time.time() - START_TIME)
    mins, secs = divmod(secs, 60)
    hrs, mins = divmod(mins, 60)
    days, hrs = divmod(hrs, 24)
    return f"{days}d {hrs}h {mins}m {secs}s"

def is_owner(user_id):
    return user_id == Config.OWNER_ID

def is_sudo(user_id):
    return user_id == Config.OWNER_ID or user_id in Config.SUDO_USERS or user_id in Database.get_sudo_users()

async def get_target_user(event):
    if event.reply_to_msg_id:
        msg = await event.get_reply_message()
        return msg.sender_id, msg.sender
    args = event.text.split()
    if len(args) > 1:
        try:
            entity = await event.client.get_entity(args[1])
            return entity.id, entity
        except:
            pass
    return None, None

async def edit_or_reply(event, text, **kwargs):
    try:
        await event.edit(text, **kwargs)
    except:
        await event.reply(text, **kwargs)

def human_size(size_bytes):
    for unit in ['B','KB','MB','GB','TB']:
        if size_bytes < 1024:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024
    return f"{size_bytes:.2f} PB"

def extract_user_and_reason(text, split=2):
    parts = text.split(None, split)
    if len(parts) == 1:
        return None, None
    elif len(parts) == 2:
        return parts[1], None
    else:
        return parts[1], parts[2]

async def get_display_name(user):
    if isinstance(user, User):
        name = user.first_name or ""
        if user.last_name:
            name += f" {user.last_name}"
        return name
    elif hasattr(user, 'title'):
        return user.title
    return str(user)

RODRIGO_ASCII = """
╔══════════════════════════════════╗
║     🔥  R O D R I G O  🔥       ║
║   السورس الأقوى في الكون         ║
║   @M_A_171 | @x_aa_a            ║
╚══════════════════════════════════╝
"""
