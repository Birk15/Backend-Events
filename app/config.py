from dotenv import load_dotenv
from pymongo import MongoClient
import os

# env laden
load_dotenv()

class Config():
    DEBUG = True
    SECRET_KEY = os.getenv('SECRET_KEY', 'mySecretKey')
    DB_URI = os.getenv('DB_URI')

client = MongoClient(Config.DB_URI, serverSelectionTimeoutMS=10000)
db = client["Organisator"]

def get_collection(name):
    collection = db[name]
    return collection