import random
from telethon import events
from rodrigo.__main__ import client
from rodrigo.config import Config

PREFIX = Config.PREFIX

ANIME_GIFS = {
    "aslap": ["https://media.giphy.com/media/Zau0yrl17uzdK/giphy.gif"],
    "ahug": ["https://media.giphy.com/media/od5H3PmEG5EVq/giphy.gif"],
    "acry": ["https://media.giphy.com/media/d2lcHJTG5Tscg/giphy.gif"],
    "adance": ["https://media.giphy.com/media/6fScAIQR0P0xW/giphy.gif"],
    "akiss": ["https://media.giphy.com/media/ZqlvCTNHpqrio/giphy.gif"],
    "apoke": ["https://media.giphy.com/media/WvVzZ9mCyMjsc/giphy.gif"],
}

ANIME_QUOTES = [
    "الألم لا مفر منه، لكن المعاناة اختيارية — ناروتو 🍃",
    "إذا لم تكن قادراً على العيش، فلن تكون قادراً على الحماية — برولي 💪",
    "الأقوياء لا يحتاجون للماضي — جيرين 🔥",
    "الخطأ ليس في السقوط، بل في عدم النهوض — ليفي ⚔️",
    "الأحلام لا تنتهي — لوفي ☠️",
    "سأكون الملك من طريقي — زورو 🗡️",
    "الشباب الذي لا يعرف شيئاً يجب أن يحلم — إيتاشي 🌙",
    "النور لا يزال يضيء حتى في أحلك الأماكن — نارومي ✨",
    "لا أوجد من أجل القتال، بل أقاتل من أجل الوجود — غوكو 🌟",
    "لأن أحلامي لا تنتهي، سأواصل الركض — ليفي 💫",
]

@client.on(events.NewMessage(pattern=rf"\{PREFIX}animequote$", outgoing=True))
async def anime_quote(event):
    await event.edit(
        f"🌸 **أنمي اقتباس**\n\n"
        f"_{random.choice(ANIME_QUOTES)}_\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}",
        parse_mode="md"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}waifu$", outgoing=True))
async def waifu_rate(event):
    score = random.randint(70, 100)
    traits = ["كيوت", "قوية", "ذكية", "مخلصة", "رائعة"]
    selected_traits = random.sample(traits, 3)
    await event.edit(
        f"🌸 **Waifu Rating**\n\n"
        f"⭐ التقييم: {score}/100\n"
        f"💫 الصفات: {', '.join(selected_traits)}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}husbando$", outgoing=True))
async def husbando_rate(event):
    score = random.randint(70, 100)
    traits = ["قوي", "وسيم", "ذكي", "شجاع", "مخلص"]
    selected_traits = random.sample(traits, 3)
    await event.edit(
        f"⚔️ **Husbando Rating**\n\n"
        f"⭐ التقييم: {score}/100\n"
        f"💫 الصفات: {', '.join(selected_traits)}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}character(?: |$)(.*)", outgoing=True))
async def anime_character(event):
    name = event.pattern_match.group(1).strip() or "شخصية عشوائية"
    roles = ["البطل", "الشرير", "الصديق المخلص", "الحكيم", "المحارب"]
    powers = ["السرعة الخارقة", "القوة الهائلة", "الذكاء الحاد", "السيطرة على العناصر", "القدرة على الشفاء"]
    role = random.choice(roles)
    power = random.choice(powers)
    level = random.randint(1, 100)
    await event.edit(
        f"🎭 **بطاقة شخصية أنمي**\n\n"
        f"👤 الاسم: **{name}**\n"
        f"🎯 الدور: {role}\n"
        f"⚡ القدرة: {power}\n"
        f"📊 المستوى: {level}/100\n"
        f"{'⭐' * (level // 20)}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}shipper(?: |$)(.*)", outgoing=True))
async def shipper(event):
    args = event.text.split(None, 2)
    if event.reply_to_msg_id:
        msg = await event.get_reply_message()
        name2 = msg.sender.first_name if msg.sender else "المجهول"
        me = await client.get_me()
        name1 = me.first_name
    elif len(args) >= 3:
        name1, name2 = args[1], args[2]
    else:
        return await event.edit("❌ `.shipper اسم1 اسم2` أو رد على شخص")
    score = random.randint(1, 100)
    hearts = ["💔", "❤️", "💕", "💞", "💘", "💝"]
    heart = hearts[score // 17]
    await event.edit(
        f"💕 **Shipper**\n\n"
        f"👫 {name1} + {name2}\n"
        f"{heart} التوافق: **{score}%**\n"
        f"{'❤️' * (score // 10)}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}rpg$", outgoing=True))
async def rpg_character(event):
    me = await client.get_me()
    classes = ["⚔️ محارب", "🏹 رامي سهام", "🔮 ساحر", "🗡️ خفي", "🛡️ حارس", "💊 شافي"]
    races = ["🧝 إلفي", "🧙 بشري", "🐲 تنين", "🧟 خفي", "⚡ صاعقة", "🌊 بحري"]
    char_class = random.choice(classes)
    race = random.choice(races)
    hp = random.randint(500, 9999)
    mp = random.randint(100, 5000)
    atk = random.randint(50, 999)
    def_ = random.randint(30, 800)
    spd = random.randint(10, 500)
    level = random.randint(1, 100)
    await event.edit(
        f"⚔️ **RPG Character**\n\n"
        f"👤 {me.first_name}\n"
        f"🎭 الفئة: {char_class}\n"
        f"🧬 العرق: {race}\n"
        f"📊 المستوى: Lv.{level}\n\n"
        f"❤️ HP: {hp}\n"
        f"💙 MP: {mp}\n"
        f"⚔️ ATK: {atk}\n"
        f"🛡️ DEF: {def_}\n"
        f"💨 SPD: {spd}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}powerscale(?: |$)(.*)", outgoing=True))
async def power_scale(event):
    name = event.pattern_match.group(1).strip() or "أنت"
    levels = [
        "⬛ مستوى عادي",
        "🟫 مستوى متوسط",
        "🟥 مستوى قوي",
        "🟧 مستوى خارق",
        "🟨 مستوى أسطوري",
        "🟩 مستوى كوني",
        "🟦 مستوى إلهي",
        "🟪 يتجاوز الوجود",
    ]
    level = random.choice(levels)
    power = random.randint(1000, 9999999)
    await event.edit(
        f"💥 **Power Scale**\n\n"
        f"👤 {name}\n"
        f"⚡ القوة: `{power:,}`\n"
        f"📊 المستوى: {level}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )
