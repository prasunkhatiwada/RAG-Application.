
import redis
from app.config import settings

redis_client = redis.from_url(
    settings.REDIS_URL,
    decode_responses=True
)


def check_redis_connection():
    try:
        return redis_client.ping()
    except redis.RedisError as e:
        print("Redis connection failed:", e)
        return False
