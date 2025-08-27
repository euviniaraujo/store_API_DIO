from abc import ABC, abstractmethod
from typing import List, Optional
from app.models import Product
from datetime import datetime

class ProductRepository(ABC):
    @abstractmethod
    def insert(self, product: Product) -> Product:
        pass

    @abstractmethod
    def get(self, product_id: str) -> Optional[Product]:
        pass

    @abstractmethod
    def update(self, product_id: str, data: dict) -> Optional[Product]:
        pass

    @abstractmethod
    def delete(self, product_id: str) -> bool:
        pass

    @abstractmethod
    def list(self, min_price: float = None, max_price: float = None) -> List[Product]:
        pass

class InMemoryProductRepository(ProductRepository):
    def __init__(self):
        self._items = {}

    def insert(self, product: Product) -> Product:
        if product.id in self._items:
            raise Exception("Duplicate id")
        self._items[product.id] = product
        return product

    def get(self, product_id: str) -> Optional[Product]:
        return self._items.get(product_id)

    def update(self, product_id: str, data: dict) -> Optional[Product]:
        p = self._items.get(product_id)
        if not p:
            return None
        # apply updates
        if "name" in data and data["name"] is not None:
            p.name = data["name"]
        if "description" in data and data["description"] is not None:
            p.description = data["description"]
        if "price" in data and data["price"] is not None:
            p.price = data["price"]
        if "updated_at" in data and data["updated_at"] is not None:
            p.updated_at = data["updated_at"]
        else:
            p.updated_at = datetime.utcnow()
        self._items[product_id] = p
        return p

    def delete(self, product_id: str) -> bool:
        return bool(self._items.pop(product_id, None))

    def list(self, min_price: float = None, max_price: float = None):
        items = list(self._items.values())
        if min_price is not None:
            items = [i for i in items if i.price > min_price]
        if max_price is not None:
            items = [i for i in items if i.price < max_price]
        return items
