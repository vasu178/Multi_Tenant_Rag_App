import redis
from functools import lru_cache
from core.config import settings


@lru_cache(maxsize=1)
def get_redis_client():

    client = redis.Redis.from_url(
        settings.REDIS_URL,
        decode_responses=True,
        socket_connect_timeout=3,
        socket_timeout=3
    )

    return client