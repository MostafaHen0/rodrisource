import random
import asyncio
from telethon import events
from rodrigo.__main__ import client
from rodrigo.config import Config

PREFIX = Config.PREFIX

ACTIONS = {
    "slap": ["صفع", "🖐️"],
    "hug": ["عانق", "🤗"],
    "pat": ["ربت على", "👋"],
    "kiss": ["قبّل", "😘"],
    "poke": ["نكز", "👉"],
    "bite": ["عض", "😬"],
    "punch": ["لكم", "👊"],
    "shoot": ["صوّب على", "🔫"],
    "lick": ["لحس", "👅"],
    "cuddle": ["احتضن", "💞"],
    "wave": ["لوّح لـ", "👋"],
    "blush": ["خجل من", "😊"],
    "cry": ["بكى بسبب", "😢"],
    "laugh": ["ضحك على", "😂"],
    "dance": ["رقص مع", "💃"],
    "love": ["أحب", "❤️"],
    "angry": ["زعل من", "😡"],
}

for action, (verb, emoji) in ACTIONS.items():
    def make_handler(v, e):
        @client.on(events.NewMessage(pattern=rf"\{PREFIX}{action}(?: |$)(.*)", outgoing=True))
        async def handler(event, _v=v, _e=e):
            target = ""
            if event.reply_to_msg_id:
                msg = await event.get_reply_message()
                sender = msg.sender
                if sender:
                    target = f"[{sender.first_name or 'يوزر'}](tg://user?id={sender.id})"
            elif event.pattern_match.group(1):
                target = event.pattern_match.group(1)
            else:
                target = "الكل"
            me = await client.get_me()
            await event.edit(
                f"{_e} **{me.first_name}** {_v} **{target}**\n\n🔥 **Rodrigo** | {Config.CHANNEL}",
                parse_mode="md"
            )
    make_handler(verb, emoji)

@client.on(events.NewMessage(pattern=rf"\{PREFIX}dice$", outgoing=True))
async def dice(event):
    num = random.randint(1, 6)
    faces = ["1️⃣", "2️⃣", "3️⃣", "4️⃣", "5️⃣", "6️⃣"]
    await event.edit(f"🎲 النتيجة: **{faces[num-1]} ({num})**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}flip$", outgoing=True))
async def flip(event):
    result = random.choice(["👑 صورة (Heads)", "🔵 كتابة (Tails)"])
    await event.edit(f"🪙 {result}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}roll(?: |$)(\d*)", outgoing=True))
async def roll(event):
    sides = int(event.pattern_match.group(1) or 6)
    num = random.randint(1, sides)
    await event.edit(f"🎲 **{num}** من أصل **{sides}**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}rps(?: |$)(.*)", outgoing=True))
async def rps(event):
    choices = ["✊ حجر", "✋ ورقة", "✌️ مقص"]
    bot_choice = random.choice(choices)
    user_input = event.pattern_match.group(1).strip().lower()
    mapping = {"حجر": 0, "ورقة": 1, "مقص": 2, "rock": 0, "paper": 1, "scissors": 2}
    if user_input in mapping:
        user_choice = choices[mapping[user_input]]
        user_idx = mapping[user_input]
        bot_idx = choices.index(bot_choice)
        if user_idx == bot_idx:
            result = "🤝 تعادل!"
        elif (user_idx - bot_idx) % 3 == 1:
            result = "🏆 انت كسبت!"
        else:
            result = "😅 Rodrigo كسب!"
        await event.edit(
            f"🎮 **حجر ورقة مقص**\n\n"
            f"أنت: {user_choice}\n"
            f"Rodrigo: {bot_choice}\n\n"
            f"النتيجة: {result}\n\n🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    else:
        await event.edit(f"🤖 Rodrigo اختار: **{bot_choice}**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}magic8(?: |$)(.*)", outgoing=True))
async def magic8(event):
    answers = [
        "نعم بالتأكيد ✅", "بالطبع لأ ❌", "ربنا يسهل 🤲",
        "متأكد 100% ✅", "لأ لأ لأ ❌", "الأيام القادمة تقول أيوه ✅",
        "اسأل تاني كمان شوية 🤔", "شبه مستحيل ❌", "الإشارات مش واضحة 🌫️",
        "أيوه بكل تأكيد ✅", "لو ربنا شاء ✅", "ده مش في الأوراق ❌"
    ]
    question = event.pattern_match.group(1).strip()
    answer = random.choice(answers)
    await event.edit(
        f"🎱 **Magic 8 Ball**\n\n"
        f"❓ {question or 'سؤالك'}\n\n"
        f"💬 {answer}\n\n🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}fortune$", outgoing=True))
async def fortune(event):
    fortunes = [
        "النجاح قادم إليك قريباً ⭐",
        "اليوم هيكون يومك 🌟",
        "ابتسم، الدنيا مليانة خير 😊",
        "فرصة كبيرة في طريقها إليك 🎯",
        "الصبر مفتاح الفرج 🔑",
        "حظك عالي النهارده 🍀",
        "الطريق طويل لكن النهاية حلوة 🛤️",
        "ثق بنفسك، إنت قادر 💪",
        "مفاجأة حلوة في انتظارك 🎁",
        "الأفضل لسه جاي 🌈"
    ]
    await event.edit(f"🔮 **فألك:** {random.choice(fortunes)}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}wouldyourather(?: |$)(.*)", outgoing=True))
async def would_you_rather(event):
    questions = [
        ("تكون غني وزعلان", "تكون فقير وسعيد"),
        ("تطير في السما", "تتنفس تحت الميه"),
        ("تعيش في الماضي", "تعيش في المستقبل"),
        ("تكون مشهور", "تكون عبقري"),
        ("ما تاكلش تاني", "ما تنامش تاني"),
        ("تكون قوي جداً", "تكون ذكي جداً"),
    ]
    q = random.choice(questions)
    await event.edit(
        f"🤔 **Would You Rather?**\n\n"
        f"1️⃣ {q[0]}\n\n**أم**\n\n"
        f"2️⃣ {q[1]}\n\n🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}truth$", outgoing=True))
async def truth(event):
    truths = [
        "ايه أكتر حاجة بتخجل منها؟",
        "ايه أسوأ كذبة قلتها في حياتك؟",
        "مين أكتر حد بتكرهه في الجروب ده؟",
        "ايه أكتر حاجة بتخاف منها؟",
        "ايه أغرب حلم حلمته؟",
        "لو قدرت تغير حاجة في نفسك، ايه هي؟",
        "ايه أكتر شيء ندمت عليه؟",
    ]
    await event.edit(f"💬 **Truth:**\n\n{random.choice(truths)}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}dare$", outgoing=True))
async def dare(event):
    dares = [
        "قول على نفسك أجمل 3 حاجات",
        "ابعت رسالة حب لآخر شخص كلمته",
        "غير اسمك لـ 'Rodrigo Fan' لمدة ساعة",
        "اعمل صورة بروفايل عليها 'أنا أحسن واحد'",
        "ابعت صوت صاحي وانت بتقول 'أنا أحسن واحد'",
        "اكتب تغريدة بتمتدح Rodrigo userbot",
    ]
    await event.edit(f"🎯 **Dare:**\n\n{random.choice(dares)}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}random(?: |$)(.*)", outgoing=True))
async def random_choice(event):
    choices_text = event.pattern_match.group(1).strip()
    if not choices_text:
        return await event.edit("❌ الاستخدام: `.random خيار1 , خيار2 , خيار3`")
    choices = [c.strip() for c in choices_text.split(",")]
    if len(choices) < 2:
        return await event.edit("❌ لازم تكتب خيارين على الأقل مفصولين بفاصلة")
    chosen = random.choice(choices)
    await event.edit(f"🎲 **الاختيار العشوائي:**\n\n✅ {chosen}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}joke$", outgoing=True))
async def joke(event):
    jokes = [
        "ليه الفيل بيحمل شنطة؟ عشان مش عارف يشيل جزمة! 😂",
        "ايه اللي بيطير وعنده أسنان؟ طيارة بتضحك! 🤣",
        "واحد بيذاكر في الشمس قالوله ليه؟ قالهم عايز أعمل درجات حرارة مرتفعة! 😅",
        "ايه الفرق بين المعلمة والقطر؟ القطر بيقول بووو والمعلمة بتقول بووو كمان! 😂",
        "واحد رن الجرس قالوله مين؟ قالهم أنا. قالوا هو مش هنا وروح! 🤣",
    ]
    await event.edit(f"😂 **نكتة:**\n\n{random.choice(jokes)}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}quote$", outgoing=True))
async def quote(event):
    quotes = [
        "النجاح ليس نهائياً، والفشل ليس قاتلاً — شرشيل 💪",
        "الحياة ما تُعاش بالخوف — رودريغو 🔥",
        "من جد وجد، ومن زرع حصد 🌱",
        "المستحيل كلمة في قاموس الجبناء — نابليون 🦅",
        "اليوم صعب، الغد أصعب، بعد الغد شمس ☀️",
        "لا تنتظر الفرصة، اصنعها بنفسك 🔨",
        "الإرادة تصنع المعجزات 🌟",
    ]
    await event.edit(f"📜 **اقتباس:**\n\n_{random.choice(quotes)}_\n\n🔥 **Rodrigo** | {Config.CHANNEL}", parse_mode="md")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}shrug$", outgoing=True))
async def shrug(event):
    await event.edit("¯\\_(ツ)_/¯")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}tableflip$", outgoing=True))
async def tableflip(event):
    await event.edit("(╯°□°）╯︵ ┻━┻")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}unflip$", outgoing=True))
async def unflip(event):
    await event.edit("┬─┬ ノ( ゜-゜ノ)")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}disapprove$", outgoing=True))
async def disapprove(event):
    await event.edit("ಠ_ಠ")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}lenny$", outgoing=True))
async def lenny(event):
    await event.edit("( ͡° ͜ʖ ͡°)")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}spinner$", outgoing=True))
async def spinner(event):
    frames = ["🌑", "🌒", "🌓", "🌔", "🌕", "🌖", "🌗", "🌘"]
    msg = await event.edit(frames[0])
    for i in range(1, 16):
        await asyncio.sleep(0.3)
        await msg.edit(frames[i % len(frames)])
    await msg.edit("✅ كلو تمام! | 🔥 Rodrigo")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}rate(?: |$)(.*)", outgoing=True))
async def rate_something(event):
    thing = event.pattern_match.group(1).strip() or "نفسك"
    score = random.randint(1, 100)
    await event.edit(
        f"⭐ **التقييم**\n\n"
        f"🔍 {thing}\n"
        f"📊 **{score}/100**\n"
        f"{'🔥' * (score // 10)}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}iq(?: |$)(.*)", outgoing=True))
async def iq_test(event):
    if event.reply_to_msg_id:
        msg = await event.get_reply_message()
        name = (msg.sender.first_name if msg.sender else "المستخدم")
    else:
        me = await client.get_me()
        name = me.first_name
    iq = random.randint(50, 200)
    await event.edit(
        f"🧠 **اختبار الذكاء**\n\n"
        f"👤 {name}\n"
        f"🎯 IQ: **{iq}**\n"
        f"{'🔥' if iq > 150 else '😐' if iq > 100 else '💀'}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )
