from telethon import events
from rodrigo.__main__ import client
from rodrigo.config import Config
from rodrigo.database import Database

PREFIX = Config.PREFIX

@client.on(events.NewMessage(pattern=rf"\{PREFIX}setwelcome(?: |$)(.*)", outgoing=True))
async def set_welcome(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit(
            "❌ الاستخدام: `.setwelcome النص`\n\n"
            "**المتغيرات:**\n"
            "`{name}` - اسم المستخدم\n"
            "`{chat}` - اسم الجروب\n"
            "`{id}` - أيدي المستخدم"
        )
    Database.set_welcome(event.chat_id, text)
    await event.edit(f"✅ **تم تعيين رسالة الترحيب**\n\n{text}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}resetwelcome$", outgoing=True))
async def reset_welcome(event):
    Database.set_welcome(event.chat_id, None)
    await event.edit(f"✅ **تم إعادة تعيين رسالة الترحيب**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}setwelcome$", outgoing=True))
async def get_welcome(event):
    text = Database.get_welcome(event.chat_id)
    if not text:
        return await event.edit("❌ مفيش رسالة ترحيب معينة")
    await event.edit(f"📋 **رسالة الترحيب:**\n\n{text}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}setgoodbye(?: |$)(.*)", outgoing=True))
async def set_goodbye(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ الاستخدام: `.setgoodbye النص`")
    Database.set_goodbye(event.chat_id, text)
    await event.edit(f"✅ **تم تعيين رسالة الوداع**\n\n{text}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}resetgoodbye$", outgoing=True))
async def reset_goodbye(event):
    Database.set_goodbye(event.chat_id, None)
    await event.edit(f"✅ **تم إعادة تعيين رسالة الوداع**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}setrules(?: |$)(.*)", outgoing=True))
async def set_rules(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ الاستخدام: `.setrules القواعد`")
    Database.set_rules(event.chat_id, text)
    await event.edit(f"✅ **تم تعيين القواعد**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}rules$", outgoing=True))
async def get_rules(event):
    rules = Database.get_rules(event.chat_id)
    if not rules:
        return await event.edit("❌ مفيش قواعد معينة لهذا الجروب")
    await event.edit(f"📋 **القواعد:**\n\n{rules}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}resetrules$", outgoing=True))
async def reset_rules(event):
    Database.set_rules(event.chat_id, None)
    await event.edit(f"✅ **تم إعادة تعيين القواعد**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.ChatAction)
async def welcome_handler(event):
    if event.user_joined or event.user_added:
        user = await event.get_user()
        chat = await event.get_chat()
        welcome_text = Database.get_welcome(event.chat_id)
        if welcome_text:
            text = welcome_text.format(
                name=user.first_name if user else "عضو جديد",
                chat=chat.title if chat else "الجروب",
                id=user.id if user else ""
            )
            await client.send_message(event.chat_id, text, parse_mode="md")
    elif event.user_left or event.user_kicked:
        user = await event.get_user()
        chat = await event.get_chat()
        goodbye_text = Database.get_goodbye(event.chat_id)
        if goodbye_text:
            text = goodbye_text.format(
                name=user.first_name if user else "عضو",
                chat=chat.title if chat else "الجروب",
                id=user.id if user else ""
            )
            await client.send_message(event.chat_id, text, parse_mode="md")
