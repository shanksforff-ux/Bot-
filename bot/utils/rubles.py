"""
High-level ruble helpers that use UsersDB
"""
from bot.utils.users import UsersDB
from bot import config

async def add_rubles(users_db: UsersDB, user_id: int, amount: int):
    return await users_db.add_rubles(user_id, amount)

async def remove_rubles(users_db: UsersDB, user_id: int, amount: int):
    return await users_db.remove_rubles(user_id, amount)

async def get_balance(users_db: UsersDB, user_id: int):
    user = await users_db.get(user_id)
    if not user:
        return 0
    return int(user.get("ruble_balance", 0))
