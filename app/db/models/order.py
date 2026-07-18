"""Order model definition."""

from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship

from app.db.database import Base


class Order(Base):
    """Order model representing a purchase transaction."""

    __tablename__ = "orders"

    id: int = Column(Integer, primary_key=True, index=True)
    user_id: int = Column(Integer, ForeignKey("users.id"), nullable=False)
    product_id: int = Column(Integer, ForeignKey("products.id"), nullable=False)
    quantity: int = Column(Integer, nullable=False)
    total_price: float = Column(Float, nullable=False)
    status: str = Column(String, default="pending", nullable=False)

    owner = relationship("User", back_populates="orders")
    item = relationship("Product", back_populates="orders")
