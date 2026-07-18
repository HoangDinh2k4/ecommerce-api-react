"""Order Pydantic schemas."""

from pydantic import BaseModel, ConfigDict


class OrderBase(BaseModel):
    """Base schema for order data."""

    product_id: int
    quantity: int


class OrderCreate(OrderBase):
    """Schema for creating an order."""

    user_id: int


class OrderResponse(OrderBase):
    """Schema for returning order data."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    user_id: int
    total_price: float
    status: str
