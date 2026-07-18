"""Product Pydantic schemas."""

from pydantic import BaseModel, ConfigDict


class ProductBase(BaseModel):
    """Base schema for product data."""

    name: str
    description: str
    price: float
    stock_quantity: int


class ProductCreate(ProductBase):
    """Schema for creating a product."""


class ProductResponse(ProductBase):
    """Schema for returning product data."""

    model_config = ConfigDict(from_attributes=True)

    id: int
