import asyncio
import random
from telethon import events
from telethon.tl.types import (
    MessageEntityCustomEmoji, InputStickerSetID
)
from rodrigo.__main__ import client
from rodrigo.config import Config

PREFIX = Config.PREFIX

PREMIUM_EMOJIS_IDS = {
    "fire": 5447644880824181073,
    "star": 5368324170671202286,
    "heart": 5445284956105793407,
    "crown": 5373141891321699086,
    "diamond": 5471952986970267163,
    "rocket": 5467538955098992071,
    "lightning": 5368324170671202286,
    "100": 5373244742294966984,
    "trophy": 5373244742294966984,
    "skull": 5444954949281055492,
}

@client.on(events.NewMessage(pattern=rf"\{PREFIX}premium$", outgoing=True))
async def premium_info(event):
    await event.edit(
        f"⭐ **Rodrigo Premium Features**\n\n"
        f"✅ 300+ أمر\n"
        f"✅ أوامر عربية حصرية\n"
        f"✅ خطوط متميزة\n"
        f"✅ ألعاب متطورة\n"
        f"✅ أوامر أنمي\n"
        f"✅ أدوات رياضية\n"
        f"✅ سوشيال ميديا\n"
        f"✅ تأثيرات نصية\n"
        f"✅ جدولة رسائل\n"
        f"✅ نظام نقاط\n\n"
        f"📢 القناة: {Config.CHANNEL}\n"
        f"👥 الجروب: {Config.GROUP}\n\n"
        f"🔥 **Rodrigo** | أقوى سورس في الكون"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}boostinfo$", outgoing=True))
async def boost_info(event):
    try:
        chat = await event.get_chat()
        if hasattr(chat, 'level'):
            level = chat.level or 0
        else:
            level = 0
        await event.edit(
            f"⚡ **معلومات البوست**\n\n"
            f"📊 المستوى: {level}\n"
            f"💬 الجروب: {chat.title}\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}status(?: |$)(.*)", outgoing=True))
async def set_status(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit(
            "❌ الاستخدام: `.status النص`\n\n"
            "💡 يعدّل البايو تلقائياً"
        )
    try:
        from telethon.tl.functions.account import UpdateProfileRequest
        await client(UpdateProfileRequest(about=text))
        await event.edit(
            f"✅ **تم تحديث الحالة**\n\n"
            f"💬 {text}\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}emoji(?: |$)(.*)", outgoing=True))
async def send_emoji_art(event):
    name = event.pattern_match.group(1).strip().lower()
    arts = {
        "heart": "❤️🧡💛💚💙💜🖤🤍🤎\n💗💓💞💕💟❣️💔\n❤️‍🔥❤️‍🩹",
        "star": "⭐🌟💫✨🌠🌌🌃\n⭐⭐⭐⭐⭐\n✨✨✨✨✨",
        "fire": "🔥🔥🔥\n🔥❤️‍🔥🔥\n🔥🔥🔥\n💥RODRIGO💥",
        "flower": "🌸🌺🌻🌹🌷\n🌷🌸🌺🌻🌹\n🌹🌷🌸🌺🌻",
        "music": "🎵🎶🎵🎶🎵\n🎸🎹🎺🎻🥁\n🎵🎶🎵🎶🎵",
        "skull": "💀☠️💀☠️💀\n☠️💀☠️💀☠️\n💀☠️💀☠️💀",
        "crown": "👑✨👑✨👑\n✨👑RODRIGO👑✨\n👑✨👑✨👑",
    }
    if name in arts:
        await event.edit(arts[name] + f"\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    else:
        await event.edit(
            f"🎨 **الأشكال المتاحة:**\n\n"
            + "\n".join(f"• `{k}`" for k in arts.keys())
            + f"\n\nالاستخدام: `.emoji heart`\n\n🔥 **Rodrigo** | {Config.CHANNEL}"
        )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}neon(?: |$)(.*)", outgoing=True))
async def neon_text(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.neon النص`")
    neon_map = str.maketrans(
        "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789",
        "ᴀʙᴄᴅᴇꜰɢʜɪᴊᴋʟᴍɴᴏᴘǫʀsᴛᴜᴠᴡxʏᴢᴀʙᴄᴅᴇꜰɢʜɪᴊᴋʟᴍɴᴏᴘǫʀsᴛᴜᴠᴡxʏᴢ0123456789"
    )
    converted = text.translate(neon_map)
    await event.edit(f"🌟 {converted} 🌟")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}separator(?: |$)(.*)", outgoing=True))
async def separator(event):
    style = event.pattern_match.group(1).strip() or "line"
    separators = {
        "line": "━━━━━━━━━━━━━━━━━━━━",
        "stars": "⭐⭐⭐⭐⭐⭐⭐⭐⭐⭐",
        "fire": "🔥🔥🔥🔥🔥🔥🔥🔥🔥🔥",
        "dots": "• • • • • • • • • •",
        "arrows": "► ► ► ► ► ► ► ► ► ►",
        "hearts": "❤️❤️❤️❤️❤️❤️❤️❤️❤️❤️",
        "diamonds": "◆◆◆◆◆◆◆◆◆◆",
        "double": "══════════════════════",
        "triple": "≡≡≡≡≡≡≡≡≡≡≡≡≡≡≡≡≡≡≡≡",
        "wave": "〰〰〰〰〰〰〰〰〰〰",
    }
    if style in separators:
        await event.edit(separators[style])
    else:
        all_seps = "\n".join(f"`{k}` → {v}" for k, v in list(separators.items())[:5])
        await event.edit(
            f"📏 **الفواصل المتاحة:**\n\n{all_seps}\n...\n\n"
            f"الاستخدام: `.separator fire`\n\n🔥 **Rodrigo** | {Config.CHANNEL}"
        )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}frame(?: |$)(.*)", outgoing=True))
async def frame_text(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.frame النص`")
    frames = [
        ("╔═══╗", "║", "║", "╚═══╝"),
        ("┌───┐", "│", "│", "└───┘"),
        ("▛▀▀▀▜", "▌", "▐", "▙▄▄▄▟"),
        ("🔥🔥🔥", "🔥", "🔥", "🔥🔥🔥"),
        ("⭐⭐⭐", "⭐", "⭐", "⭐⭐⭐"),
    ]
    f = random.choice(frames)
    width = len(text) + 4
    top = f[0][0] + f[0][1:-1] * width + f[0][-1]
    mid = f[1] + f"  {text}  " + f[2]
    bot = f[3][0] + f[3][1:-1] * width + f[3][-1]
    await event.edit(f"{top}\n{mid}\n{bot}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}header(?: |$)(.*)", outgoing=True))
async def header_text(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.header النص`")
    await event.edit(
        f"━━━━━━━━━━━━━━━━━━\n"
        f"🔥 **{text}** 🔥\n"
        f"━━━━━━━━━━━━━━━━━━\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}footer(?: |$)(.*)", outgoing=True))
async def footer_text(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.footer النص`")
    await event.edit(
        f"{text}\n\n"
        f"━━━━━━━━━━━━━━━━━━\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}\n"
        f"📢 {Config.CHANNEL} | 👥 {Config.GROUP}"
    )
