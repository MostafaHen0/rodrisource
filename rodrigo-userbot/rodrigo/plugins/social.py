from telethon import events
from rodrigo.__main__ import client
from rodrigo.config import Config

PREFIX = Config.PREFIX

@client.on(events.NewMessage(pattern=rf"\{PREFIX}tiktok(?: |$)(.*)", outgoing=True))
async def tiktok_search(event):
    query = event.pattern_match.group(1).strip()
    if not query:
        return await event.edit("❌ الاستخدام: `.tiktok البحث`")
    await event.edit(
        f"🎵 **TikTok Search**\n\n"
        f"🔍 {query}\n"
        f"🔗 https://www.tiktok.com/search?q={query.replace(' ', '+')}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}instagram(?: |$)(.*)", outgoing=True))
async def instagram_profile(event):
    username = event.pattern_match.group(1).strip().replace("@", "")
    if not username:
        return await event.edit("❌ الاستخدام: `.instagram username`")
    await event.edit(
        f"📸 **Instagram**\n\n"
        f"👤 @{username}\n"
        f"🔗 https://instagram.com/{username}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}twitter(?: |$)(.*)", outgoing=True))
async def twitter_profile(event):
    username = event.pattern_match.group(1).strip().replace("@", "")
    if not username:
        return await event.edit("❌ الاستخدام: `.twitter username`")
    await event.edit(
        f"🐦 **Twitter/X**\n\n"
        f"👤 @{username}\n"
        f"🔗 https://twitter.com/{username}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}github(?: |$)(.*)", outgoing=True))
async def github_profile(event):
    username = event.pattern_match.group(1).strip()
    if not username:
        return await event.edit("❌ الاستخدام: `.github username`")
    await event.edit(
        f"🐙 **GitHub**\n\n"
        f"👤 {username}\n"
        f"🔗 https://github.com/{username}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}youtube(?: |$)(.*)", outgoing=True))
async def youtube_channel(event):
    query = event.pattern_match.group(1).strip()
    if not query:
        return await event.edit("❌ الاستخدام: `.youtube البحث`")
    await event.edit(
        f"▶️ **YouTube**\n\n"
        f"🔍 {query}\n"
        f"🔗 https://youtube.com/results?search_query={query.replace(' ', '+')}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}spotify(?: |$)(.*)", outgoing=True))
async def spotify_search(event):
    query = event.pattern_match.group(1).strip()
    if not query:
        return await event.edit("❌ الاستخدام: `.spotify اسم الأغنية`")
    await event.edit(
        f"🎵 **Spotify**\n\n"
        f"🎶 {query}\n"
        f"🔗 https://open.spotify.com/search/{query.replace(' ', '%20')}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}linkedin(?: |$)(.*)", outgoing=True))
async def linkedin_profile(event):
    username = event.pattern_match.group(1).strip()
    if not username:
        return await event.edit("❌ الاستخدام: `.linkedin username`")
    await event.edit(
        f"💼 **LinkedIn**\n\n"
        f"👤 {username}\n"
        f"🔗 https://linkedin.com/in/{username}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}reddit(?: |$)(.*)", outgoing=True))
async def reddit_search(event):
    query = event.pattern_match.group(1).strip()
    if not query:
        return await event.edit("❌ الاستخدام: `.reddit البحث`")
    await event.edit(
        f"🤖 **Reddit**\n\n"
        f"🔍 {query}\n"
        f"🔗 https://reddit.com/search/?q={query.replace(' ', '+')}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}pinterest(?: |$)(.*)", outgoing=True))
async def pinterest_search(event):
    query = event.pattern_match.group(1).strip()
    if not query:
        return await event.edit("❌ الاستخدام: `.pinterest البحث`")
    await event.edit(
        f"📌 **Pinterest**\n\n"
        f"🔍 {query}\n"
        f"🔗 https://pinterest.com/search/pins/?q={query.replace(' ', '+')}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}discord(?: |$)(.*)", outgoing=True))
async def discord_invite(event):
    code = event.pattern_match.group(1).strip()
    if not code:
        return await event.edit("❌ الاستخدام: `.discord كود_الدعوة`")
    await event.edit(
        f"🎮 **Discord**\n\n"
        f"🔗 https://discord.gg/{code}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}whatsapp(?: |$)(.*)", outgoing=True))
async def whatsapp_link(event):
    phone = event.pattern_match.group(1).strip().replace("+", "").replace(" ", "")
    if not phone:
        return await event.edit("❌ الاستخدام: `.whatsapp الرقم`")
    await event.edit(
        f"💬 **WhatsApp**\n\n"
        f"📱 {phone}\n"
        f"🔗 https://wa.me/{phone}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}telegram(?: |$)(.*)", outgoing=True))
async def telegram_link(event):
    username = event.pattern_match.group(1).strip().replace("@", "")
    if not username:
        return await event.edit("❌ الاستخدام: `.telegram username`")
    await event.edit(
        f"✈️ **Telegram**\n\n"
        f"👤 @{username}\n"
        f"🔗 https://t.me/{username}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}snapchat(?: |$)(.*)", outgoing=True))
async def snapchat_profile(event):
    username = event.pattern_match.group(1).strip()
    if not username:
        return await event.edit("❌ الاستخدام: `.snapchat username`")
    await event.edit(
        f"👻 **Snapchat**\n\n"
        f"👤 {username}\n"
        f"🔗 https://snapchat.com/add/{username}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )
