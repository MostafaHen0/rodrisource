import random
from telethon import events
from rodrigo.__main__ import client
from rodrigo.config import Config

PREFIX = Config.PREFIX

FONTS = {
    "bold": "𝗮𝗯𝗰𝗱𝗲𝗳𝗴𝗵𝗶𝗷𝗸𝗹𝗺𝗻𝗼𝗽𝗾𝗿𝘀𝘁𝘂𝘃𝘄𝘅𝘆𝘇𝗔𝗕𝗖𝗗𝗘𝗙𝗚𝗛𝗜𝗝𝗞𝗟𝗠𝗡𝗢𝗣𝗤𝗥𝗦𝗧𝗨𝗩𝗪𝗫𝗬𝗭𝟬𝟭𝟮𝟯𝟰𝟱𝟲𝟳𝟴𝟵",
    "italic": "𝘢𝘣𝘤𝘥𝘦𝘧𝘨𝘩𝘪𝘫𝘬𝘭𝘮𝘯𝘰𝘱𝘲𝘳𝘴𝘵𝘶𝘷𝘸𝘹𝘺𝘻𝘈𝘉𝘊𝘋𝘌𝘍𝘎𝘏𝘐𝘑𝘒𝘓𝘔𝘕𝘖𝘗𝘘𝘙𝘚𝘛𝘜𝘝𝘞𝘟𝘠𝘡",
    "bolditalic": "𝙖𝙗𝙘𝙙𝙚𝙛𝙜𝙝𝙞𝙟𝙠𝙡𝙢𝙣𝙤𝙥𝙦𝙧𝙨𝙩𝙪𝙫𝙬𝙭𝙮𝙯𝘼𝘽𝘾𝘿𝙀𝙁𝙂𝙃𝙄𝙅𝙆𝙇𝙈𝙉𝙊𝙋𝙌𝙍𝙎𝙏𝙐𝙑𝙒𝙓𝙔𝙕",
    "mono": "𝚊𝚋𝚌𝚍𝚎𝚏𝚐𝚑𝚒𝚓𝚔𝚕𝚖𝚗𝚘𝚙𝚚𝚛𝚜𝚝𝚞𝚟𝚠𝚡𝚢𝚣𝙰𝙱𝙲𝙳𝙴𝙵𝙶𝙷𝙸𝙹𝙺𝙻𝙼𝙽𝙾𝙿𝚀𝚁𝚂𝚃𝚄𝚅𝚆𝚇𝚈𝚉",
    "double": "𝕒𝕓𝕔𝕕𝕖𝕗𝕘𝕙𝕚𝕛𝕜𝕝𝕞𝕟𝕠𝕡𝕢𝕣𝕤𝕥𝕦𝕧𝕨𝕩𝕪𝕫𝔸𝔹ℂ𝔻𝔼𝔽𝔾ℍ𝕀𝕁𝕂𝕃𝕄ℕ𝕆ℙℚℝ𝕊𝕋𝕌𝕍𝕎𝕏𝕐ℤ",
    "fraktur": "𝔞𝔟𝔠𝔡𝔢𝔣𝔤𝔥𝔦𝔧𝔨𝔩𝔪𝔫𝔬𝔭𝔮𝔯𝔰𝔱𝔲𝔳𝔴𝔵𝔶𝔷𝔄𝔅ℭ𝔇𝔈𝔉𝔊ℌℑ𝔍𝔎𝔏𝔐𝔑𝔒𝔓𝔔ℜ𝔖𝔗𝔘𝔙𝔚𝔛𝔜ℨ",
    "script": "𝒶𝒷𝒸𝒹𝑒𝒻𝑔𝒽𝒾𝒿𝓀𝓁𝓂𝓃𝑜𝓅𝓆𝓇𝓈𝓉𝓊𝓋𝓌𝓍𝓎𝓏𝒜𝐵𝒞𝒟𝐸𝐹𝒢𝐻𝐼𝒥𝒦𝐿𝑀𝒩𝒪𝒫𝒬𝑅𝒮𝒯𝒰𝒱𝒲𝒳𝒴𝒵",
    "boldscript": "𝓪𝓫𝓬𝓭𝓮𝓯𝓰𝓱𝓲𝓳𝓴𝓵𝓶𝓷𝓸𝓹𝓺𝓻𝓼𝓽𝓾𝓿𝔀𝔁𝔂𝔃𝓐𝓑𝓒𝓓𝓔𝓕𝓖𝓗𝓘𝓙𝓚𝓛𝓜𝓝𝓞𝓟𝓠𝓡𝓢𝓣𝓤𝓥𝓦𝓧𝓨𝓩",
    "small": "ᴀʙᴄᴅᴇꜰɢʜɪᴊᴋʟᴍɴᴏᴘqʀsᴛᴜᴠᴡxʏᴢᴀʙᴄᴅᴇꜰɢʜɪᴊᴋʟᴍɴᴏᴘqʀsᴛᴜᴠᴡxʏᴢ",
    "wide": "ａｂｃｄｅｆｇｈｉｊｋｌｍｎｏｐｑｒｓｔｕｖｗｘｙｚＡＢＣＤＥＦＧＨＩＪＫＬＭＮＯＰＱＲＳＴＵＶＷＸＹＺ",
}

NORMAL = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"

def convert_font(text, font_name):
    font = FONTS.get(font_name, "")
    if not font:
        return text
    result = ""
    for char in text:
        if char in NORMAL:
            idx = NORMAL.index(char)
            if idx < len(font):
                result += font[idx]
            else:
                result += char
        else:
            result += char
    return result

@client.on(events.NewMessage(pattern=rf"\{PREFIX}font(?: |$)(.*)", outgoing=True))
async def font_convert(event):
    args = event.pattern_match.group(1).strip().split(None, 1)
    if len(args) < 2:
        fonts_list = "\n".join(f"• `{f}`" for f in FONTS.keys())
        return await event.edit(
            f"✏️ **الخطوط المتاحة:**\n\n{fonts_list}\n\n"
            f"الاستخدام: `.font bold النص`\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    font_name, text = args[0].lower(), args[1]
    converted = convert_font(text, font_name)
    await event.edit(converted + f"\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}bold2(?: |$)(.*)", outgoing=True))
async def bold2(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.bold2 النص`")
    await event.edit(convert_font(text, "bold"))

@client.on(events.NewMessage(pattern=rf"\{PREFIX}italic2(?: |$)(.*)", outgoing=True))
async def italic2(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.italic2 النص`")
    await event.edit(convert_font(text, "italic"))

@client.on(events.NewMessage(pattern=rf"\{PREFIX}script(?: |$)(.*)", outgoing=True))
async def script_font(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.script النص`")
    await event.edit(convert_font(text, "boldscript"))

@client.on(events.NewMessage(pattern=rf"\{PREFIX}fraktur(?: |$)(.*)", outgoing=True))
async def fraktur_font(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.fraktur النص`")
    await event.edit(convert_font(text, "fraktur"))

@client.on(events.NewMessage(pattern=rf"\{PREFIX}double(?: |$)(.*)", outgoing=True))
async def double_font(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.double النص`")
    await event.edit(convert_font(text, "double"))

@client.on(events.NewMessage(pattern=rf"\{PREFIX}mono2(?: |$)(.*)", outgoing=True))
async def mono2_font(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.mono2 النص`")
    await event.edit(convert_font(text, "mono"))

@client.on(events.NewMessage(pattern=rf"\{PREFIX}wide(?: |$)(.*)", outgoing=True))
async def wide_font(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.wide النص`")
    await event.edit(convert_font(text, "wide"))

@client.on(events.NewMessage(pattern=rf"\{PREFIX}small2(?: |$)(.*)", outgoing=True))
async def small2_font(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.small2 النص`")
    await event.edit(convert_font(text, "small"))

@client.on(events.NewMessage(pattern=rf"\{PREFIX}allfonts(?: |$)(.*)", outgoing=True))
async def all_fonts(event):
    text = event.pattern_match.group(1).strip() or "Rodrigo"
    result = f"🔤 **كل الخطوط لـ:** `{text}`\n\n"
    for name, _ in FONTS.items():
        converted = convert_font(text, name)
        result += f"**{name}:** {converted}\n"
    result += f"\n🔥 **Rodrigo** | {Config.CHANNEL}"
    await event.edit(result)

@client.on(events.NewMessage(pattern=rf"\{PREFIX}box(?: |$)(.*)", outgoing=True))
async def box_text(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.box النص`")
    lines = text.split('\n')
    width = max(len(line) for line in lines) + 2
    top = "╔" + "═" * width + "╗"
    bottom = "╚" + "═" * width + "╝"
    middle = "\n".join("║ " + line.ljust(width - 1) + "║" for line in lines)
    await event.edit(f"```\n{top}\n{middle}\n{bottom}\n```")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}shadow(?: |$)(.*)", outgoing=True))
async def shadow_text(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.shadow النص`")
    shadow = "░" * len(text)
    await event.edit(f"{text}\n{shadow}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}marquee(?: |$)(.*)", outgoing=True))
async def marquee_text(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.marquee النص`")
    await event.edit(f"『 {text} 』\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}fancy(?: |$)(.*)", outgoing=True))
async def fancy_text(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.fancy النص`")
    styles = ["bold", "boldscript", "fraktur", "double", "mono"]
    style = random.choice(styles)
    await event.edit(convert_font(text, style))

@client.on(events.NewMessage(pattern=rf"\{PREFIX}fill(?: |$)(.*)", outgoing=True))
async def fill_text(event):
    args = event.pattern_match.group(1).strip().split(None, 1)
    if len(args) < 2:
        return await event.edit("❌ `.fill الحرف النص`")
    char, text = args[0], args[1]
    filled = char.join(text)
    await event.edit(filled + f"\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}repeat(?: |$)(.*)", outgoing=True))
async def repeat_text(event):
    args = event.pattern_match.group(1).strip().split(None, 1)
    if len(args) < 2:
        return await event.edit("❌ `.repeat 3 النص`")
    try:
        times = int(args[0])
        text = args[1]
    except:
        return await event.edit("❌ `.repeat رقم النص`")
    if times > 20:
        times = 20
    await event.edit((text + "\n") * times)

@client.on(events.NewMessage(pattern=rf"\{PREFIX}clap(?: |$)(.*)", outgoing=True))
async def clap_text(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.clap النص`")
    words = text.split()
    await event.edit(" 👏 ".join(words) + " 👏")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}fire(?: |$)(.*)", outgoing=True))
async def fire_text(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.fire النص`")
    await event.edit(f"🔥 {text} 🔥")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}rainbow(?: |$)(.*)", outgoing=True))
async def rainbow_text(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.rainbow النص`")
    colors = ["🔴", "🟠", "🟡", "🟢", "🔵", "🟣"]
    result = "".join(colors[i % len(colors)] + c for i, c in enumerate(text))
    await event.edit(result + f"\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}encrypt(?: |$)(.*)", outgoing=True))
async def simple_encrypt(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.encrypt النص`")
    import base64
    encrypted = base64.b64encode(text.encode()).decode()
    await event.edit(
        f"🔐 **مشفر:**\n\n`{encrypted}`\n\n"
        f"🔓 لفكه: `.decrypt {encrypted}`\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}decrypt(?: |$)(.*)", outgoing=True))
async def simple_decrypt(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.decrypt النص المشفر`")
    try:
        import base64
        decrypted = base64.b64decode(text.encode()).decode()
        await event.edit(
            f"🔓 **مفكوك:**\n\n{decrypted}\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except:
        await event.edit("❌ النص مش مشفر صح")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}underline(?: |$)(.*)", outgoing=True))
async def underline_text(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.underline النص`")
    await event.edit(f"__{text}__", parse_mode="md")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}strike(?: |$)(.*)", outgoing=True))
async def strike_text(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.strike النص`")
    await event.edit(f"~~{text}~~", parse_mode="md")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}mix(?: |$)(.*)", outgoing=True))
async def mix_case(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.mix النص`")
    mixed = "".join(
        c.upper() if random.random() > 0.5 else c.lower()
        for c in text
    )
    await event.edit(mixed)

@client.on(events.NewMessage(pattern=rf"\{PREFIX}backwards(?: |$)(.*)", outgoing=True))
async def backwards_words(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.backwards النص`")
    words = text.split()
    await event.edit(" ".join(w[::-1] for w in words))

@client.on(events.NewMessage(pattern=rf"\{PREFIX}mirror(?: |$)(.*)", outgoing=True))
async def mirror_text(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.mirror النص`")
    await event.edit(f"{text} | {text[::-1]}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}glitch(?: |$)(.*)", outgoing=True))
async def glitch_text(event):
    text = event.pattern_match.group(1).strip()
    if not text:
        return await event.edit("❌ `.glitch النص`")
    glitch_chars = list("̴̵̶̷̸̡̢̧̨͘͜͟͝͞͠͡")
    result = ""
    for char in text:
        result += char
        if random.random() > 0.5:
            result += random.choice(glitch_chars)
    await event.edit(result + f"\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
