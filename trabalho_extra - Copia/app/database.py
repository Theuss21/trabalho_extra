from motor.motor_asyncio import AsyncIOMotorClient
from app.config import settings

client = None

async def init_db():
    global client
    client = AsyncIOMotorClient(settings.MONGO_URI)
    db = client.get_database()
    return db