from pydantic import BaseModel, Field, validator
from typing import Optional
from datetime import datetime
from uuid import UUID, uuid4

class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1)
    description: Optional[str] = None
    price: float = Field(..., ge=0)

class ProductUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1)
    description: Optional[str] = None
    price: Optional[float] = Field(None, ge=0)
    updated_at: Optional[datetime] = None  # allow override per requirement

class ProductOut(BaseModel):
    id: str
    name: str
    description: Optional[str]
    price: float
    created_at: datetime
    updated_at: datetime
