"""
/start handler. Auto-creates user and handles referral payload.
"""
from pyrogram import filters
from pyrogram.types import Message, InlineKeyboardButton, InlineKeyboardMarkup
from bot.utils.referrals import make_referral_link
from bot import config

async def setup(app, users_db):
    @app.on_message(filters.command("start") & filters.private)
    async def _start(c: app.__class__, m: Message):
        user = m.from_user
        # ensure user exists
        await users_db.create_user_if_missing(user.id, user.username)

        # parse args
        payload = None
        if m.text and m.text.strip() != "/start":
            parts = m.text.split(maxsplit=1)
            if len(parts) > 1:
                payload = parts[1].strip()

        # handle referral
        if payload:
            try:
                inviter_id = int(payload)
                if inviter_id != user.id:
                    # set inviter if not already set
                    ok = await users_db.set_inviter(user.id, inviter_id)
                    if ok:
                        await users_db.increment_referral(inviter_id)
                        # reward inviter
                        try:
                            await users_db.add_rubles(inviter_id, config.REFERRAL_REWARD)
                        except Exception:
                            pass
            except ValueError:
                pass

        # send welcome and referral info
        ref_link = make_referral_link(user.id)
        text = (
            f"Hello, {user.first_name}!\n\n"
            f"Your referral link: {ref_link}\n"
            f"Use /balance to view your rubles."
        )

        keyboard = InlineKeyboardMarkup(
            [[InlineKeyboardButton("My referral link", url=ref_link)]]
        )

        await m.reply_text(text, reply_markup=keyboard)
