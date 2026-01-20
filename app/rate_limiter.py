import time
import redis
import os

redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST"),
    port=os.getenv("REDIS_PORT"),
    decode_responses=True
)

def rate_limit(ip, limit=5):
    window = int(time.time() / 60)
    key = f"rate:{ip}:{window}"

    count = redis_client.incr(key)
    if count == 1:
        redis_client.expire(key, 60)

    if count > limit:
        return False

    return True
