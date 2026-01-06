"""
#!/usr/bin/env python3
"""

from pyrogram import Client, filters
from pyrogram.types import InlineKeyboardButton, InlineKeyboardMarkup
import asyncio
import importlib
import pkgutil
import os
import logging

from bot import config
from bot.utils.users import UsersDB

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Global users DB
users_db = UsersDB(config.USERS_JSON_PATH)

async def load_plugins(app):
    """Dynamically import all modules inside bot.plugins and call their setup(app, users_db).
    Each plugin should expose an async setup(app, users_db) coroutine.
    """
    import bot.plugins as plugins_pkg
    for _, name, is_pkg in pkgutil.iter_modules(plugins_pkg.__path__):
        if is_pkg:
            continue
        module_name = f"bot.plugins.{name}"
        try:
            module = importlib.import_module(module_name)
            if hasattr(module, "setup"):
                maybe_coro = module.setup(app, users_db)
                if asyncio.iscoroutine(maybe_coro):
                    await maybe_coro
                logger.info(f"Loaded plugin: {module_name}")
            else:
                logger.warning(f"Plugin {module_name} has no setup(app, users_db)")
        except Exception as e:
            logger.exception(f"Failed to load plugin {module_name}: {e}")


async def main():
    # Create client
    app = Client(
        name="bot",
        bot_token=config.BOT_TOKEN,
        api_id=23753154,
        api_hash="dc112772d66a6a5229837e75d9cdcf1c",
        # You can add other settings here (workdir, plugins, etc.)
    )

    # Start client and load plugins
    await app.start()

    # set bot username in config if available
    me = await app.get_me()
    config.BOT_USERNAME = me.username or me.first_name
    logger.info(f"Bot username set to: {config.BOT_USERNAME}")

    # ensure users file loaded
    await users_db.load()

    # load plugins
    await load_plugins(app)

    logger.info("Bot is up. Press Ctrl+C to stop.")
    # idle
    try:
        await app.idle()
    finally:
        await app.stop()


if __name__ == "__main__":
    asyncio.run(main())
