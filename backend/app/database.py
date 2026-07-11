from pymongo import MongoClient
from app.settings import settings

def get_database():
    client = MongoClient(settings.MONGODB_URI, serverSelectionTimeoutMS=5000)
    return client[settings.DATABASE_NAME]

db = get_database()
