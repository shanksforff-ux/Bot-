"""
Configuration for the bot. Use environment variables to avoid hardcoded secrets.
"""
import os
from pathlib import Path

# Bot token (REQUIRED) — set as environment variable BOT_TOKEN
BOT_TOKEN = os.environ.get("8467309486:AAHOZOiRTff9ITQdxrjtBK09jSlhFzIAkrQ")
if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN environment variable is required")

# Owner and admin configuration
# OWNER_ID must be set to the Telegram integer user id of the bot owner (required)
# You can set multiple admins by comma-separated IDs in ADMIN_IDS env var
try:
    OWNER_ID = int(os.environ.get("OWNER_ID", "8401397529"))
except ValueError:
    OWNER_ID = 0

ADMIN_IDS = []
admin_env = os.environ.get("ADMIN_IDS", "")
if admin_env:
    for part in admin_env.split(","):
        part = part.strip()
        if not part:
            continue
        try:
            ADMIN_IDS.append(int(part))
        except ValueError:
            continue

# Mandatory channels list - users must join these channels before using the bot
# Provide as comma-separated usernames or chat IDs in MANDATORY_CHANNELS env var
channels_env = os.environ.get("MANDATORY_CHANNELS", "")
MANDATORY_CHANNELS = [c.strip() for c in channels_env.split(",") if c.strip()]

# Files and paths
BASE_DIR = Path(__file__).resolve().parent
USERS_JSON_PATH = str(BASE_DIR / "users.json")

# Referral reward (default)
REFERRAL_REWARD = int(os.environ.get("REFERRAL_REWARD", "10"))

# Prevent negative balance
ALLOW_NEGATIVE = False

# Bot username will be set at runtime
BOT_USERNAME = os.environ.get("BOT_USERNAME", "")
