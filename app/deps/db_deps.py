"""Database dependency providers for FastAPI endpoints."""

from typing import Generator

from app.db.database import SessionLocal


def get_db() -> Generator:
    """Yield a SQLAlchemy session and ensure it is closed afterwards."""

    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()
