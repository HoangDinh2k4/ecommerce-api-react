"""CRUD operations for products."""

from sqlalchemy.orm import Session

from app.db import models


def get_product(db: Session, product_id: int) -> models.Product | None:
    """Return a product by primary key."""

    return db.query(models.Product).filter(models.Product.id == product_id).first()


def get_products(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    search: str | None = None,
) -> list[models.Product]:
    """Return a paginated list of products with optional name search."""

    query = db.query(models.Product)
    if search:
        query = query.filter(models.Product.name.contains(search))
    return query.offset(skip).limit(limit).all()
