"""Integration tests for Microservices Order Platform."""
from fastapi.testclient import TestClient
from src.services import INVENTORY, app

client = TestClient(app)


def test_order_flow_and_stock_guard():
    INVENTORY["sku-101"] = 5
    r1 = client.post("/orders", json={"user_id": 1, "sku": "sku-101", "qty": 2})
    assert r1.status_code == 201
    r2 = client.post("/orders", json={"user_id": 1, "sku": "sku-202", "qty": 1})
    assert r2.status_code == 409
