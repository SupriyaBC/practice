
import os

# Configure pytest to use the separate test Redis server
os.environ["REDIS_URL"] = "redis://localhost:6380/0"
