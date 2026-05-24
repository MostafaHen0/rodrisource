import asyncio
from datetime import datetime, timedelta
from telethon import events
from rodrigo.__main__ import client
from rodrigo.config import Config
from rodrigo.helpers import is_owner

PREFIX = Config.PREFIX

active_reminders = {}

@client.on(events.NewMessage(pattern=rf"\{PREFIX}remind(?: |$)(.*)", outgoing=True))
async def set_reminder(event):
    args = event.pattern_match.group(1).strip().split(None, 1)
    if len(args) < 2:
        return await event.edit(
            "❌ الاستخدام: `.remind 10m النص`\n\n"
            "**الوحدات:**\n"
            "• `s` - ثواني\n"
            "• `m` - دقائق\n"
            "• `h` - ساعات\n"
            "• `d` - أيام"
        )
    time_str = args[0]
    text = args[1]
    unit = time_str[-1].lower()
    try:
        amount = int(time_str[:-1])
    except ValueError:
        return await event.edit("❌ صيغة الوقت غلط. مثال: `10m`، `2h`، `30s`")
    multiplier = {'s': 1, 'm': 60, 'h': 3600, 'd': 86400}.get(unit, 60)
    delay = amount * multiplier
    reminder_time = datetime.now() + timedelta(seconds=delay)
    await event.edit(
        f"⏰ **تم تعيين التذكير**\n\n"
        f"📝 الرسالة: {text}\n"
        f"🕐 الوقت: `{time_str}`\n"
        f"📅 في: `{reminder_time.strftime('%H:%M:%S')}`\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )
    async def remind():
        await asyncio.sleep(delay)
        await client.send_message(
            event.chat_id,
            f"⏰ **تذكير!**\n\n{text}\n\n🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    asyncio.create_task(remind())

@client.on(events.NewMessage(pattern=rf"\{PREFIX}timer(?: |$)(.*)", outgoing=True))
async def timer(event):
    time_str = event.pattern_match.group(1).strip()
    if not time_str:
        return await event.edit("❌ الاستخدام: `.timer 10m`")
    unit = time_str[-1].lower()
    try:
        amount = int(time_str[:-1])
    except ValueError:
        return await event.edit("❌ صيغة خاطئة")
    multiplier = {'s': 1, 'm': 60, 'h': 3600}.get(unit, 60)
    total = amount * multiplier
    msg = await event.edit(f"⏱️ التايمر: **{time_str}** بدأ!")
    remaining = total
    while remaining > 0:
        await asyncio.sleep(min(10, remaining))
        remaining -= 10
        mins, secs = divmod(max(0, remaining), 60)
        try:
            await msg.edit(
                f"⏱️ **التايمر**\n\n"
                f"⏳ المتبقي: `{mins:02d}:{secs:02d}`\n\n"
                f"🔥 **Rodrigo** | {Config.CHANNEL}"
            )
        except:
            pass
    await msg.edit(
        f"✅ **انتهى التايمر!** ({time_str})\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}countdown(?: |$)(\d+)", outgoing=True))
async def countdown(event):
    count = int(event.pattern_match.group(1))
    if count > 30:
        count = 30
    msg = await event.edit(f"⏳ **{count}**")
    for i in range(count - 1, -1, -1):
        await asyncio.sleep(1)
        try:
            if i == 0:
                await msg.edit("🚀 **اِنطلق!**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
            else:
                await msg.edit(f"⏳ **{i}**")
        except:
            pass

@client.on(events.NewMessage(pattern=rf"\{PREFIX}slowmode(?: |$)(\d+)", outgoing=True))
async def set_slowmode(event):
    seconds = int(event.pattern_match.group(1))
    try:
        from telethon.tl.functions.channels import ToggleSlowModeRequest
        await client(ToggleSlowModeRequest(event.chat_id, seconds))
        await event.edit(
            f"🐌 **تم تعيين السلو مود:** `{seconds} ثانية`\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}at(?: |$)(.*)", outgoing=True))
async def schedule_at(event):
    args = event.pattern_match.group(1).strip().split(None, 1)
    if len(args) < 2:
        return await event.edit(
            "❌ الاستخدام: `.at HH:MM الرسالة`\n"
            "مثال: `.at 15:30 وقت الصلاة!`"
        )
    time_str = args[0]
    text = args[1]
    try:
        target = datetime.strptime(time_str, "%H:%M").replace(
            year=datetime.now().year,
            month=datetime.now().month,
            day=datetime.now().day
        )
        if target < datetime.now():
            target += timedelta(days=1)
        delay = (target - datetime.now()).total_seconds()
    except ValueError:
        return await event.edit("❌ الصيغة غلط. استخدم HH:MM مثلاً `15:30`")
    await event.edit(
        f"📅 **تم الجدولة**\n\n"
        f"📝 الرسالة: {text}\n"
        f"🕐 في: `{time_str}`\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )
    async def send_at():
        await asyncio.sleep(delay)
        await client.send_message(
            event.chat_id,
            f"📅 **رسالة مجدولة**\n\n{text}\n\n🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    asyncio.create_task(send_at())

@client.on(events.NewMessage(pattern=rf"\{PREFIX}delay(?: |$)(.*)", outgoing=True))
async def delay_message(event):
    args = event.pattern_match.group(1).strip().split(None, 1)
    if len(args) < 2:
        return await event.edit("❌ الاستخدام: `.delay 5 الرسالة`")
    try:
        secs = int(args[0])
        text = args[1]
    except:
        return await event.edit("❌ صيغة خاطئة")
    await event.delete()
    await asyncio.sleep(secs)
    await client.send_message(event.chat_id, text)
