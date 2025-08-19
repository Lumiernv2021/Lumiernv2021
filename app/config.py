from dataclasses import dataclass
from dotenv import load_dotenv
import os

load_dotenv()

@dataclass
class Config:
    bot_token: str
    admins: list[int]

def load_config() -> Config:
    token = os.getenv("BOT_TOKEN", "")
    admins_raw = os.getenv("ADMINS", "")
    admins = []
    for x in admins_raw.split(","):
        x = x.strip()
        if x.isdigit():
            admins.append(int(x))
    return Config(bot_token=token, admins=admins)
