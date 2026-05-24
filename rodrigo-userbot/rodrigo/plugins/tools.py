import os
import re
import asyncio
import hashlib
import random
import string
from telethon import events
from rodrigo.__main__ import client
from rodrigo.config import Config
from rodrigo.helpers import is_sudo

PREFIX = Config.PREFIX

@client.on(events.NewMessage(pattern=rf"\{PREFIX}help(?: |$)(.*)", outgoing=True))
async def help_cmd(event):
    plugin = event.pattern_match.group(1).strip().lower()
    if plugin:
        plugin_helps = {
            "admin": (
                "👑 **Admin Commands:**\n\n"
                "`.ban` - بان يوزر\n`.unban` - أنبان\n`.kick` - كيك\n"
                "`.mute` - ميوت\n`.unmute` - أنميوت\n`.promote` - ترقية\n"
                "`.demote` - تنزيل\n`.pin` - تثبيت\n`.unpin` - فك تثبيت\n"
                "`.del` - حذف رسالة\n`.purge` - حذف كمية رسائل\n"
                "`.warn` - تحذير\n`.unwarn` - فك تحذير\n`.warns` - شوف التحذيرات\n"
                "`.setwarnlimit` - حد التحذيرات\n`.adminlist` - قائمة الأدمنز\n"
                "`.banall` - بان الكل\n`.muteall` - ميوت الكل\n`.unmuteall` - فك ميوت الكل\n"
                "`.report` - بلاغ للأدمنز"
            ),
            "fun": (
                "🎭 **Fun Commands:**\n\n"
                "`.slap` `.hug` `.pat` `.kiss` `.poke` `.bite` `.punch`\n"
                "`.shoot` `.lick` `.cuddle` `.wave` `.blush` `.cry`\n"
                "`.laugh` `.dance` `.love` `.angry`\n"
                "`.dice` - نرد\n`.flip` - عملة\n`.rps` - حجر ورقة مقص\n"
                "`.magic8` - الكرة السحرية\n`.fortune` - فألك\n"
                "`.joke` - نكتة\n`.quote` - اقتباس\n`.rate` - تقييم\n"
                "`.iq` - اختبار ذكاء\n`.wouldyourather` - اختار\n"
                "`.truth` - صدق أو كذب\n`.dare` - جرأة\n"
                "`.shrug` `.tableflip` `.lenny` `.zalgo` `.aesthetic`"
            ),
            "utils": (
                "🔧 **Utility Commands:**\n\n"
                "`.calc` - حاسبة\n`.translate` - ترجمة\n`.wiki` - ويكيبيديا\n"
                "`.weather` - الطقس\n`.b64encode` - تشفير Base64\n"
                "`.b64decode` - فك تشفير\n`.binary` - تحويل Binary\n"
                "`.hex` - تحويل Hex\n`.morse` - مورس كود\n"
                "`.reverse` - عكس النص\n`.upper` - أحرف كبيرة\n"
                "`.lower` - أحرف صغيرة\n`.bold` `.italic` `.mono` `.spoiler`\n"
                "`.count` - إحصائيات نص\n`.time` `.date` - الوقت والتاريخ\n"
                "`.say` `.echo` - رسائل\n`.paste` - رفع نص\n"
                "`.short` - اختصار روابط\n`.roman` - أرقام رومانية\n"
                "`.ytsearch` `.google` - بحث\n`.zalgo` `.aesthetic`"
            ),
            "info": (
                "ℹ️ **Info Commands:**\n\n"
                "`.id` - الأيدي\n`.userinfo` - معلومات يوزر\n"
                "`.chatinfo` - معلومات الجروب\n`.botinfo` - معلومات البوت\n"
                "`.sysinfo` - معلومات النظام\n`.neofetch` - نيوفيتش\n"
                "`.ping` - بينج\n`.dc` - الـ DC\n`.uptime` - وقت التشغيل\n"
                "`.speedtest` - قياس السرعة\n`.myid` - أيديك\n`.profile` - صورة بروفايل"
            ),
        }
        if plugin in plugin_helps:
            await event.edit(plugin_helps[plugin] + f"\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
        else:
            await event.edit(f"❌ مفيش مساعدة لـ `{plugin}`\n\nالبلجنز: admin, fun, utils, info, media, games, tools, owner, dev")
        return

    help_text = (
        f"🔥 **Rodrigo Userbot - القائمة الرئيسية**\n\n"
        f"**البادئة:** `{PREFIX}`\n\n"
        f"━━━━━━━━━━━━━━━━━━\n"
        f"👑 `.help admin` - أوامر الإدارة\n"
        f"🎭 `.help fun` - أوامر الفن\n"
        f"🔧 `.help utils` - أوامر مساعدة\n"
        f"ℹ️ `.help info` - أوامر المعلومات\n"
        f"🎞️ `.help media` - أوامر الميديا\n"
        f"🎮 `.help games` - أوامر الألعاب\n"
        f"🛠️ `.help tools` - أوامر الأدوات\n"
        f"👤 `.help owner` - أوامر المالك\n"
        f"💻 `.help dev` - أوامر المطور\n"
        f"━━━━━━━━━━━━━━━━━━\n\n"
        f"**📊 الإجمالي: 300+ أمر**\n"
        f"**📌 الإصدار:** `{Config.VERSION}`\n\n"
        f"👤 المطور: {Config.OWNER_USERNAME}\n"
        f"📢 القناة: {Config.CHANNEL}\n"
        f"👥 الجروب: {Config.GROUP}\n\n"
        f"🔥 **Rodrigo** | أقوى سورس في الكون"
    )
    await event.edit(help_text)

@client.on(events.NewMessage(pattern=rf"\{PREFIX}cmds$", outgoing=True))
async def all_commands(event):
    await event.edit(
        f"📋 **كل أوامر Rodrigo**\n\n"
        f"**Admin:** ban, unban, kick, mute, unmute, promote, demote, pin, unpin, unpinall, del, purge, purgeme, warn, unwarn, warns, setwarnlimit, adminlist, kickme, banall, muteall, unmuteall, report, setrank\n\n"
        f"**Fun:** slap, hug, pat, kiss, poke, bite, punch, shoot, lick, cuddle, wave, blush, cry, laugh, dance, love, angry, dice, flip, roll, rps, magic8, fortune, joke, quote, rate, iq, wouldyourather, truth, dare, random, shrug, tableflip, unflip, disapprove, lenny, spinner, zalgo, aesthetic\n\n"
        f"**Utils:** calc, b64encode, b64decode, binary, hex, morse, reverse, upper, lower, bold, italic, mono, spoiler, count, time, date, say, echo, translate, wiki, paste, short, roman, ytsearch, google, weather\n\n"
        f"**Info:** id, userinfo, chatinfo, botinfo, sysinfo, ping, dc, neofetch, uptime, speedtest, myid, profile\n\n"
        f"**Media:** kang, tofile, togif, dl, forward, caption, save, info, upload\n\n"
        f"**Stickers:** sticker, getsticker, stickerpack, stealsticker, kang\n\n"
        f"**Group:** settitle, setdesc, setphoto, members, link, leave, chats, lock, unlock, gban, ungban, gbanlist\n\n"
        f"**Notes:** save, get, clear, notes, clearall\n\n"
        f"**Filters:** filter, filters, stop, stopall, blacklist, unblacklist, blacklists\n\n"
        f"**Welcome:** setwelcome, resetwelcome, setgoodbye, resetgoodbye, setrules, rules, resetrules\n\n"
        f"**Games:** slots, roulette, quiz, riddle, trivia, guess, roll, number, choose, battle, emoji\n\n"
        f"**AFK:** afk, afkoff\n\n"
        f"**Schedule:** remind, timer, countdown, slowmode, at, delay\n\n"
        f"**Owner:** broadcast, addsudo, delsudo, sudos, block, unblock, stats, leaveall, users\n\n"
        f"**Dev:** eval, exec, bash, pip, restart, update, setvar, getvar, delvar, vars, debug\n\n"
        f"**Tools:** help, cmds, paste, hash, password, qr, tts, ping, calc, invite, bio, setbio, setname, setphoto, username, read, unread, online, offline, typing\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}hash(?: |$)(.*)", outgoing=True))
async def hash_text(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ الاستخدام: `.hash النص`")
    md5 = hashlib.md5(text.encode()).hexdigest()
    sha1 = hashlib.sha1(text.encode()).hexdigest()
    sha256 = hashlib.sha256(text.encode()).hexdigest()
    await event.edit(
        f"🔐 **Hash**\n\n"
        f"**النص:** `{text}`\n\n"
        f"**MD5:** `{md5}`\n"
        f"**SHA1:** `{sha1}`\n"
        f"**SHA256:** `{sha256}`\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}password(?: |$)(\d*)", outgoing=True))
async def generate_password(event):
    length = int(event.pattern_match.group(1) or 16)
    if length > 64:
        length = 64
    chars = string.ascii_letters + string.digits + "!@#$%^&*"
    password = ''.join(random.choice(chars) for _ in range(length))
    await event.edit(
        f"🔑 **باسورد عشوائي ({length} حرف)**\n\n"
        f"`{password}`\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}bio(?: |$)(.*)", outgoing=True))
async def get_bio(event):
    if event.reply_to_msg_id:
        msg = await event.get_reply_message()
        user = msg.sender
    else:
        try:
            arg = event.text.split(None, 1)
            user = await client.get_entity(arg[1].strip()) if len(arg) > 1 else await client.get_me()
        except:
            user = await client.get_me()
    full_user = await client.get_entity(user.id)
    bio = getattr(full_user, 'about', None) or "مفيش بايو"
    await event.edit(
        f"📝 **البايو**\n\n"
        f"👤 {getattr(full_user, 'first_name', 'Unknown')}\n"
        f"💬 {bio}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}setbio(?: |$)(.*)", outgoing=True))
async def set_bio(event):
    bio = event.pattern_match.group(1).strip()
    try:
        from telethon.tl.functions.account import UpdateProfileRequest
        await client(UpdateProfileRequest(about=bio))
        await event.edit(
            f"✅ **تم تغيير البايو**\n\n"
            f"💬 {bio}\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}setname(?: |$)(.*)", outgoing=True))
async def set_name(event):
    name = event.pattern_match.group(1).strip()
    if not name:
        return await event.edit("❌ الاستخدام: `.setname الاسم`")
    parts = name.split(None, 1)
    first = parts[0]
    last = parts[1] if len(parts) > 1 else ""
    try:
        from telethon.tl.functions.account import UpdateProfileRequest
        await client(UpdateProfileRequest(first_name=first, last_name=last))
        await event.edit(
            f"✅ **تم تغيير الاسم إلى:** {name}\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}username(?: |$)(.*)", outgoing=True))
async def set_username(event):
    username = event.pattern_match.group(1).strip().replace("@", "")
    try:
        from telethon.tl.functions.account import UpdateUsernameRequest
        await client(UpdateUsernameRequest(username))
        await event.edit(
            f"✅ **تم تغيير اليوزرنيم إلى:** @{username}\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}setphoto$", outgoing=True))
async def set_profile_photo(event):
    if not event.reply_to_msg_id:
        return await event.edit("❌ رد على صورة")
    msg = await event.get_reply_message()
    if not msg.photo:
        return await event.edit("❌ الرسالة مش صورة")
    await event.edit("⏳ جاري التغيير...")
    try:
        photo_file = await msg.download_media(bytes)
        import io
        from telethon.tl.functions.photos import UploadProfilePhotoRequest
        uploaded = await client.upload_file(io.BytesIO(photo_file))
        await client(UploadProfilePhotoRequest(file=uploaded))
        await event.edit(f"✅ **تم تغيير الصورة الشخصية**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}read$", outgoing=True))
async def mark_read(event):
    await client.send_read_acknowledge(event.chat_id)
    await event.edit(f"✅ **تم قراءة الشات**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}online$", outgoing=True))
async def set_online(event):
    from telethon.tl.functions.account import UpdateStatusRequest
    await client(UpdateStatusRequest(offline=False))
    await event.edit(f"🟢 **أنت الآن أونلاين**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}offline$", outgoing=True))
async def set_offline(event):
    from telethon.tl.functions.account import UpdateStatusRequest
    await client(UpdateStatusRequest(offline=True))
    await event.edit(f"🔴 **أنت الآن أوفلاين**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}typing(?: |$)(\d*)", outgoing=True))
async def simulate_typing(event):
    secs = int(event.pattern_match.group(1) or 5)
    from telethon.tl.functions.messages import SetTypingRequest
    from telethon.tl.types import SendMessageTypingAction, SendMessageCancelAction
    await client(SetTypingRequest(event.chat_id, SendMessageTypingAction()))
    await event.delete()
    await asyncio.sleep(secs)
    await client(SetTypingRequest(event.chat_id, SendMessageCancelAction()))

@client.on(events.NewMessage(pattern=rf"\{PREFIX}invite(?: |$)(.*)", outgoing=True))
async def invite_user(event):
    if not is_sudo(event.sender_id):
        return
    args = event.text.split()
    if len(args) < 3:
        return await event.edit("❌ الاستخدام: `.invite @username @chat`")
    try:
        user = await client.get_entity(args[1])
        chat = await client.get_entity(args[2])
        from telethon.tl.functions.channels import InviteToChannelRequest
        await client(InviteToChannelRequest(chat, [user]))
        await event.edit(
            f"✅ **تم الدعوة**\n\n"
            f"👤 {args[1]} ← {args[2]}\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}tts(?: |$)(.*)", outgoing=True))
async def text_to_speech(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ الاستخدام: `.tts النص`")
    await event.edit("🔊 جاري التحويل...")
    try:
        from gtts import gTTS
        import io
        tts = gTTS(text=text, lang='ar')
        buf = io.BytesIO()
        tts.write_to_fp(buf)
        buf.seek(0)
        await client.send_file(
            event.chat_id, buf,
            voice_note=True,
            caption=f"🔊 {text[:100]}\n\n🔥 **Rodrigo** | {Config.CHANNEL}"
        )
        await event.delete()
    except Exception as e:
        await event.edit(f"❌ {e}\n\n💡 ثبّت: `pip install gTTS`")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}qr(?: |$)(.*)", outgoing=True))
async def generate_qr(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ الاستخدام: `.qr النص أو الرابط`")
    await event.edit("⏳ جاري الإنشاء...")
    try:
        import qrcode
        import io
        qr = qrcode.QRCode(version=1, box_size=10, border=5)
        qr.add_data(text)
        qr.make(fit=True)
        img = qr.make_image(fill_color="black", back_color="white")
        buf = io.BytesIO()
        img.save(buf, format="PNG")
        buf.seek(0)
        await client.send_file(
            event.chat_id, buf,
            caption=f"📱 QR Code\n`{text[:100]}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}"
        )
        await event.delete()
    except Exception as e:
        await event.edit(f"❌ {e}\n\n💡 ثبّت: `pip install qrcode[pil]`")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}contacts$", outgoing=True))
async def list_contacts(event):
    from telethon.tl.functions.contacts import GetContactsRequest
    contacts = await client(GetContactsRequest(hash=0))
    text = f"👥 **جهات الاتصال ({len(contacts.users)}):**\n\n"
    for user in contacts.users[:20]:
        text += f"• [{user.first_name}](tg://user?id={user.id})\n"
    if len(contacts.users) > 20:
        text += f"\n... و {len(contacts.users) - 20} أكتر"
    text += f"\n\n🔥 **Rodrigo** | {Config.CHANNEL}"
    await event.edit(text, parse_mode="md")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}unread$", outgoing=True))
async def show_unread(event):
    unread = []
    async for dialog in client.iter_dialogs():
        if dialog.unread_count > 0:
            unread.append(f"• {dialog.title or 'Unknown'}: `{dialog.unread_count}`")
        if len(unread) >= 15:
            break
    if not unread:
        return await event.edit(f"✅ مفيش رسائل غير مقروءة\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    text = f"📬 **غير مقروء:**\n\n" + "\n".join(unread) + f"\n\n🔥 **Rodrigo** | {Config.CHANNEL}"
    await event.edit(text)

@client.on(events.NewMessage(pattern=rf"\{PREFIX}clearall$", outgoing=True))
async def clear_history(event):
    if not is_sudo(event.sender_id):
        return
    await event.edit(
        f"⚠️ استخدم `.bash` لتنفيذ عمليات قاعدة البيانات\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}savedsession$", outgoing=True))
async def saved_session(event):
    if not is_sudo(event.sender_id):
        return
    session = Config.SESSION_STRING
    await client.send_message("me",
        f"🔑 **Session String**\n\n"
        f"`{session}`\n\n"
        f"⚠️ لا تشارك هذا مع أي أحد!\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )
    await event.edit(f"✅ **تم إرسال الجلسة لمحادثاتك**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
