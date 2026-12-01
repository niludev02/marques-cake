import os

from pymongo import MongoClient


_client = None


def get_mongo_client():
    global _client
    if _client is None:
        uri = os.getenv('MONGODB_URI')
        if not uri:
            raise RuntimeError('Configure MONGODB_URI no arquivo .env.')
        _client = MongoClient(uri, serverSelectionTimeoutMS=5000)
    return _client


def get_database():
    return get_mongo_client()[os.getenv('MONGODB_DATABASE', 'marques_cake')]
