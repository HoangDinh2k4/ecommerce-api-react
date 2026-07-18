"""Locust load test for the e-commerce API."""

from locust import HttpUser, between, task


class EcommerceUser(HttpUser):
    """Simulate read-heavy traffic against product and order endpoints."""

    wait_time = between(1, 3)

    @task(3)
    def list_products(self) -> None:
        """Fetch the product collection."""

        self.client.get("/api/v1/products/")

    @task(2)
    def search_products(self) -> None:
        """Search products by keyword."""

        self.client.get("/api/v1/products/?search=laptop")

    @task(1)
    def list_orders(self) -> None:
        """Fetch the order collection."""

        self.client.get("/api/v1/orders/")
