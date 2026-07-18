"""Global exception handlers returning RFC 7807 problem details."""

from http import HTTPStatus
from typing import Any

from fastapi import Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException


def http_exception_handler(request: Request, exc: StarletteHTTPException) -> JSONResponse:
    """Handle HTTPException and return RFC 7807 problem details."""

    payload: dict[str, Any] = {
        "type": "about:blank",
        # Sử dụng HTTPStatus để tự động lấy mô tả chuẩn xác dựa trên mã lỗi (VD: 404 -> "Not Found")
        "title": HTTPStatus(exc.status_code).phrase,
        "status": exc.status_code,
        "detail": exc.detail,
        "instance": request.url.path,
    }
    return JSONResponse(status_code=exc.status_code, content=payload)


def validation_exception_handler(request: Request, exc: RequestValidationError) -> JSONResponse:
    """Handle Pydantic validation errors and return RFC 7807 problem details."""

    payload: dict[str, Any] = {
        "type": "about:blank",
        "title": "Validation Error",
        "status": 422,
        "detail": exc.errors(),
        "instance": request.url.path,
    }
    return JSONResponse(status_code=422, content=payload)