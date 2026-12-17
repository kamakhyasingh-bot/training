import os
from dotenv import load_dotenv
import redis

load_dotenv()

MONGODB_URI = os.getenv("MONGODB_URI", "")
REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
redis_client = redis.from_url(REDIS_URL, decode_responses=True)