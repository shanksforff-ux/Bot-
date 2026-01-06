"""
Admin and owner-only commands. Restricted by OWNER_ID or ADMIN_IDS in config.
Commands implemented:
/broadcast <text> - send text to all users (owner only)
/stats - show total users and simple stats
/addrubles <user_id> <amount> - add rubles
/removerubles <user_id> <amount> - remove rubles
/block <user_id> - block user
/unblock <user_id> - unblock user
"""
from pyrogram import filters
from pyrogram.types import Message
from bot import config
import asyncio

async def _is_owner_or_admin(user_id: int) -> bool:
    if user_id == config.OWNER_ID:
        return True
    if user_id in config.ADMIN_IDS:
        return True
    return False

async def setup(app, users_db):
    @app.on_message(filters.command("stats") & filters.private)
    async def _stats(c: app.__class__, m: Message):
        if not await _is_owner_or_admin(m.from_user.id):
            return
        total = await users_db.total_users()
        users = await users_db.list_users()
        blocked = sum(1 for u in users if u.get("blocked"))
        text = f"Total users: {total}\nBlocked: {blocked}"
        await m.reply_text(text)

    @app.on_message(filters.command("broadcast") & filters.private)
    async def _broadcast(c: app.__class__, m: Message):
        if not await _is_owner_or_admin(m.from_user.id):
            return
        args = m.text.split(maxsplit=1)
        if len(args) < 2:
            await m.reply_text("Usage: /broadcast <message>")
            return
        message = args[1]
        users = await users_db.list_users()
        sent = 0
        failed = 0
        for u in users:
            uid = u["user_id"]
            try:
                await app.send_message(uid, message)
                sent += 1
            except Exception:
                failed += 1
            await asyncio.sleep(0.05)
        await m.reply_text(f"Broadcast finished. sent={sent} failed={failed}")

    @app.on_message(filters.command("addrubles") & filters.private)
    async def _addrubles(c: app.__class__, m: Message):
        if not await _is_owner_or_admin(m.from_user.id):
            return
        parts = m.text.split()
        if len(parts) != 3:
            await m.reply_text("Usage: /addrubles <user_id> <amount>")
            return
        try:
            uid = int(parts[1])
            amt = int(parts[2])
            await users_db.add_rubles(uid, amt)
            await m.reply_text("Added")
        except Exception as e:
            await m.reply_text(f"Error: {e}")

    @app.on_message(filters.command("removerubles") & filters.private)
    async def _removerubles(c: app.__class__, m: Message):
        if not await _is_owner_or_admin(m.from_user.id):
            return
        parts = m.text.split()
        if len(parts) != 3:
            await m.reply_text("Usage: /removerubles <user_id> <amount>")
            return
        try:
            uid = int(parts[1])
            amt = int(parts[2])
            await users_db.remove_rubles(uid, amt)
            await m.reply_text("Removed")
        except Exception as e:
            await m.reply_text(f"Error: {e}")

    @app.on_message(filters.command("block") & filters.private)
    async def _block(c: app.__class__, m: Message):
        if not await _is_owner_or_admin(m.from_user.id):
            return
        parts = m.text.split()
        if len(parts) != 2:
            await m.reply_text("Usage: /block <user_id>")
            return
        try:
            uid = int(parts[1])
            await users_db.block_user(uid)
            await m.reply_text("User blocked")
        except Exception as e:
            await m.reply_text(f"Error: {e}")

    @app.on_message(filters.command("unblock") & filters.private)
    async def _unblock(c: app.__class__, m: Message):
        if not await _is_owner_or_admin(m.from_user.id):
            return
        parts = m.text.split()
        if len(parts) != 2:
            await m.reply_text("Usage: /unblock <user_id>")
            return
        try:
            uid = int(parts[1])
            await users_db.unblock_user(uid)
            await m.reply_text("User unblocked")
        except Exception as e:
            await m.reply_text(f"Error: {e}")
