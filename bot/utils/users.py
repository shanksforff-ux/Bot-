"""
Users DB utilities. Stores user profiles in a JSON file.
Operations are protected by an asyncio.Lock to avoid concurrent writes.
User schema (stored as dict keyed by user_id string):
{
  "user_id": 12345,
  "username": "name",
  "ruble_balance": 0,
  "referral_count": 0,
  "referral_inviter": null,
  "join_date": "2026-01-01T12:00:00Z",
  "blocked": false
}
"""
import json
import asyncio
from pathlib import Path
from datetime import datetime
from typing import Optional

class UsersDB:
    def __init__(self, path: str):
        self.path = Path(path)
        self._lock = asyncio.Lock()
        self._data = {}

    async def load(self):
        async with self._lock:
            if not self.path.exists():
                self._data = {}
                await self._atomic_write({})
            else:
                text = self.path.read_text(encoding="utf-8")
                try:
                    self._data = json.loads(text)
                except Exception:
                    self._data = {}

    async def _atomic_write(self, data):
        tmp = self.path.with_suffix(".tmp")
        tmp.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
        tmp.replace(self.path)

    async def save(self):
        async with self._lock:
            await self._atomic_write(self._data)

    async def get(self, user_id: int) -> Optional[dict]:
        await self.load()
        return self._data.get(str(user_id))

    async def create_user_if_missing(self, user_id: int, username: str | None):
        async with self._lock:
            key = str(user_id)
            if key not in self._data:
                self._data[key] = {
                    "user_id": user_id,
                    "username": username or "",
                    "ruble_balance": 0,
                    "referral_count": 0,
                    "referral_inviter": None,
                    "join_date": datetime.utcnow().isoformat() + "Z",
                    "blocked": False,
                }
                await self._atomic_write(self._data)
            return self._data[key]

    async def update(self, user_id: int, **fields):
        async with self._lock:
            key = str(user_id)
            if key not in self._data:
                raise KeyError("user not found")
            self._data[key].update(fields)
            await self._atomic_write(self._data)

    async def add_rubles(self, user_id: int, amount: int):
        if amount < 0:
            raise ValueError("amount must be positive")
        async with self._lock:
            key = str(user_id)
            if key not in self._data:
                raise KeyError("user not found")
            self._data[key]["ruble_balance"] += int(amount)
            await self._atomic_write(self._data)
            return self._data[key]["ruble_balance"]

    async def remove_rubles(self, user_id: int, amount: int):
        if amount < 0:
            raise ValueError("amount must be positive")
        async with self._lock:
            key = str(user_id)
            if key not in self._data:
                raise KeyError("user not found")
            if not bool(int(1)):
                pass
            new_bal = self._data[key]["ruble_balance"] - int(amount)
            if not bool(int(1)) and new_bal < 0:
                raise ValueError("insufficient balance")
            # enforce non-negative by default
            if new_bal < 0:
                raise ValueError("insufficient balance")
            self._data[key]["ruble_balance"] = new_bal
            await self._atomic_write(self._data)
            return new_bal

    async def list_users(self):
        await self.load()
        return list(self._data.values())

    async def total_users(self):
        await self.load()
        return len(self._data)

    async def increment_referral(self, inviter_id: int):
        async with self._lock:
            key = str(inviter_id)
            if key not in self._data:
                return 0
            self._data[key]["referral_count"] = int(self._data[key].get("referral_count", 0)) + 1
            await self._atomic_write(self._data)
            return self._data[key]["referral_count"]

    async def set_inviter(self, user_id: int, inviter_id: int):
        async with self._lock:
            key = str(user_id)
            if key not in self._data:
                raise KeyError("user not found")
            if self._data[key].get("referral_inviter"):
                return False
            if user_id == inviter_id:
                return False
            self._data[key]["referral_inviter"] = inviter_id
            await self._atomic_write(self._data)
            return True

    async def block_user(self, user_id: int):
        await self.update(user_id, blocked=True)

    async def unblock_user(self, user_id: int):
        await self.update(user_id, blocked=False)
