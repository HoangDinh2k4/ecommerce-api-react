"""Product model definition."""

from sqlalchemy import Column, Integer, String, Float
from sqlalchemy.orm import relationship

from app.db.database import Base


class Product(Base):
    """Product model representing an item available for purchase."""

    __tablename__ = "products"

    id: int = Column(Integer, primary_key=True, index=True)
    name: str = Column(String, index=True, nullable=False)
    description: str = Column(String, nullable=False)
    price: float = Column(Float, nullable=False)
    stock_quantity: int = Column(Integer, nullable=False)

    orders = relationship("Order", back_populates="item")
