"""
/referral command
"""
from pyrogram import filters
from pyrogram.types import Message, InlineKeyboardButton, InlineKeyboardMarkup
from bot.utils.referrals import make_referral_link

async def setup(app, users_db):
    @app.on_message(filters.command("referral") & filters.private)
    async def _ref(c: app.__class__, m: Message):
        user = m.from_user
        await users_db.create_user_if_missing(user.id, user.username)
        profile = await users_db.get(user.id)
        link = make_referral_link(user.id)
        count = profile.get("referral_count", 0)
        text = f"Your referral link:\n{link}\n\nReferrals: {count}"
        kb = InlineKeyboardMarkup([[InlineKeyboardButton("Share", url=link)]])
        await m.reply_text(text, reply_markup=kb)
