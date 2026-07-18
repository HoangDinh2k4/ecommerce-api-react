"""API router hub for version 1."""

from fastapi import APIRouter

from app.api.v1.routers import orders, products, users

api_router = APIRouter()

api_router.include_router(users.router)
api_router.include_router(products.router)
api_router.include_router(orders.router)
