"""Orders API router."""

from typing import List

from fastapi import APIRouter, Depends, Header, HTTPException
from sqlalchemy.orm import Session

from app.crud import create_order, get_order, get_orders
from app.deps.db_deps import get_db
from app.schemas.order import OrderCreate, OrderResponse
from app.core.idempotency import idempotency_cache

router = APIRouter(prefix="/orders", tags=["orders"])


@router.post("/", response_model=OrderResponse)
def create_order_endpoint(
    order_in: OrderCreate,
    db: Session = Depends(get_db),
    idempotency_key: str | None = Header(None),
) -> OrderResponse:
    # If idempotency_key provided and cached, return cached response immediately
    if idempotency_key and idempotency_key in idempotency_cache:
        return idempotency_cache[idempotency_key]

    try:
        order = create_order(db=db, order=order_in)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    if order is None:
        raise HTTPException(status_code=404, detail="Unable to create order")

    # Convert to Pydantic response model to avoid DetachedInstanceError
    order_response = OrderResponse.model_validate(order)

    # Store in cache for idempotency if key provided
    if idempotency_key:
        idempotency_cache[idempotency_key] = order_response

    return order_response


@router.get("/", response_model=List[OrderResponse])
def list_orders(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)) -> List[OrderResponse]:
    return get_orders(db, skip=skip, limit=limit)


@router.get("/{order_id}", response_model=OrderResponse)
def get_order_endpoint(order_id: int, db: Session = Depends(get_db)) -> OrderResponse:
    order = get_order(db, order_id)
    if order is None:
        raise HTTPException(status_code=404, detail="Order not found")
    return order
