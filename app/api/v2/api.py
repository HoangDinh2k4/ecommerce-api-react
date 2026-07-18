"""API router hub for version 2."""

from fastapi import APIRouter

api_router = APIRouter()


@api_router.get("/info")
def get_version_info() -> dict[str, str]:
    """Return basic version information for API v2."""

    return {"version": "v2", "message": "This is API Version 2"}
