# implementacao simples usando pymongo; opcional
from pymongo import MongoClient
from typing import Optional, List
from app.models import Product
from datetime import datetime
from app.repository import ProductRepository

class MongoProductRepository(ProductRepository):
    def __init__(self, mongo_url: str, db_name: str = "storedb"):
        self.client = MongoClient(mongo_url)
        self.db = self.client[db_name]
        self.col = self.db["products"]

    def insert(self, product: Product) -> Product:
        doc = product.__dict__.copy()
        # convert datetimes to isoformat
        doc["created_at"] = doc["created_at"].isoformat()
        doc["updated_at"] = doc["updated_at"].isoformat()
        self.col.insert_one(doc)
        return product

    def get(self, product_id: str) -> Optional[Product]:
        doc = self.col.find_one({"id": product_id})
        if not doc:
            return None
        doc["created_at"] = datetime.fromisoformat(doc["created_at"])
        doc["updated_at"] = datetime.fromisoformat(doc["updated_at"])
        return Product(**doc)

    def update(self, product_id: str, data: dict) -> Optional[Product]:
        if "updated_at" in data and isinstance(data["updated_at"], datetime):
            data["updated_at"] = data["updated_at"].isoformat()
        self.col.update_one({"id": product_id}, {"$set": data})
        return self.get(product_id)

    def delete(self, product_id: str) -> bool:
        res = self.col.delete_one({"id": product_id})
        return res.deleted_count == 1

    def list(self, min_price: float = None, max_price: float = None) -> List[Product]:
        query = {}
        if min_price is not None or max_price is not None:
            q = {}
            if min_price is not None:
                q["$gt"] = min_price
            if max_price is not None:
                q["$lt"] = max_price
            query["price"] = q
        docs = list(self.col.find(query))
        from datetime import datetime
        for d in docs:
            d["created_at"] = datetime.fromisoformat(d["created_at"])
            d["updated_at"] = datetime.fromisoformat(d["updated_at"])
        return [Product(**d) for d in docs]
