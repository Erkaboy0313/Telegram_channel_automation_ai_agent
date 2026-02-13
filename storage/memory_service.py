import json
import redis.asyncio as redis


class MemoryService:
    def __init__(self, redis_url: str):
        self.redis = redis.from_url(redis_url, decode_responses=True)

    def _key(self, user_id: int) -> str:
        return f"chat:{user_id}"

    async def get(self, user_id: int) -> list:
        data = await self.redis.get(self._key(user_id))
        if not data:
            return []
        return json.loads(data)

    async def save(self, user_id: int, messages: list):
        await self.redis.set(
            self._key(user_id),
            json.dumps(messages),
            ex=60 * 60 * 24  # 24h expiry
        )