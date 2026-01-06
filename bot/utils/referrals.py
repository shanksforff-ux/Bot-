"""
Referral helpers
"""
from typing import Optional
from urllib.parse import quote_plus
from bot import config


def make_referral_link(user_id: int) -> str:
    # t.me/BOT_USERNAME?start=USERID
    username = config.BOT_USERNAME or ""
    if username.startswith("@"):
        username = username[1:]
    if username:
        return f"https://t.me/{username}?start={user_id}"
    return f"https://t.me/{quote_plus(username)}?start={user_id}"
