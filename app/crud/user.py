"""CRUD operations for users."""

from sqlalchemy.orm import Session

from app.db import models
from app.schemas.user import UserCreate


def get_user(db: Session, user_id: int) -> models.User | None:
    """Return a user by primary key."""

    return db.query(models.User).filter(models.User.id == user_id).first()


def get_user_by_email(db: Session, email: str) -> models.User | None:
    """Return a user by email."""

    return db.query(models.User).filter(models.User.email == email).first()


def get_users(db: Session, skip: int = 0, limit: int = 100) -> list[models.User]:
    """Return a paginated list of users."""

    return db.query(models.User).offset(skip).limit(limit).all()


def create_user(db: Session, user: UserCreate) -> models.User:
    """Create and persist a new user."""

    db_user = models.User(
        email=user.email,
        hashed_password=f"hashed{user.password}",
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user
