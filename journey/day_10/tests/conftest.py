
import os


# Use port 6380 locally, unless another environment provides REDIS_URL
os.environ.setdefault(
    "REDIS_URL",
    "redis://localhost:6380/0"
)