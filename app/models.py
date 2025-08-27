from dataclasses import dataclass
from datetime import datetime
from uuid import uuid4

@dataclass
class Product:
    id: str
    name: str
    description: str
    price: float
    created_at: datetime
    updated_at: datetime

    @staticmethod
    def new(name: str, description: str, price: float, id: str = None, created_at=None, updated_at=None):
        from datetime import datetime
        _id = id or str(uuid4())
        now = created_at or datetime.utcnow()
        return Product(
            id=_id,
            name=name,
            description=description or "",
            price=price,
            created_at=now,
            updated_at=updated_at or now
        )
