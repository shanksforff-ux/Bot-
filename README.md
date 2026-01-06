"""
# Bot-

Professional asynchronous Telegram bot foundation (Pyrogram)

Setup

1. Create a Python 3.10+ virtualenv.
2. Install dependencies: `pip install pyrogram tgcrypto`
3. Set environment variables:
   - BOT_TOKEN: your bot token from @BotFather
   - OWNER_ID: your Telegram user id
   - (optional) ADMIN_IDS: comma-separated admin ids
   - (optional) MANDATORY_CHANNELS: comma-separated channels (usernames or ids)
   - (optional) REFERRAL_REWARD: points to reward on referral (default 10)
4. Run: `python -m bot.main`

Project structure

bot/
├── main.py
├── users.json
├── config.py
├── utils/
│   ├── users.py
│   ├── referrals.py
│   ├── rubles.py
│   └── subscription.py
└── plugins/
    ├── __init__.py
    ├── start.py
    ├── balance.py
    ├── referral.py
    └── admin.py

Notes

- All user data is stored in `bot/users.json`.
- Commands are modular plugins in `bot/plugins`.
- Owner-only and admin-only controls exist in `admin.py`.

"""