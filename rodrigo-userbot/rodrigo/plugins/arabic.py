import random
from telethon import events
from rodrigo.__main__ import client
from rodrigo.config import Config

PREFIX = Config.PREFIX

@client.on(events.NewMessage(pattern=rf"\{PREFIX}شعر$", outgoing=True))
async def arabic_poetry(event):
    poems = [
        "أنا من يعشق الغالي\nومن لا يبيع كرامتي\nروحي لله والباقي\nلمن يستحق مودتي 🌹",
        "الصمت أحياناً كلام\nوالكلام أحياناً جراح\nفاختر كلامك بحكمة\nلأن الجراح ما تُداح 💔",
        "يا من تعبت من الدنيا\nوأنت لسه في الطريق\nاصبر فالفرج قريب\nوربنا معك رفيق 🤲",
        "الأيام دوّارة\nوالوقت ما يرحم حدّ\nإلا من عمل خير\nفذكراه فينا تجدد ✨",
        "في الصعب تعرف مين صاحبك\nوفي الفرح تعرف مين حاسدك\nخود الأمور ببساطة\nوما تخليش أحد يحبطك 🔥",
    ]
    await event.edit(random.choice(poems) + f"\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}حكمة$", outgoing=True))
async def arabic_wisdom(event):
    wisdoms = [
        "🌟 العاقل من يتعلم من أخطاء غيره قبل أخطاء نفسه",
        "💎 لا تحكم على أحد قبل أن تمشي ميلاً في حذائه",
        "🌊 الصبر مفتاح الفرج، وبعد العسر يسر",
        "🔥 قيمة الإنسان بما يعطي لا بما يأخذ",
        "⭐ الكلمة الطيبة صدقة، وأثرها في القلب عظيم",
        "🌹 خير الناس أنفعهم للناس",
        "💫 لا تحزن إن الله معنا",
        "🦅 الهمة العالية لا تقف عند العقبات",
        "🌙 كل شيء بوقته حلو، فلا تستعجل",
        "💪 من جد وجد، ومن زرع حصد",
    ]
    await event.edit(random.choice(wisdoms) + f"\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}دعاء$", outgoing=True))
async def dua(event):
    duas = [
        "🤲 اللهم اجعل عملنا صالحاً ولك خالصاً ولا تجعل لأحد فيه شيئاً",
        "🤲 اللهم يسّر ولا تعسّر، وتمّم بالخير",
        "🤲 اللهم أصلح لنا ديننا الذي هو عصمة أمرنا",
        "🤲 اللهم اغفر لنا ذنوبنا وإسرافنا في أمرنا",
        "🤲 اللهم آت نفوسنا تقواها وزكّها أنت خير من زكاها",
        "🤲 ربنا آتنا في الدنيا حسنة وفي الآخرة حسنة وقنا عذاب النار",
        "🤲 اللهم إنك عفو تحب العفو فاعفُ عنا",
        "🤲 اللهم لا تجعل الدنيا أكبر همنا ولا مبلغ علمنا",
    ]
    await event.edit(random.choice(duas) + f"\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}صباح$", outgoing=True))
async def good_morning(event):
    msgs = [
        "🌅 صباح الخير والبركة\nصباح العز والنجاح\nصباح كل الأماني الحلوة\nعليك وعلى أحبابك 🌹",
        "☀️ صباحك نور وسرور\nوكل يومك يكون خير\nربنا يسعدك ويوفقك\nويرزقك من حيث ما تدري 💛",
        "🌸 صباح الياسمين والورد\nصباح الأمل والجد\nيوم جديد ورزق جديد\nوربنا الكريم يعدد 🤲",
    ]
    await event.edit(random.choice(msgs) + f"\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}مساء$", outgoing=True))
async def good_evening(event):
    msgs = [
        "🌙 مساء الخير والنور\nمساء العز والسرور\nمساء كل الأحلام الحلوة\nعليك ياقمر الحضور ✨",
        "🌆 مساؤك ورد وياسمين\nومساؤك عز ويقين\nوكل ليلة وانت بخير\nيا من قلبه أمين 💙",
        "🌟 مساء النور يا غالي\nيومك تعب وانت عالي\nاستنى الغد بأمل\nربنا يجيب كل أمالي 🌹",
    ]
    await event.edit(random.choice(msgs) + f"\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}مضحك$", outgoing=True))
async def arabic_joke(event):
    jokes = [
        "😂 واحد صحيح لامبة محتاجة تتبدل\nإمبارح كنت بكلم حد في الضلمة\nقالي معليش أنا في الضلمة برضو\n😅 يبقى إنتو بقى اللي محتاجين تتبدلوا!",
        "🤣 واحد جه عند الدكتور قاله:\n- دكتور أنا بضحك في الجنازات وباعيط في الأفراح\nقاله الدكتور: أنت عندك حاجة اسمها ضمير!",
        "😂 واحد سأل صاحبه:\n- إيه رأيك في الحياة؟\nقاله: الحياة زي الدولاب!\nقاله: ليه؟\nقاله: عمري ما فهمت فيها حاجة!",
        "🤣 واحد صحى الصبح لاقي نفسه مش لاقي قهوة\nقرر يشوف الجانب الإيجابي\nقال الحمد لله على الأقل أنا صاحي! 😅",
    ]
    await event.edit(random.choice(jokes) + f"\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}تحفيز$", outgoing=True))
async def arabic_motivation(event):
    msgs = [
        "💪 لا تستسلم!\nأنت أقوى مما تتخيل\nكل يوم هو فرصة جديدة\nللبداية من جديد 🔥",
        "⭐ العظماء لم يصلوا للقمة\nبسهولة ويسر\nلكنهم تحملوا وصبروا\nوآمنوا بأنفسهم 💫",
        "🌟 إذا كان حلمك كبيراً\nفخطتك لازم تكون أكبر\nوعزمك يكون أكبر منهم\nواستمر ولا تفكر 🚀",
        "🔥 أنت مش بحاجة لموافقة أحد\nعشان تبقى ناجح\nكل اللي بتحتاجه هو ربنا\nوإرادتك وعزيمتك 💪",
        "✨ صعّب على نفسك دلوقتي\nعشان السهل يجي بعدين\nوكل ليلة صعبة بتعدي\nوبعدها صبح وطمنين 🌅",
    ]
    await event.edit(random.choice(msgs) + f"\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}عقد$", outgoing=True))
async def arabic_nostalgia(event):
    nostalgias = [
        "😢 زمان كنا نصحى بكير\nونلعب في الشارع بلا قلق\nونرجع البيت لما الضلمة تيجي\nوأهلنا كانوا مبسوطين...",
        "🌹 أيام الطفولة مش بترجع\nلما كانت كل مشكلتنا\nإننا نوزع العبّ عادل\nومين هياخد الدور",
        "💫 زمان الصداقة كانت حقيقية\nمش رسايل وإيموجي\nكنا نقضي اليوم كله مع بعض\nومش بنحتاج تليفون",
    ]
    await event.edit(random.choice(nostalgias) + f"\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}ليلة$", outgoing=True))
async def good_night(event):
    msgs = [
        "🌙 تصبح على خير يا غالي\nونومك يكون هنيّ\nأحلامك وردية وجميلة\nوصباحك يكون نقيّ ✨",
        "⭐ ليلتك هادية وحلوة\nوأحلامك أجمل من الواقع\nونومك يريّح روحك\nوتصحى على فرح طالع 🌸",
        "🌃 تصبحوا على خير ونور\nومين نام هنيء وسرور\nومين صحيان ربنا معاه\nوكل الأمور بخير وحبور 🤲",
    ]
    await event.edit(random.choice(msgs) + f"\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}محبة$", outgoing=True))
async def love_msg(event):
    msgs = [
        "❤️ الحب مش بس كلام\nالحب فعل واهتمام\nوجود في وقت الضيق\nومش بس في الأيام",
        "🌹 أجمل شيء في الدنيا\nإنك تلاقي حد يحبك صح\nمش لأنك كامل\nلكن لأنك إنت",
        "💞 قلبي عنده لغة واحدة\nبيحب بصدق وإخلاص\nومين يلاقيه بيعرف\nإن الحب ده مش بيخلّص",
    ]
    await event.edit(random.choice(msgs) + f"\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}وداع$", outgoing=True))
async def farewell_msg(event):
    msgs = [
        "👋 مع السلامة يا غالي\nربنا يحفظك ويرعاك\nوكل ما تغيب عن عيني\nقلبي بيفتكرك ويسعاك 🌹",
        "✨ إلى اللقاء يا صديقي\nمع السلامة والسعادة\nدايماً تكون بخير\nوحياتك فيها زيادة 💫",
    ]
    await event.edit(random.choice(msgs) + f"\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
