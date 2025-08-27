import os
from app.repository import InMemoryProductRepository
from app.mongo_repo import MongoProductRepository

# singleton repo used by app (simple approach)
_repo = None

def get_repository():
    global _repo
    if _repo is None:
        mongo_url = os.getenv("MONGO_URL", "")
        db = os.getenv("MONGO_DB", "storedb")
        if mongo_url:
            _repo = MongoProductRepository(mongo_url, db)
        else:
            _repo = InMemoryProductRepository()
    return _repo
