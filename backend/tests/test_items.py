from fastapi.testclient import TestClient
from backend.app.main import app

client = TestClient(app)


def test_list_items_returns_list():
    response = client.get("/items")
    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_create_item_valid():
    response = client.post("/items", json={"name": "Thingamajig", "price": 12.50})
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Thingamajig"
    assert data["price"] == 12.50


def test_create_item_blank_name_rejected():
    # Expects 422 — will FAIL until items_service.py validates the name
    response = client.post("/items", json={"name": "", "price": 5.00})
    assert response.status_code == 422


def test_create_item_negative_price_rejected():
    # Expects 422 — will FAIL until items_service.py validates the price
    response = client.post("/items", json={"name": "Bad", "price": -1.00})
    assert response.status_code == 422
