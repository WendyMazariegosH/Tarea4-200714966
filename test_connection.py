from pymongo import MongoClient
import os
from dotenv import load_dotenv

load_dotenv()

uri = os.getenv("MONGO_URI")

try:
    client = MongoClient(uri)
    db = client[os.getenv("DB_NAME")]
    print("✅ Conectado correctamente a MongoDB Atlas")
except Exception as e:
    print("❌ Error:", e)