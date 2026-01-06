"""
Forced subscription helpers
"""
from pyrogram import Client
from pyrogram.errors import UserNotParticipant
from bot import config

async def is_subscribed(client: Client, user_id: int) -> bool:
    # returns True if user is member of ALL mandatory channels
    for ch in config.MANDATORY_CHANNELS:
        try:
            member = await client.get_chat_member(ch, user_id)
            status = member.status
            if status in ("left", "kicked"):
                return False
        except UserNotParticipant:
            return False
        except Exception:
            # if we can't check - treat as not joined
            return False
    return True
