import asyncio
import random
from telethon import events
from rodrigo.__main__ import client
from rodrigo.config import Config
from rodrigo.helpers import is_owner, is_sudo

PREFIX = Config.PREFIX

@client.on(events.NewMessage(pattern=rf"\{PREFIX}spam(?: |$)(.*)", outgoing=True))
async def spam_msg(event):
    if not is_sudo(event.sender_id):
        return
    args = event.pattern_match.group(1).strip().split(None, 1)
    if len(args) < 2:
        return await event.edit("❌ `.spam عدد الرسالة`")
    try:
        count = int(args[0])
        text = args[1]
    except:
        return await event.edit("❌ صيغة خاطئة")
    if count > 20:
        count = 20
    await event.delete()
    for _ in range(count):
        await client.send_message(event.chat_id, text)
        await asyncio.sleep(0.5)

@client.on(events.NewMessage(pattern=rf"\{PREFIX}asspam(?: |$)(.*)", outgoing=True))
async def asspam(event):
    if not is_sudo(event.sender_id):
        return
    args = event.text.split(None, 2)
    if len(args) < 3:
        return await event.edit("❌ `.asspam عدد النص`")
    try:
        count = int(args[1])
        text = args[2]
    except:
        return await event.edit("❌ صيغة خاطئة")
    if count > 30:
        count = 30
    msg = await event.edit(f"⏳ جاري الإرسال {count} مرة...")
    for i in range(count):
        await client.send_message(event.chat_id, text)
        await asyncio.sleep(0.3)
    await msg.delete()

@client.on(events.NewMessage(pattern=rf"\{PREFIX}type(?: |$)(.*)", outgoing=True))
async def typewriter(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.type النص`")
    msg = await event.edit("✏️")
    displayed = ""
    for char in text:
        displayed += char
        try:
            await msg.edit(displayed + "▌")
            await asyncio.sleep(0.05)
        except:
            pass
    await msg.edit(displayed)

@client.on(events.NewMessage(pattern=rf"\{PREFIX}loading$", outgoing=True))
async def loading_bar(event):
    frames = [
        "▱▱▱▱▱▱▱▱▱▱ 0%",
        "▰▱▱▱▱▱▱▱▱▱ 10%",
        "▰▰▱▱▱▱▱▱▱▱ 20%",
        "▰▰▰▱▱▱▱▱▱▱ 30%",
        "▰▰▰▰▱▱▱▱▱▱ 40%",
        "▰▰▰▰▰▱▱▱▱▱ 50%",
        "▰▰▰▰▰▰▱▱▱▱ 60%",
        "▰▰▰▰▰▰▰▱▱▱ 70%",
        "▰▰▰▰▰▰▰▰▱▱ 80%",
        "▰▰▰▰▰▰▰▰▰▱ 90%",
        "▰▰▰▰▰▰▰▰▰▰ 100%",
    ]
    msg = await event.edit(f"⏳ {frames[0]}")
    for frame in frames[1:]:
        await asyncio.sleep(0.4)
        await msg.edit(f"⏳ {frame}")
    await msg.edit(f"✅ **اكتمل!**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}matrix$", outgoing=True))
async def matrix_effect(event):
    chars = "01アウエオカキクケコサシスセソタチツテトナニヌネノ"
    lines = []
    for _ in range(5):
        line = "".join(random.choice(chars) for _ in range(20))
        lines.append(f"`{line}`")
    matrix = "\n".join(lines)
    msg = await event.edit(f"💻 **Matrix**\n\n{matrix}")
    for _ in range(4):
        await asyncio.sleep(0.5)
        lines = []
        for _ in range(5):
            line = "".join(random.choice(chars) for _ in range(20))
            lines.append(f"`{line}`")
        matrix = "\n".join(lines)
        try:
            await msg.edit(f"💻 **Matrix**\n\n{matrix}")
        except:
            pass
    await msg.edit(f"💊 **اختار: الحبة الحمراء أم الزرقاء؟**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}ghost$", outgoing=True))
async def ghost_msg(event):
    if not event.reply_to_msg_id:
        return await event.edit("❌ رد على رسالة")
    msg = await event.get_reply_message()
    text = msg.text or "📎 ميديا"
    await msg.delete()
    await event.edit(f"👻 **رسالة محذوفة:**\n\n{text[:500]}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}mock(?: |$)(.*)", outgoing=True))
async def mock_text(event):
    text = event.pattern_match.group(1).strip()
    if event.reply_to_msg_id and not text:
        msg = await event.get_reply_message()
        text = msg.text or ""
    if not text:
        return await event.edit("❌ `.mock النص`")
    mocked = "".join(
        c.upper() if i % 2 == 0 else c.lower()
        for i, c in enumerate(text)
    )
    await event.edit(mocked)

@client.on(events.NewMessage(pattern=rf"\{PREFIX}owo(?: |$)(.*)", outgoing=True))
async def owo_text(event):
    text = event.pattern_match.group(1).strip()
    if event.reply_to_msg_id and not text:
        msg = await event.get_reply_message()
        text = msg.text or ""
    if not text:
        return await event.edit("❌ `.owo النص`")
    owo = text.replace("r", "w").replace("l", "w").replace("R", "W").replace("L", "W")
    faces = [" owo", " uwu", " >w<", " ^w^"]
    await event.edit(owo + random.choice(faces))

@client.on(events.NewMessage(pattern=rf"\{PREFIX}yell(?: |$)(.*)", outgoing=True))
async def yell_text(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.yell النص`")
    await event.edit(text.upper() + "!!!!!!")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}whisper(?: |$)(.*)", outgoing=True))
async def whisper_text(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.whisper النص`")
    await event.edit(f"🤫 __{text.lower()}__...", parse_mode="md")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}forward2(?: |$)(.*)", outgoing=True))
async def forward_to_saved(event):
    if not event.reply_to_msg_id:
        return await event.edit("❌ رد على رسالة")
    msg = await event.get_reply_message()
    await client.forward_messages("me", msg)
    await event.edit(f"☁️ **تم الحفظ في المحفوظات**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}copyall(?: |$)(\d+)", outgoing=True))
async def copy_all(event):
    if not is_sudo(event.sender_id):
        return
    count = int(event.pattern_match.group(1) or 10)
    args = event.text.split()
    if len(args) < 3:
        return await event.edit("❌ `.copyall عدد @الوجهة`")
    target = args[2]
    await event.edit(f"⏳ جاري النسخ ({count} رسالة)...")
    copied = 0
    async for msg in client.iter_messages(event.chat_id, limit=count):
        try:
            await client.forward_messages(target, msg)
            copied += 1
            await asyncio.sleep(0.5)
        except:
            pass
    await event.edit(
        f"✅ **تم النسخ:** {copied} رسالة\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}explosion$", outgoing=True))
async def explosion_effect(event):
    frames = ["💥", "🔥💥", "🔥💥🔥", "💥🔥💥🔥💥", "🔥💥🔥💥🔥💥🔥", "💥🔥💥🔥💥🔥💥🔥💥"]
    msg = await event.edit(frames[0])
    for frame in frames[1:]:
        await asyncio.sleep(0.2)
        await msg.edit(frame)
    await asyncio.sleep(0.3)
    await msg.edit(f"💥 **BOOM!** 💥\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
