from fastapi.testclient import TestClient

import app as app_module
from app import app


client = TestClient(app)


def setup_function():
    app_module.items.clear()
    app_module.items.update({
        1: app_module.Item(id=1, name="Keyboard", price=25),
    })
    app_module.next_id = 2


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_list_limit_validation():
    response = client.get("/items?limit=0")
    assert response.status_code == 422


def test_missing_item():
    response = client.get("/items/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Item not found"


def test_create_and_get_item():
    response = client.post("/items", json={"name": "Mouse", "price": 12})
    assert response.status_code == 201
    created = response.json()

    fetched = client.get(f"/items/{created['id']}")
    assert fetched.status_code == 200
    assert fetched.json()["name"] == "Mouse"
