import base64
import re
import math
import asyncio
from datetime import datetime
from telethon import events
from rodrigo.__main__ import client
from rodrigo.config import Config

PREFIX = Config.PREFIX

@client.on(events.NewMessage(pattern=rf"\{PREFIX}calc(?: |$)(.*)", outgoing=True))
async def calculator(event):
    expr = event.pattern_match.group(1).strip()
    if not expr:
        return await event.edit("❌ الاستخدام: `.calc 5+5*2`")
    try:
        allowed = set("0123456789+-*/^().% ")
        safe = ''.join(c for c in expr if c in allowed)
        safe = safe.replace("^", "**")
        result = eval(safe, {"__builtins__": {}, "math": math})
        await event.edit(
            f"🧮 **الحاسبة**\n\n"
            f"📝 المدخل: `{expr}`\n"
            f"✅ النتيجة: `{result}`\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ خطأ في الحساب: {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}b64encode(?: |$)(.*)", outgoing=True))
async def base64_encode(event):
    text = event.pattern_match.group(1).strip()
    if event.reply_to_msg_id and not text:
        msg = await event.get_reply_message()
        text = msg.text or ""
    if not text:
        return await event.edit("❌ الاستخدام: `.b64encode النص`")
    encoded = base64.b64encode(text.encode()).decode()
    await event.edit(f"🔐 **Base64 Encode**\n\n`{encoded}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}b64decode(?: |$)(.*)", outgoing=True))
async def base64_decode(event):
    text = event.pattern_match.group(1).strip()
    if event.reply_to_msg_id and not text:
        msg = await event.get_reply_message()
        text = msg.text or ""
    if not text:
        return await event.edit("❌ الاستخدام: `.b64decode النص المشفر`")
    try:
        decoded = base64.b64decode(text.encode()).decode()
        await event.edit(f"🔓 **Base64 Decode**\n\n`{decoded}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ خطأ: {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}binary(?: |$)(.*)", outgoing=True))
async def to_binary(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ الاستخدام: `.binary النص`")
    binary = ' '.join(format(ord(c), '08b') for c in text)
    await event.edit(f"💻 **Binary:**\n\n`{binary}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}hex(?: |$)(.*)", outgoing=True))
async def to_hex(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ الاستخدام: `.hex النص`")
    hex_str = text.encode().hex()
    await event.edit(f"🔢 **Hex:**\n\n`{hex_str}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}morse(?: |$)(.*)", outgoing=True))
async def to_morse(event):
    text = event.pattern_match.group(1).strip().upper()
    if not text:
        return await event.edit("❌ الاستخدام: `.morse النص`")
    morse_code = {
        'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..', 'E': '.',
        'F': '..-.', 'G': '--.', 'H': '....', 'I': '..', 'J': '.---',
        'K': '-.-', 'L': '.-..', 'M': '--', 'N': '-.', 'O': '---',
        'P': '.--.', 'Q': '--.-', 'R': '.-.', 'S': '...', 'T': '-',
        'U': '..-', 'V': '...-', 'W': '.--', 'X': '-..-', 'Y': '-.--',
        'Z': '--..', '0': '-----', '1': '.----', '2': '..---', '3': '...--',
        '4': '....-', '5': '.....', '6': '-....', '7': '--...', '8': '---..',
        '9': '----.', ' ': '/'
    }
    result = ' '.join(morse_code.get(c, '?') for c in text)
    await event.edit(f"📡 **Morse Code:**\n\n`{result}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}reverse(?: |$)(.*)", outgoing=True))
async def reverse_text(event):
    text = event.pattern_match.group(1).strip()
    if event.reply_to_msg_id and not text:
        msg = await event.get_reply_message()
        text = msg.text or ""
    if not text:
        return await event.edit("❌ الاستخدام: `.reverse النص`")
    await event.edit(f"🔄 {text[::-1]}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}upper(?: |$)(.*)", outgoing=True))
async def upper_text(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ الاستخدام: `.upper النص`")
    await event.edit(text.upper())

@client.on(events.NewMessage(pattern=rf"\{PREFIX}lower(?: |$)(.*)", outgoing=True))
async def lower_text(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ الاستخدام: `.lower النص`")
    await event.edit(text.lower())

@client.on(events.NewMessage(pattern=rf"\{PREFIX}bold(?: |$)(.*)", outgoing=True))
async def bold_text(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ الاستخدام: `.bold النص`")
    await event.edit(f"**{text}**", parse_mode="md")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}italic(?: |$)(.*)", outgoing=True))
async def italic_text(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ الاستخدام: `.italic النص`")
    await event.edit(f"__{text}__", parse_mode="md")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}mono(?: |$)(.*)", outgoing=True))
async def mono_text(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ الاستخدام: `.mono النص`")
    await event.edit(f"`{text}`", parse_mode="md")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}spoiler(?: |$)(.*)", outgoing=True))
async def spoiler_text(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ الاستخدام: `.spoiler النص`")
    await event.edit(f"||{text}||", parse_mode="md")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}count(?: |$)(.*)", outgoing=True))
async def count_chars(event):
    text = event.pattern_match.group(1).strip()
    if event.reply_to_msg_id and not text:
        msg = await event.get_reply_message()
        text = msg.text or ""
    if not text:
        return await event.edit("❌ الاستخدام: `.count النص`")
    words = len(text.split())
    chars = len(text)
    chars_no_space = len(text.replace(" ", ""))
    await event.edit(
        f"📊 **إحصائيات النص**\n\n"
        f"📝 الكلمات: `{words}`\n"
        f"🔤 الحروف: `{chars}`\n"
        f"🔡 الحروف بدون مسافات: `{chars_no_space}`\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}time$", outgoing=True))
async def current_time(event):
    now = datetime.now()
    await event.edit(
        f"🕐 **الوقت الحالي**\n\n"
        f"📅 التاريخ: `{now.strftime('%Y-%m-%d')}`\n"
        f"⏰ الوقت: `{now.strftime('%H:%M:%S')}`\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}date$", outgoing=True))
async def current_date(event):
    now = datetime.now()
    days = ["الاثنين","الثلاثاء","الأربعاء","الخميس","الجمعة","السبت","الأحد"]
    months = ["يناير","فبراير","مارس","أبريل","مايو","يونيو","يوليو","أغسطس","سبتمبر","أكتوبر","نوفمبر","ديسمبر"]
    await event.edit(
        f"📅 **التاريخ**\n\n"
        f"📆 {days[now.weekday()]} {now.day} {months[now.month-1]} {now.year}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}say(?: |$)(.*)", outgoing=True))
async def say(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ الاستخدام: `.say النص`")
    await event.delete()
    await client.send_message(event.chat_id, text)

@client.on(events.NewMessage(pattern=rf"\{PREFIX}echo(?: |$)(.*)", outgoing=True))
async def echo(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ الاستخدام: `.echo النص`")
    await event.edit(text)

@client.on(events.NewMessage(pattern=rf"\{PREFIX}translate(?: |$)(.*)", outgoing=True))
async def translate_text(event):
    args = event.pattern_match.group(1).strip()
    text_to_translate = ""
    target_lang = "ar"
    if event.reply_to_msg_id:
        msg = await event.get_reply_message()
        text_to_translate = msg.text or ""
        if args:
            target_lang = args.split()[0]
    else:
        parts = args.split(None, 1)
        if len(parts) == 2:
            target_lang = parts[0]
            text_to_translate = parts[1]
        else:
            return await event.edit("❌ الاستخدام: `.translate ar النص` أو رد على رسالة")
    try:
        from googletrans import Translator
        translator = Translator()
        result = translator.translate(text_to_translate, dest=target_lang)
        await event.edit(
            f"🌐 **الترجمة**\n\n"
            f"🔤 الأصلي: {text_to_translate[:200]}\n"
            f"✅ الترجمة: {result.text}\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}\n\n💡 ثبّت: `pip install googletrans==4.0.0rc1`")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}wiki(?: |$)(.*)", outgoing=True))
async def wikipedia_search(event):
    query = event.pattern_match.group(1).strip()
    if not query:
        return await event.edit("❌ الاستخدام: `.wiki الموضوع`")
    await event.edit("🔍 جاري البحث...")
    try:
        import wikipedia
        wikipedia.set_lang("ar")
        summary = wikipedia.summary(query, sentences=3)
        page = wikipedia.page(query)
        await event.edit(
            f"📚 **Wikipedia**\n\n"
            f"🔍 **{page.title}**\n\n"
            f"{summary[:800]}\n\n"
            f"🔗 [اقرأ المزيد]({page.url})\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}",
            parse_mode="md"
        )
    except Exception as e:
        await event.edit(f"❌ {e}\n\n💡 ثبّت: `pip install wikipedia`")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}paste(?: |$)(.*)", outgoing=True))
async def paste_text(event):
    text = event.pattern_match.group(1).strip()
    if event.reply_to_msg_id and not text:
        msg = await event.get_reply_message()
        text = msg.text or ""
    if not text:
        return await event.edit("❌ مفيش نص")
    try:
        import aiohttp
        async with aiohttp.ClientSession() as session:
            async with session.post(
                "https://spaceb.in/api/v1/documents",
                json={"content": text, "extension": "txt"}
            ) as resp:
                data = await resp.json()
                url = f"https://spaceb.in/{data['payload']['id']}"
        await event.edit(
            f"📋 **تم النشر**\n\n"
            f"🔗 الرابط: {url}\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}short(?: |$)(.*)", outgoing=True))
async def shorten_url(event):
    url = event.pattern_match.group(1).strip()
    if not url:
        return await event.edit("❌ الاستخدام: `.short الرابط`")
    try:
        import aiohttp
        async with aiohttp.ClientSession() as session:
            async with session.get(f"https://tinyurl.com/api-create.php?url={url}") as resp:
                short = await resp.text()
        await event.edit(
            f"🔗 **اختصار الرابط**\n\n"
            f"📎 الأصلي: {url[:50]}...\n"
            f"✅ المختصر: {short}\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}zalgo(?: |$)(.*)", outgoing=True))
async def zalgo_text(event):
    import random
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ الاستخدام: `.zalgo النص`")
    zalgo_chars = [
        '\u0300', '\u0301', '\u0302', '\u0303', '\u0304', '\u0305',
        '\u0306', '\u0307', '\u0308', '\u0309', '\u030a', '\u030b',
    ]
    result = ''
    for char in text:
        result += char
        for _ in range(random.randint(2, 5)):
            result += random.choice(zalgo_chars)
    await event.edit(result + f"\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}aesthetic(?: |$)(.*)", outgoing=True))
async def aesthetic_text(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ الاستخدام: `.aesthetic النص`")
    result = ' '.join(text.upper())
    await event.edit(result + f"\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}roman(?: |$)(\d+)", outgoing=True))
async def to_roman(event):
    num = int(event.pattern_match.group(1))
    val = [1000,900,500,400,100,90,50,40,10,9,5,4,1]
    syms = ['M','CM','D','CD','C','XC','L','XL','X','IX','V','IV','I']
    result = ''
    for i in range(len(val)):
        while num >= val[i]:
            result += syms[i]
            num -= val[i]
    await event.edit(f"🏛️ **الأرقام الرومانية:** `{result}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}ytsearch(?: |$)(.*)", outgoing=True))
async def youtube_search(event):
    query = event.pattern_match.group(1).strip()
    if not query:
        return await event.edit("❌ الاستخدام: `.ytsearch البحث`")
    await event.edit(
        f"▶️ **YouTube Search**\n\n"
        f"🔍 البحث: {query}\n"
        f"🔗 الرابط: https://www.youtube.com/results?search_query={query.replace(' ', '+')}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}google(?: |$)(.*)", outgoing=True))
async def google_search(event):
    query = event.pattern_match.group(1).strip()
    if not query:
        return await event.edit("❌ الاستخدام: `.google البحث`")
    await event.edit(
        f"🔍 **Google Search**\n\n"
        f"🔎 البحث: {query}\n"
        f"🔗 الرابط: https://www.google.com/search?q={query.replace(' ', '+')}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}weather(?: |$)(.*)", outgoing=True))
async def weather(event):
    city = event.pattern_match.group(1).strip()
    if not city:
        return await event.edit("❌ الاستخدام: `.weather المدينة`")
    api_key = Config.WEATHER_API
    if not api_key:
        return await event.edit("❌ مش محدد WEATHER_API في الكونفيج")
    try:
        import aiohttp
        async with aiohttp.ClientSession() as session:
            async with session.get(
                f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric&lang=ar"
            ) as resp:
                data = await resp.json()
        desc = data['weather'][0]['description']
        temp = data['main']['temp']
        feels = data['main']['feels_like']
        humidity = data['main']['humidity']
        wind = data['wind']['speed']
        await event.edit(
            f"🌤️ **الطقس في {city}**\n\n"
            f"🌡️ الحرارة: `{temp}°C`\n"
            f"🤔 تبدو: `{feels}°C`\n"
            f"💧 الرطوبة: `{humidity}%`\n"
            f"💨 الرياح: `{wind} م/ث`\n"
            f"📝 الحالة: {desc}\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")
