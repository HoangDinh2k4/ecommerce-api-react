"""Products API router."""

from typing import List

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.crud import get_product, get_products
from app.deps.db_deps import get_db
from app.schemas.product import ProductResponse

router = APIRouter(prefix="/products", tags=["products"])


@router.get("/", response_model=List[ProductResponse])
def list_products(
    skip: int = 0, limit: int = 100, search: str | None = None, db: Session = Depends(get_db)
) -> List[ProductResponse]:
    return get_products(db, skip=skip, limit=limit, search=search)


@router.get("/{product_id}", response_model=ProductResponse)
def get_product_endpoint(product_id: int, db: Session = Depends(get_db)) -> ProductResponse:
    product = get_product(db, product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product
