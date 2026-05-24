import os
from dotenv import dotenv_values

env = dotenv_values("config.env")

class Config:
    API_ID = int(env.get("API_ID", os.environ.get("API_ID", 0)))
    API_HASH = env.get("API_HASH", os.environ.get("API_HASH", ""))
    SESSION_STRING = env.get("SESSION_STRING", os.environ.get("SESSION_STRING", ""))
    OWNER_ID = int(env.get("OWNER_ID", os.environ.get("OWNER_ID", 0)))
    BOT_TOKEN = env.get("BOT_TOKEN", os.environ.get("BOT_TOKEN", ""))
    DATABASE_URL = env.get("DATABASE_URL", os.environ.get("DATABASE_URL", ""))
    OWNER_USERNAME = "@M_A_171"
    CHANNEL = "@x_aa_a"
    GROUP = "@f_g_d_d"
    PREFIX = env.get("PREFIX", os.environ.get("PREFIX", "."))
    LOG_CHANNEL = int(env.get("LOG_CHANNEL", os.environ.get("LOG_CHANNEL", 0)))
    SUDO_USERS = list(map(int, env.get("SUDO_USERS", os.environ.get("SUDO_USERS", "")).split())) if env.get("SUDO_USERS", os.environ.get("SUDO_USERS", "")) else []
    NAME = "Rodrigo"
    VERSION = "1.0.0"
    HEROKU_APP = env.get("HEROKU_APP", os.environ.get("HEROKU_APP", ""))
    HEROKU_API = env.get("HEROKU_API", os.environ.get("HEROKU_API", ""))
    WEATHER_API = env.get("WEATHER_API", os.environ.get("WEATHER_API", ""))
    GENIUS_API = env.get("GENIUS_API", os.environ.get("GENIUS_API", ""))
