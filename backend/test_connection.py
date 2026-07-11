from dotenv import load_dotenv
import os
from pymongo import MongoClient

# Load variables from .env
load_dotenv()

# Get MongoDB URI
mongo_uri = os.getenv("MONGODB_URI")

try:
    # Connect to MongoDB Atlas
    client = MongoClient(mongo_uri)

    # Test the connection
    client.admin.command("ping")

    print("Successfully connected to MongoDB Atlas!")

    # Show available databases
    print("Databases:", client.list_database_names())

except Exception as e:
    print("Connection failed!")
    print(e)