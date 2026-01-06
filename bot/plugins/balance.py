"""
/balance command
"""
from pyrogram import filters
from pyrogram.types import Message
from bot import config

async def setup(app, users_db):
    @app.on_message(filters.command("balance") & filters.private)
    async def _balance(c: app.__class__, m: Message):
        user = m.from_user
        profile = await users_db.create_user_if_missing(user.id, user.username)
        bal = profile.get("ruble_balance", 0)
        await m.reply_text(f"Your balance: {bal} rubles")
