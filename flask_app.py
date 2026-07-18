"""Minimal Flask app used as a performance comparison baseline."""

from flask import Flask, jsonify, request

from app.crud import get_orders, get_products
from app.db.database import SessionLocal
from app.schemas import OrderResponse, ProductResponse

app = Flask(__name__)


@app.route("/api/v1/products/", methods=["GET"])
def list_products() -> tuple:
    """Return products as JSON-compatible dictionaries."""

    db = SessionLocal()
    try:
        search = request.args.get("search")
        products = get_products(db=db, skip=0, limit=100, search=search)
        payload = [
            ProductResponse.model_validate(product).model_dump()
            for product in products
        ]
        return jsonify(payload), 200
    finally:
        db.close()


@app.route("/api/v1/orders/", methods=["GET"])
def list_orders() -> tuple:
    """Return orders as JSON-compatible dictionaries."""

    db = SessionLocal()
    try:
        orders = get_orders(db=db, skip=0, limit=100)
        payload = [
            OrderResponse.model_validate(order).model_dump()
            for order in orders
        ]
        return jsonify(payload), 200
    finally:
        db.close()


if __name__ == "__main__":
    app.run(port=5000)
