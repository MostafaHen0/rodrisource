import asyncio
import subprocess
import sys
import os
import traceback
from io import StringIO
from telethon import events
from rodrigo.__main__ import client
from rodrigo.config import Config
from rodrigo.helpers import is_owner

PREFIX = Config.PREFIX

@client.on(events.NewMessage(pattern=rf"\{PREFIX}eval(?: |$)(.*)", outgoing=True))
async def evaluate(event):
    if not is_owner(event.sender_id):
        return
    code = event.pattern_match.group(1).strip()
    if event.reply_to_msg_id and not code:
        msg = await event.get_reply_message()
        code = msg.text
    if not code:
        return await event.edit("❌ الاستخدام: `.eval الكود`")
    await event.edit("⏳ جاري التنفيذ...")
    old_stdout = sys.stdout
    sys.stdout = output = StringIO()
    try:
        result = eval(compile(code, "<string>", "eval"), {
            "client": client, "event": event, "asyncio": asyncio,
            "__import__": __import__, "os": os
        })
        if asyncio.iscoroutine(result):
            result = await result
        sys.stdout = old_stdout
        out = output.getvalue()
        final = f"**Output:**\n{out or result}"
    except Exception:
        sys.stdout = old_stdout
        final = f"**Error:**\n{traceback.format_exc()}"
    await event.edit(
        f"🐍 **Eval**\n\n"
        f"**Code:**\n`{code}`\n\n"
        f"{final[:3000]}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}exec(?: |$)(.*)", outgoing=True))
async def execute(event):
    if not is_owner(event.sender_id):
        return
    code = event.pattern_match.group(1).strip()
    if event.reply_to_msg_id and not code:
        msg = await event.get_reply_message()
        code = msg.text
    if not code:
        return await event.edit("❌ الاستخدام: `.exec الكود`")
    await event.edit("⏳ جاري التنفيذ...")
    old_stdout = sys.stdout
    sys.stdout = output = StringIO()
    try:
        exec_globals = {
            "client": client, "event": event, "asyncio": asyncio,
            "__import__": __import__, "os": os
        }
        exec(code, exec_globals)
        sys.stdout = old_stdout
        out = output.getvalue()
        await event.edit(
            f"🐍 **Exec**\n\n"
            f"**Output:**\n{out or '(لا يوجد output)'}\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception:
        sys.stdout = old_stdout
        await event.edit(
            f"❌ **Error**\n\n`{traceback.format_exc()[:2000]}`\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}bash(?: |$)(.*)", outgoing=True))
async def bash(event):
    if not is_owner(event.sender_id):
        return
    cmd = event.pattern_match.group(1).strip()
    if not cmd:
        return await event.edit("❌ الاستخدام: `.bash الأمر`")
    await event.edit("⏳ جاري التنفيذ...")
    try:
        proc = await asyncio.create_subprocess_shell(
            cmd,
            stdout=asyncio.subprocess.PIPE,
            stderr=asyncio.subprocess.PIPE
        )
        stdout, stderr = await asyncio.wait_for(proc.communicate(), timeout=30)
        result = stdout.decode() or stderr.decode() or "(لا يوجد output)"
        await event.edit(
            f"💻 **Bash**\n\n"
            f"**Command:** `{cmd}`\n\n"
            f"**Output:**\n`{result[:3000]}`\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except asyncio.TimeoutError:
        await event.edit("❌ انتهت مهلة التنفيذ (30 ثانية)")
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}pip(?: |$)(.*)", outgoing=True))
async def pip_install(event):
    if not is_owner(event.sender_id):
        return
    package = event.pattern_match.group(1).strip()
    if not package:
        return await event.edit("❌ الاستخدام: `.pip اسم_الباكج`")
    await event.edit(f"⏳ جاري تثبيت `{package}`...")
    proc = await asyncio.create_subprocess_exec(
        sys.executable, "-m", "pip", "install", package,
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE
    )
    stdout, stderr = await proc.communicate()
    result = stdout.decode() or stderr.decode()
    if proc.returncode == 0:
        await event.edit(f"✅ **تم تثبيت `{package}`**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    else:
        await event.edit(f"❌ **فشل التثبيت:**\n`{result[:2000]}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}restart$", outgoing=True))
async def restart_bot(event):
    if not is_owner(event.sender_id):
        return
    await event.edit(f"🔄 **جاري إعادة التشغيل...**\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    os.execl(sys.executable, sys.executable, "-m", "rodrigo")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}update$", outgoing=True))
async def update_bot(event):
    if not is_owner(event.sender_id):
        return
    await event.edit("⏳ جاري التحديث...")
    proc = await asyncio.create_subprocess_shell(
        "git pull",
        stdout=asyncio.subprocess.PIPE,
        stderr=asyncio.subprocess.PIPE
    )
    stdout, stderr = await proc.communicate()
    result = stdout.decode() or stderr.decode()
    await event.edit(
        f"🔄 **Update**\n\n`{result}`\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}setvar(?: |$)(.*)", outgoing=True))
async def set_var(event):
    if not is_owner(event.sender_id):
        return
    args = event.pattern_match.group(1).strip().split(None, 1)
    if len(args) < 2:
        return await event.edit("❌ الاستخدام: `.setvar KEY VALUE`")
    key, value = args[0], args[1]
    from rodrigo.database import Database
    Database.set(f"var_{key}", value)
    await event.edit(f"✅ **تم تعيين:** `{key}` = `{value}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}getvar(?: |$)(.*)", outgoing=True))
async def get_var(event):
    if not is_owner(event.sender_id):
        return
    key = event.pattern_match.group(1).strip()
    if not key:
        return await event.edit("❌ الاستخدام: `.getvar KEY`")
    from rodrigo.database import Database
    value = Database.get(f"var_{key}")
    await event.edit(
        f"🔑 **{key}:** `{value or 'غير موجود'}`\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}delvar(?: |$)(.*)", outgoing=True))
async def del_var(event):
    if not is_owner(event.sender_id):
        return
    key = event.pattern_match.group(1).strip()
    from rodrigo.database import Database
    Database.delete(f"var_{key}")
    await event.edit(f"🗑️ **تم حذف:** `{key}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}vars$", outgoing=True))
async def list_vars(event):
    if not is_owner(event.sender_id):
        return
    from rodrigo.database import Database
    all_data = Database.get_all()
    vars_data = {k: v for k, v in all_data.items() if k.startswith("var_")}
    if not vars_data:
        return await event.edit(f"📭 مفيش متغيرات محفوظة\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    text = "🔑 **المتغيرات:**\n\n"
    for k, v in vars_data.items():
        text += f"• `{k.replace('var_', '')}` = `{v}`\n"
    text += f"\n🔥 **Rodrigo** | {Config.CHANNEL}"
    await event.edit(text)

@client.on(events.NewMessage(pattern=rf"\{PREFIX}debug$", outgoing=True))
async def debug_info(event):
    if not is_owner(event.sender_id):
        return
    import platform
    await event.edit(
        f"🐛 **Debug Info**\n\n"
        f"Python: `{sys.version}`\n"
        f"Platform: `{platform.platform()}`\n"
        f"CWD: `{os.getcwd()}`\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )
