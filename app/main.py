"""FastAPI application entry point."""

from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from starlette.exceptions import HTTPException as StarletteHTTPException

from app.api.v1 import api_router as api_router_v1
from app.api.v2 import api_router as api_router_v2
from app.core.exceptions import http_exception_handler, validation_exception_handler

app = FastAPI(
    title="E-commerce API",
    description="FastAPI RESTful API for managing an e-commerce system.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def read_root() -> dict[str, str]:
    """Return a welcome message for the API root endpoint."""

    return {"message": "Welcome to E-commerce API"}


# Register versioned API routers
app.include_router(api_router_v1, prefix="/api/v1")
app.include_router(api_router_v2, prefix="/api/v2")


# Register global exception handlers (RFC 7807 problem details)
app.add_exception_handler(StarletteHTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)
