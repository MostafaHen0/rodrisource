import random
import asyncio
from telethon import events
from rodrigo.__main__ import client
from rodrigo.config import Config

PREFIX = Config.PREFIX

CRYPTO_PRICES = {
    "BTC": {"name": "Bitcoin", "emoji": "₿", "base": 67000},
    "ETH": {"name": "Ethereum", "emoji": "⟠", "base": 3200},
    "BNB": {"name": "BNB", "emoji": "🔶", "base": 580},
    "SOL": {"name": "Solana", "emoji": "◎", "base": 170},
    "XRP": {"name": "Ripple", "emoji": "✕", "base": 0.58},
    "ADA": {"name": "Cardano", "emoji": "₳", "base": 0.45},
    "DOGE": {"name": "Dogecoin", "emoji": "Ð", "base": 0.15},
    "DOT": {"name": "Polkadot", "emoji": "●", "base": 7.2},
    "AVAX": {"name": "Avalanche", "emoji": "🔺", "base": 35},
    "LINK": {"name": "Chainlink", "emoji": "⬡", "base": 14},
    "MATIC": {"name": "Polygon", "emoji": "♦", "base": 0.85},
    "TON": {"name": "TON Coin", "emoji": "💎", "base": 6.5},
    "SHIB": {"name": "Shiba Inu", "emoji": "🐕", "base": 0.000024},
    "TRX": {"name": "TRON", "emoji": "🔴", "base": 0.12},
    "LTC": {"name": "Litecoin", "emoji": "Ł", "base": 83},
}

def get_simulated_price(base):
    change_pct = random.uniform(-5, 5) / 100
    return base * (1 + change_pct)

@client.on(events.NewMessage(pattern=rf"\{PREFIX}crypto(?: |$)(.*)", outgoing=True))
async def crypto_price(event):
    symbol = event.pattern_match.group(1).strip().upper()
    if not symbol:
        lines = []
        for sym, data in list(CRYPTO_PRICES.items())[:8]:
            price = get_simulated_price(data["base"])
            change = random.uniform(-5, 5)
            arrow = "📈" if change > 0 else "📉"
            lines.append(f"{data['emoji']} **{sym}**: ${price:,.2f} {arrow} {change:+.2f}%")
        await event.edit(
            f"💰 **أسعار العملات الرقمية**\n\n"
            + "\n".join(lines)
            + f"\n\n⚠️ الأسعار تقريبية\n🔥 **Rodrigo** | {Config.CHANNEL}"
        )
        return
    if symbol not in CRYPTO_PRICES:
        return await event.edit(f"❌ العملة `{symbol}` مش موجودة")
    data = CRYPTO_PRICES[symbol]
    price = get_simulated_price(data["base"])
    change = random.uniform(-8, 8)
    vol = random.uniform(1, 50) * 1e9
    mcap = price * random.uniform(1e9, 1e12)
    arrow = "📈" if change > 0 else "📉"
    await event.edit(
        f"💰 **{data['name']} ({symbol})**\n\n"
        f"{data['emoji']} السعر: **${price:,.4f}**\n"
        f"{arrow} التغيير 24h: **{change:+.2f}%**\n"
        f"📊 حجم التداول: ${vol/1e9:.1f}B\n"
        f"💎 القيمة السوقية: ${mcap/1e9:.1f}B\n\n"
        f"⚠️ الأسعار تقريبية وليست حقيقية\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}btc$", outgoing=True))
async def btc_price(event):
    price = get_simulated_price(67000)
    change = random.uniform(-8, 8)
    arrow = "📈" if change > 0 else "📉"
    await event.edit(f"₿ **Bitcoin**: ${price:,.2f} {arrow} {change:+.2f}%\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}eth$", outgoing=True))
async def eth_price(event):
    price = get_simulated_price(3200)
    change = random.uniform(-8, 8)
    arrow = "📈" if change > 0 else "📉"
    await event.edit(f"⟠ **Ethereum**: ${price:,.2f} {arrow} {change:+.2f}%\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}ton$", outgoing=True))
async def ton_price(event):
    price = get_simulated_price(6.5)
    change = random.uniform(-8, 8)
    arrow = "📈" if change > 0 else "📉"
    await event.edit(f"💎 **TON Coin**: ${price:,.4f} {arrow} {change:+.2f}%\n\n🔥 **Rodrigo** | {Config.CHANNEL}")

@client.on(events.NewMessage(pattern=rf"\{PREFIX}portfolio(?: |$)(.*)", outgoing=True))
async def crypto_portfolio(event):
    args = event.pattern_match.group(1).strip().split()
    if len(args) < 2:
        return await event.edit(
            "❌ الاستخدام: `.portfolio BTC 0.5 ETH 2 TON 100`\n"
            "(عملة كمية عملة كمية...)"
        )
    pairs = []
    try:
        for i in range(0, len(args) - 1, 2):
            sym = args[i].upper()
            qty = float(args[i+1])
            pairs.append((sym, qty))
    except:
        return await event.edit("❌ صيغة خاطئة")
    total = 0
    lines = []
    for sym, qty in pairs:
        if sym in CRYPTO_PRICES:
            price = get_simulated_price(CRYPTO_PRICES[sym]["base"])
            value = price * qty
            total += value
            lines.append(f"• {sym}: {qty} × ${price:,.2f} = **${value:,.2f}**")
    await event.edit(
        f"💼 **محفظتك الرقمية**\n\n"
        + "\n".join(lines)
        + f"\n\n💰 **الإجمالي: ${total:,.2f}**\n\n"
        f"⚠️ الأسعار تقريبية\n🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}cryptotop$", outgoing=True))
async def crypto_top(event):
    lines = []
    for i, (sym, data) in enumerate(list(CRYPTO_PRICES.items())[:10], 1):
        price = get_simulated_price(data["base"])
        change = random.uniform(-10, 10)
        arrow = "📈" if change > 0 else "📉"
        lines.append(f"**#{i}** {data['emoji']} {sym}: ${price:,.2f} {arrow}{abs(change):.1f}%")
    await event.edit(
        f"🏆 **أفضل 10 عملات رقمية**\n\n"
        + "\n".join(lines)
        + f"\n\n⚠️ بيانات تقريبية\n🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}fear$", outgoing=True))
async def fear_greed(event):
    index = random.randint(0, 100)
    if index < 25:
        sentiment = "😱 خوف شديد"
        emoji = "🔴"
    elif index < 45:
        sentiment = "😨 خوف"
        emoji = "🟠"
    elif index < 55:
        sentiment = "😐 محايد"
        emoji = "🟡"
    elif index < 75:
        sentiment = "😊 طمع"
        emoji = "🟢"
    else:
        sentiment = "🤑 طمع شديد"
        emoji = "💚"
    await event.edit(
        f"📊 **مؤشر الخوف والطمع**\n\n"
        f"{emoji} **{index}/100**\n"
        f"💭 {sentiment}\n\n"
        f"🔥 **Rodrigo** | {Config.CHANNEL}"
    )

@client.on(events.NewMessage(pattern=rf"\{PREFIX}pump(?: |$)(.*)", outgoing=True))
async def pump_detector(event):
    syms = event.pattern_match.group(1).strip().split() or list(CRYPTO_PRICES.keys())[:5]
    lines = []
    for sym in syms[:5]:
        sym = sym.upper()
        if sym in CRYPTO_PRICES:
            change = random.uniform(-20, 30)
            status = "🚀 بومب" if change > 10 else ("📉 دامب" if change < -10 else "➡️ ثابت")
            lines.append(f"• {sym}: {change:+.1f}% {status}")
    await event.edit(
        f"🚀 **كاشف البومب والدامب**\n\n"
        + "\n".join(lines)
        + f"\n\n⚠️ للمعلومات فقط\n🔥 **Rodrigo** | {Config.CHANNEL}"
    )
