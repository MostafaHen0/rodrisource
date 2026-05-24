import random
import asyncio
from telethon import events
from rodrigo.__main__ import client
from rodrigo.config import Config

PREFIX = Config.PREFIX

@client.on(events.NewMessage(pattern=rf"\{PREFIX}slots$", outgoing=True))
async def slots(event):
    symbols = ["🍎", "🍊", "🍋", "🍇", "🍓", "🔔", "⭐", "💎", "7️⃣"]
    await event.edit("🎰 **يلا نلعب...**")
    await asyncio.sleep(1)
    r1, r2, r3 = [random.choice(symbols) for _ in range(3)]
    if r1 == r2 == r3:
        result = "🎉 جاكبوت! كسبت!"
    elif r1 == r2 or r2 == r3 or r1 == r3:
        result = "✅ نص ربحة!"
    else:
        result = "😢 خسرت!"
    await event.edit(
        f"🎰 **سلوتس**\n\n"
        f"┌─────────────┐\n"
        f"│ {r1} │ {r2} │ {r3} │\n"
        f"└─────────────┘\n\n"
        f"{result}\n\n🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}roulette$", outgoing=True))
async def roulette(event):
    numbers = list(range(0, 37))
    colors = {0: "🟢"}
    for i in range(1, 37):
        colors[i] = "🔴" if i % 2 == 0 else "⚫"
    num = random.choice(numbers)
    color = colors[num]
    await event.edit(
        f"🎡 **الروليت**\n\n"
        f"🔢 الرقم: **{num}**\n"
        f"🎨 اللون: {color}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}quiz$", outgoing=True))
async def quiz(event):
    questions = [
        {"q": "ما عاصمة مصر؟", "a": "القاهرة", "opts": ["القاهرة", "الإسكندرية", "أسوان", "الجيزة"]},
        {"q": "كم يوم في الأسبوع؟", "a": "7", "opts": ["5", "6", "7", "8"]},
        {"q": "ما أكبر كوكب في المجموعة الشمسية؟", "a": "المشتري", "opts": ["المريخ", "زحل", "المشتري", "الأرض"]},
        {"q": "من اخترع التليفون؟", "a": "ألكساندر غراهام بيل", "opts": ["إديسون", "ألكساندر غراهام بيل", "نيوتن", "أينشتاين"]},
        {"q": "كم عدد أضلاع المثلث؟", "a": "3", "opts": ["2", "3", "4", "5"]},
    ]
    q = random.choice(questions)
    random.shuffle(q["opts"])
    opts_text = "\n".join(f"{chr(65+i)}. {opt}" for i, opt in enumerate(q["opts"]))
    await event.edit(
        f"🧠 **كويز**\n\n"
        f"❓ {q['q']}\n\n"
        f"{opts_text}\n\n"
        f"||✅ الإجابة: {q['a']}||\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}riddle$", outgoing=True))
async def riddle(event):
    riddles = [
        {"q": "أنا عندي أسنان لكن مش بكل. مين أنا؟", "a": "المشط"},
        {"q": "أنا بتكلم بدون فم وببكي بدون عيون. مين أنا؟", "a": "السحابة"},
        {"q": "أنا خفيف جداً لكن أقوى إنسان في الدنيا مش قادر يمسكني لفترة طويلة. مين أنا؟", "a": "النفس"},
        {"q": "بتاكلني وبشربني لكن مش هتعيش من غيري. مين أنا؟", "a": "الماء"},
        {"q": "كلما كبرت كلما صغرت. مين أنا؟", "a": "الشمعة"},
    ]
    r = random.choice(riddles)
    await event.edit(
        f"🤔 **اللغز**\n\n"
        f"❓ {r['q']}\n\n"
        f"||💡 الإجابة: {r['a']}||\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}guess(?: |$)(\d*)", outgoing=True))
async def guess_game(event):
    secret = random.randint(1, 10)
    await event.edit(
        f"🎯 **خمن الرقم**\n\n"
        f"اخترت رقماً من 1 إلى 10\n"
        f"||السر: {secret}||\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}trivia$", outgoing=True))
async def trivia(event):
    questions = [
        {"q": "كم سنة في العقد؟", "a": "10"},
        {"q": "كم متر في الكيلومتر؟", "a": "1000"},
        {"q": "ما أسرع حيوان على الأرض؟", "a": "الفهد"},
        {"q": "ما أطول نهر في العالم؟", "a": "نهر النيل"},
        {"q": "كم رجل في فريق كرة القدم؟", "a": "11"},
    ]
    q = random.choice(questions)
    await event.edit(
        f"🧩 **تريفيا**\n\n"
        f"❓ {q['q']}\n\n"
        f"||✅ الإجابة: {q['a']}||\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}roll(?: |$)(\d*)", outgoing=True))
async def roll_dice(event):
    sides = int(event.pattern_match.group(1) or 6)
    if sides < 2:
        sides = 6
    result = random.randint(1, sides)
    await event.edit(
        f"🎲 **نرد {sides} وجه**\n\n"
        f"النتيجة: **{result}**\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}number$", outgoing=True))
async def random_number(event):
    num = random.randint(1, 1000)
    await event.edit(
        f"🔢 **رقم عشوائي:** `{num}`\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}choose(?: |$)(.*)", outgoing=True))
async def choose(event):
    opts_text = event.pattern_match.group(1).strip()
    if not opts_text:
        return await event.edit("❌ الاستخدام: `.choose خيار1 | خيار2 | خيار3`")
    opts = [o.strip() for o in opts_text.split("|")]
    chosen = random.choice(opts)
    await event.edit(
        f"🎯 **اخترت:**\n\n✅ **{chosen}**\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}battle(?: |$)(.*)", outgoing=True))
async def battle(event):
    if event.reply_to_msg_id:
        msg = await event.get_reply_message()
        opponent = msg.sender.first_name if msg.sender else "الخصم"
    else:
        opponent = event.pattern_match.group(1).strip() or "الخصم"
    me = await client.get_me()
    attacker = me.first_name
    moves = ["⚔️ هجوم", "🛡️ دفاع", "🔥 هجوم ناري", "❄️ هجوم ثلجي", "⚡ هجوم كهربائي"]
    dmg = random.randint(10, 100)
    winner = random.choice([attacker, opponent])
    await event.edit(
        f"⚔️ **معركة!**\n\n"
        f"🔴 {attacker} vs 🔵 {opponent}\n\n"
        f"💥 الضربة: {random.choice(moves)} ({dmg} ضرر)\n\n"
        f"🏆 **الفائز: {winner}!**\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}emoji$", outgoing=True))
async def random_emoji(event):
    emojis = ["😀","😂","🤣","😊","😍","🥰","😎","🤩","🥳","😜","🤪","🤓","😏",
               "🤗","🥺","😢","😭","😡","🤬","😤","🤯","😱","😨","😰","😥"]
    chosen = random.choices(emojis, k=5)
    await event.edit(f"🎲 {''.join(chosen)}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
