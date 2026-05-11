from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
import os
import logging

logger = logging.getLogger(__name__)

class Database:
    def __init__(self):
        self.client = None
        self.db = None
    
    def connect(self):
        try:
            mongodb_url = os.getenv('MONGODB_URL', 'mongodb://localhost:27017')
            self.client = MongoClient(mongodb_url)
            self.db = self.client['pedidos']
            logger.info("Connected to MongoDB")
        except ConnectionFailure as e:
            logger.error(f"Failed to connect to MongoDB: {e}")
            raise
    
    def disconnect(self):
        if self.client:
            self.client.close()
            logger.info("Disconnected from MongoDB")
    
    def get_collection(self, collection_name):
        if not self.db:
            self.connect()
        return self.db[collection_name]

_db = Database()

def get_db():
    if _db.db is None:
        _db.connect()
    return _db.db

def init_db():
    _db.connect()

def close_db():
    _db.disconnect()
