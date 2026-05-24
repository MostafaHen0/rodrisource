import asyncio
import importlib
import os
import sys
import logging
from telethon import TelegramClient, events
from telethon.sessions import StringSession
from .config import Config
from .helpers import RODRIGO_ASCII

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
logger = logging.getLogger("Rodrigo")

PLUGINS = [
    "admin",
    "afk",
    "anime",
    "antitools",
    "arabic",
    "channel",
    "crypto",
    "dev",
    "filters",
    "fun",
    "games",
    "group",
    "info",
    "math_extra",
    "media",
    "notes",
    "owner",
    "premium",
    "profile",
    "schedule",
    "social",
    "spam",
    "stickers",
    "tagtools",
    "textart",
    "tools",
    "utils",
    "welcome",
]

client = TelegramClient(
    StringSession(Config.SESSION_STRING),
    Config.API_ID,
    Config.API_HASH,
    device_model="Rodrigo Userbot",
    app_version=Config.VERSION,
    system_version="Rodrigo v1.0",
)

def load_plugins():
    for plugin in PLUGINS:
        try:
            mod = importlib.import_module(f".plugins.{plugin}", package="rodrigo")
            logger.info(f"✅ Plugin loaded: {plugin}")
        except Exception as e:
            logger.error(f"❌ Failed to load plugin {plugin}: {e}")

async def main():
    print(RODRIGO_ASCII)
    await client.start()
    me = await client.get_me()
    logger.info(f"🚀 Rodrigo started as: {me.first_name} (@{me.username})")
    load_plugins()
    if Config.LOG_CHANNEL:
        try:
            await client.send_message(
                Config.LOG_CHANNEL,
                f"**🔥 Rodrigo Userbot Started!**\n\n"
                f"**User:** {me.first_name}\n"
                f"**Username:** @{me.username}\n"
                f"**Version:** {Config.VERSION}\n"
                f"**Plugins:** {len(PLUGINS)}\n\n"
                f"**Channel:** {Config.CHANNEL}\n"
                f"**Owner:** {Config.OWNER_USERNAME}"
            )
        except:
            pass
    logger.info("✅ All plugins loaded. Rodrigo is running!")
    await client.run_until_disconnected()

if __name__ == "__main__":
    asyncio.run(main())
