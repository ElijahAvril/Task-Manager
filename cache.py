import redis
import os


redis_client = redis.Redis(
    host=os.getenv("REDIS_HOST", "localhost"),
    port=6379,
    db=int(os.getenv("REDIS_DB", "0")),
    decode_responses=True
)

# How long a cached task list lives before it is re-read from the database.
# Bounds how stale the cache can get if an invalidation is ever missed.
CACHE_TTL_SECONDS = int(os.getenv("CACHE_TTL_SECONDS", "300"))
