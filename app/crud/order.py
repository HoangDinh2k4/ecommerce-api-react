"""CRUD operations for orders."""

from sqlalchemy.orm import Session

from app.db import models
from app.schemas.order import OrderCreate
from app.crud.user import get_user


def get_order(db: Session, order_id: int) -> models.Order | None:
    """Return an order by primary key."""

    return db.query(models.Order).filter(models.Order.id == order_id).first()


def get_orders(db: Session, skip: int = 0, limit: int = 100) -> list[models.Order]:
    """Return a paginated list of orders."""

    return db.query(models.Order).offset(skip).limit(limit).all()


def create_order(db: Session, order: OrderCreate) -> models.Order:
    """Create and persist a new order using `order.user_id`."""

    product = db.query(models.Product).filter(models.Product.id == order.product_id).first()
    if product is None:
        raise ValueError("Product not found")

    if product.stock_quantity < order.quantity:
        raise ValueError("Not enough stock")
    
    user = get_user(db, order.user_id)
    if user is None:
        raise ValueError("User not found")  

    product.stock_quantity -= order.quantity

    db_order = models.Order(
        user_id=order.user_id,
        product_id=order.product_id,
        quantity=order.quantity,
        total_price=round(order.quantity * product.price, 2),
        status="pending",
    )
    db.add_all([db_order, product])
    db.commit()
    db.refresh(db_order)
    return db_order
