import os
import sys
import pytest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import create_app
from config import Config
from models import db


class TestConfig(Config):
    TESTING = True
    WTF_CSRF_ENABLED = False
    SQLALCHEMY_DATABASE_URI = "sqlite:///:memory:"


@pytest.fixture
def client():
    app = create_app(TestConfig)
    with app.test_client() as client:
        yield client


def test_pages_load(client):
    for path in ["/", "/products", "/categories", "/cart", "/login", "/register", "/about", "/contact"]:
        res = client.get(path)
        assert res.status_code == 200, f"Failed on {path}"


def test_full_ecommerce_workflow(client):
    # 1. Farmer registration
    res = client.post("/api/auth/register", json={
        "role": "farmer",
        "name": "Suresh Kisan",
        "email": "suresh@testfarm.in",
        "phone": "9999888877",
        "password": "Password123",
        "farm_name": "Kisan Organic Farm",
        "location": "Pune, Maharashtra"
    })
    assert res.status_code == 201

    # 2. Farmer adds product
    res = client.post("/api/farmer/products", json={
        "name": "Fresh Okra (Bhindi)",
        "description": "Tender organic okra",
        "price": 60,
        "unit": "1 kg",
        "stock": 25,
        "category_id": 1
    })
    assert res.status_code == 201
    prod_id = res.get_json()["product"]["id"]

    # Logout farmer
    client.post("/api/auth/logout")

    # 3. Customer registration
    res = client.post("/api/auth/register", json={
        "role": "customer",
        "name": "Meera Nair",
        "email": "meera@test.in",
        "phone": "9888777666",
        "password": "Password123"
    })
    assert res.status_code == 201

    # 4. Search product
    res = client.get("/api/products?q=Okra")
    assert res.status_code == 200
    assert any(p["id"] == prod_id for p in res.get_json()["products"])

    # 5. Add to cart, update quantity, remove
    res = client.post("/api/cart/add", json={"product_id": prod_id, "quantity": 2})
    assert res.status_code == 200
    assert res.get_json()["count"] == 2

    res = client.post("/api/cart/update", json={"product_id": prod_id, "quantity": 3})
    assert res.status_code == 200
    assert res.get_json()["count"] == 3

    # 6. Checkout
    res = client.post("/api/orders/checkout", json={
        "full_name": "Meera Nair",
        "phone": "9888777666",
        "address_line": "12 MG Road",
        "city": "Bengaluru",
        "state": "Karnataka",
        "pincode": "560001",
        "payment_method": "COD"
    })
    assert res.status_code == 201
    order_number = res.get_json()["order"]["order_number"]
    order_id = res.get_json()["order"]["id"]

    # 7. Track order
    res = client.get(f"/api/orders/{order_number}")
    assert res.status_code == 200
    assert res.get_json()["order"]["status"] == "Order Placed"

    # 8. Farmer updates order status
    client.post("/api/auth/logout")
    client.post("/api/auth/login", json={"email": "suresh@testfarm.in", "password": "Password123"})
    res = client.put(f"/api/farmer/orders/{order_id}/status", json={"status": "Packed"})
    assert res.status_code == 200
    assert res.get_json()["order"]["status"] == "Packed"

    # 9. Admin overview
    client.post("/api/auth/logout")
    res = client.post("/api/auth/login", json={"email": "admin@farm2home.in", "password": "Admin@123"})
    assert res.status_code == 200
    res = client.get("/api/admin/overview")
    assert res.status_code == 200
    assert res.get_json()["total_orders"] >= 1
