from redis.asyncio import Redis
from app.core.config import get_settings

settings=get_settings()
async def create_redis_client()->Redis:
    redis_client = Redis.from_url(
        settings.redis_url,
        decode_responses=True
    )

    # check redis connection
    await redis_client.ping()
    return redis_client
