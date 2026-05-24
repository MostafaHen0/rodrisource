import math
import random
from telethon import events
from rodrigo.__main__ import client
from rodrigo.config import Config

PREFIX = Config.PREFIX

@client.on(events.NewMessage(pattern=rf"\{PREFIX}sqrt(?: |$)(.*)", outgoing=True))
async def sqrt_calc(event):
    try:
        num = float(event.pattern_match.group(1).strip())
        result = math.sqrt(num)
        await event.edit(f"√ **الجذر التربيعي**\n\n√{num} = `{result:.6f}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}pow(?: |$)(.*)", outgoing=True))
async def power_calc(event):
    args = event.pattern_match.group(1).strip().split()
    if len(args) < 2:
        return await event.edit("❌ `.pow الرقم الأس`")
    try:
        base, exp = float(args[0]), float(args[1])
        result = math.pow(base, exp)
        await event.edit(f"🔢 **القوة**\n\n{base}^{exp} = `{result:.6f}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}log(?: |$)(.*)", outgoing=True))
async def log_calc(event):
    args = event.pattern_match.group(1).strip().split()
    try:
        num = float(args[0])
        base = float(args[1]) if len(args) > 1 else math.e
        if base == math.e:
            result = math.log(num)
            await event.edit(f"📊 **اللوغاريتم**\n\nln({num}) = `{result:.6f}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
        else:
            result = math.log(num, base)
            await event.edit(f"📊 **اللوغاريتم**\n\nlog_{base}({num}) = `{result:.6f}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}sin(?: |$)(.*)", outgoing=True))
async def sin_calc(event):
    try:
        angle = float(event.pattern_match.group(1).strip())
        result = math.sin(math.radians(angle))
        await event.edit(f"📐 sin({angle}°) = `{result:.6f}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}cos(?: |$)(.*)", outgoing=True))
async def cos_calc(event):
    try:
        angle = float(event.pattern_match.group(1).strip())
        result = math.cos(math.radians(angle))
        await event.edit(f"📐 cos({angle}°) = `{result:.6f}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}tan(?: |$)(.*)", outgoing=True))
async def tan_calc(event):
    try:
        angle = float(event.pattern_match.group(1).strip())
        result = math.tan(math.radians(angle))
        await event.edit(f"📐 tan({angle}°) = `{result:.6f}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}factorial(?: |$)(\d+)", outgoing=True))
async def factorial_calc(event):
    try:
        n = int(event.pattern_match.group(1))
        if n > 20:
            return await event.edit("❌ الحد الأقصى 20")
        result = math.factorial(n)
        await event.edit(f"📊 **المضروب**\n\n{n}! = `{result}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}gcd(?: |$)(.*)", outgoing=True))
async def gcd_calc(event):
    args = event.pattern_match.group(1).strip().split()
    if len(args) < 2:
        return await event.edit("❌ `.gcd رقم1 رقم2`")
    try:
        a, b = int(args[0]), int(args[1])
        result = math.gcd(a, b)
        await event.edit(f"🔢 **القاسم المشترك الأكبر**\n\nGCD({a}, {b}) = `{result}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}lcm(?: |$)(.*)", outgoing=True))
async def lcm_calc(event):
    args = event.pattern_match.group(1).strip().split()
    if len(args) < 2:
        return await event.edit("❌ `.lcm رقم1 رقم2`")
    try:
        a, b = int(args[0]), int(args[1])
        result = abs(a * b) // math.gcd(a, b)
        await event.edit(f"🔢 **المضاعف المشترك الأصغر**\n\nLCM({a}, {b}) = `{result}`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}prime(?: |$)(\d+)", outgoing=True))
async def is_prime(event):
    try:
        n = int(event.pattern_match.group(1))
        if n < 2:
            result = False
        else:
            result = all(n % i != 0 for i in range(2, int(math.sqrt(n)) + 1))
        status = "✅ أولي" if result else "❌ مش أولي"
        await event.edit(f"🔢 **هل {n} عدد أولي؟**\n\n{status}\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}primes(?: |$)(\d+)", outgoing=True))
async def list_primes(event):
    try:
        limit = int(event.pattern_match.group(1))
        if limit > 200:
            limit = 200
        primes = [n for n in range(2, limit + 1) if all(n % i != 0 for i in range(2, int(math.sqrt(n)) + 1))]
        await event.edit(
            f"🔢 **الأعداد الأولية حتى {limit}:**\n\n"
            f"`{', '.join(map(str, primes))}`\n\n"
            f"**العدد:** {len(primes)}\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}fibonacci(?: |$)(\d+)", outgoing=True))
async def fibonacci(event):
    try:
        n = int(event.pattern_match.group(1))
        if n > 30:
            n = 30
        fib = [0, 1]
        for i in range(2, n + 1):
            fib.append(fib[-1] + fib[-2])
        await event.edit(
            f"🌀 **فيبوناتشي ({n} عدد):**\n\n"
            f"`{', '.join(map(str, fib[:n+1]))}`\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}percent(?: |$)(.*)", outgoing=True))
async def percent_calc(event):
    args = event.pattern_match.group(1).strip().split()
    if len(args) < 2:
        return await event.edit("❌ `.percent النسبة الإجمالي`\nمثال: `.percent 20 500`")
    try:
        pct = float(args[0])
        total = float(args[1])
        result = (pct / 100) * total
        await event.edit(
            f"💯 **النسبة المئوية**\n\n"
            f"{pct}% من {total} = `{result:.2f}`\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}currency(?: |$)(.*)", outgoing=True))
async def currency_convert(event):
    args = event.pattern_match.group(1).strip().split()
    if len(args) < 3:
        return await event.edit("❌ `.currency المبلغ من إلى`\nمثال: `.currency 100 USD EGP`")
    try:
        amount = float(args[0])
        from_curr = args[1].upper()
        to_curr = args[2].upper()
        rates = {
            "USD": 1, "EGP": 48.9, "SAR": 3.75, "AED": 3.67,
            "EUR": 0.92, "GBP": 0.79, "KWD": 0.31, "QAR": 3.64,
            "JOD": 0.71, "BHD": 0.38, "MAD": 9.9, "TND": 3.1,
        }
        if from_curr not in rates or to_curr not in rates:
            return await event.edit(f"❌ العملة مش متاحة\n\nالعملات: {', '.join(rates.keys())}")
        result = amount * (rates[to_curr] / rates[from_curr])
        await event.edit(
            f"💱 **تحويل العملات**\n\n"
            f"{amount} {from_curr} = `{result:.2f}` {to_curr}\n\n"
            f"⚠️ الأسعار تقريبية\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}bmi(?: |$)(.*)", outgoing=True))
async def bmi_calc(event):
    args = event.pattern_match.group(1).strip().split()
    if len(args) < 2:
        return await event.edit("❌ `.bmi الوزن_كجم الطول_سم`")
    try:
        weight = float(args[0])
        height = float(args[1]) / 100
        bmi = weight / (height ** 2)
        if bmi < 18.5:
            status = "نحيف 🟡"
        elif bmi < 25:
            status = "طبيعي ✅"
        elif bmi < 30:
            status = "زيادة وزن 🟠"
        else:
            status = "سمنة 🔴"
        await event.edit(
            f"⚖️ **مؤشر كتلة الجسم (BMI)**\n\n"
            f"⚖️ الوزن: {weight} كجم\n"
            f"📏 الطول: {args[1]} سم\n"
            f"📊 BMI: `{bmi:.1f}`\n"
            f"🏥 الحالة: {status}\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}temp(?: |$)(.*)", outgoing=True))
async def temp_convert(event):
    args = event.pattern_match.group(1).strip().split()
    if len(args) < 2:
        return await event.edit("❌ `.temp الدرجة الوحدة`\nمثال: `.temp 100 C` (C/F/K)")
    try:
        val = float(args[0])
        unit = args[1].upper()
        if unit == "C":
            f = val * 9/5 + 32
            k = val + 273.15
            await event.edit(f"🌡️ {val}°C = `{f:.1f}°F` = `{k:.1f}K`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
        elif unit == "F":
            c = (val - 32) * 5/9
            k = c + 273.15
            await event.edit(f"🌡️ {val}°F = `{c:.1f}°C` = `{k:.1f}K`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
        elif unit == "K":
            c = val - 273.15
            f = c * 9/5 + 32
            await event.edit(f"🌡️ {val}K = `{c:.1f}°C` = `{f:.1f}°F`\n\n🔥 **Rodrigo** | {Config.CHANNEL}")
        else:
            await event.edit("❌ الوحدات: C (سيلسيوس), F (فهرنهايت), K (كلفن)")
    except Exception as e:
        await event.edit(f"❌ {e}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}distance(?: |$)(.*)", outgoing=True))
async def distance_convert(event):
    args = event.pattern_match.group(1).strip().split()
    if len(args) < 2:
        return await event.edit("❌ `.distance القيمة الوحدة`\nمثال: `.distance 5 km`")
    try:
        val = float(args[0])
        unit = args[1].lower()
        conversions = {
            "km": {"m": val * 1000, "mile": val * 0.621371, "ft": val * 3280.84},
            "m": {"km": val / 1000, "mile": val * 0.000621371, "ft": val * 3.28084},
            "mile": {"km": val * 1.60934, "m": val * 1609.34, "ft": val * 5280},
            "ft": {"m": val * 0.3048, "km": val * 0.0003048, "mile": val * 0.000189394},
        }
        if unit not in conversions:
            return await event.edit("❌ الوحدات: km, m, mile, ft")
        conv = conversions[unit]
        result = "\n".join(f"`{round(v, 4)} {k}`" for k, v in conv.items())
        await event.edit(
            f"📏 **تحويل المسافة**\n\n{val} {unit} =\n{result}\n\n"
            f"🔥 **Rodrigo** | {Config.CHANNEL}"
        )
    except Exception as e:
        await event.edit(f"❌ {e}")
