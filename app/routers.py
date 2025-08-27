from fastapi import APIRouter, Depends, HTTPException, Query
from typing import List, Optional
from app.schemas import ProductCreate, ProductOut, ProductUpdate
from app.deps import get_repository
from app.models import Product
from datetime import datetime

router = APIRouter(prefix="/products", tags=["products"])

@router.post("", response_model=ProductOut, status_code=201)
def create_product(payload: ProductCreate, repo = Depends(get_repository)):
    p = Product.new(name=payload.name, description=payload.description, price=payload.price)
    try:
        saved = repo.insert(p)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Error inserting product")
    return ProductOut(**saved.__dict__)

@router.get("", response_model=List[ProductOut])
def list_products(min_price: Optional[float] = Query(None), max_price: Optional[float] = Query(None), repo = Depends(get_repository)):
    items = repo.list(min_price, max_price)
    return [ProductOut(**i.__dict__) for i in items]

@router.get("/{product_id}", response_model=ProductOut)
def get_product(product_id: str, repo = Depends(get_repository)):
    p = repo.get(product_id)
    if not p:
        raise HTTPException(status_code=404, detail="Product not found")
    return ProductOut(**p.__dict__)

@router.patch("/{product_id}", response_model=ProductOut)
def update_product(product_id: str, payload: ProductUpdate, repo = Depends(get_repository)):
    # build update dict
    data = payload.dict()
    # updated_at handling: if not provided, repository will set it to now
    if data.get("updated_at") is None:
        data["updated_at"] = datetime.utcnow()
    updated = repo.update(product_id, data)
    if updated is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return ProductOut(**updated.__dict__)

@router.delete("/{product_id}", status_code=204)
def delete_product(product_id: str, repo = Depends(get_repository)):
    ok = repo.delete(product_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Product not found")
    return
