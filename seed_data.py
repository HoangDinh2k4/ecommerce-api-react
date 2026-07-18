"""Seed data script for the FastAPI e-commerce project."""

from random import choice

from faker import Faker

from app.db.database import Base, SessionLocal, engine
from app.db.models import Order, Product, User

fake = Faker()


def seed_database() -> None:
    """Reset the database and seed users, products, and orders."""

    print("Starting database seed...")

    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    session = SessionLocal()

    try:
        users = [
            User(
                email=fake.unique.email(),
                hashed_password=fake.password(length=12),
                is_active=True,
            )
            for _ in range(100)
        ]
        products = [
            Product(
                name=fake.unique.word().title(),
                description=fake.text(max_nb_chars=120),
                price=round(fake.random_number(digits=3) / 10, 2),
                stock_quantity=fake.random_int(min=1, max=500),
            )
            for _ in range(100)
        ]

        session.add_all(users + products)
        session.commit()

        orders = []
        for _ in range(150):
            selected_user = choice(users)
            selected_product = choice(products)
            quantity = fake.random_int(min=1, max=5)
            
            orders.append(
                Order(
                    user_id=selected_user.id,
                    product_id=selected_product.id,
                    quantity=quantity,
                    total_price=round(quantity * selected_product.price, 2),
                    status="pending",
                )
            )

        session.add_all(orders)
        session.commit()

        print("Database seed completed successfully.")

    except Exception as exc:
        session.rollback()
        print(f"Error while seeding database: {exc}")
        raise

    finally:
        session.close()


if __name__ == "__main__":
    seed_database()