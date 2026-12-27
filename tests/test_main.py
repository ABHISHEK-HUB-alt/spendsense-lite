"""API tests for SpendSense Lite."""
import pytest
from fastapi.testclient import TestClient

import database
from main import app


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "DB_PATH", tmp_path / "test_spendsense.db")
    with TestClient(app) as test_client:
        yield test_client


def sample_expense(**overrides):
    payload = {
        "title": "Coffee",
        "amount": 4.5,
        "category": "Food",
        "expense_date": "2026-12-27",
        "notes": "Morning coffee",
    }
    payload.update(overrides)
    return payload


def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_create_and_list_expense(client):
    created = client.post("/expenses", json=sample_expense())
    assert created.status_code == 201
    assert created.json()["title"] == "Coffee"
    assert created.json()["id"] == 1

    listed = client.get("/expenses")
    assert listed.status_code == 200
    assert len(listed.json()) == 1


def test_filter_expenses_by_category(client):
    client.post("/expenses", json=sample_expense())
    client.post("/expenses", json=sample_expense(title="Bus ticket", category="Travel"))

    response = client.get("/expenses", params={"category": "food"})
    assert response.status_code == 200
    assert len(response.json()) == 1
    assert response.json()[0]["category"] == "Food"


def test_get_update_and_delete_expense(client):
    created = client.post("/expenses", json=sample_expense())
    expense_id = created.json()["id"]

    fetched = client.get(f"/expenses/{expense_id}")
    assert fetched.status_code == 200

    updated = client.put(
        f"/expenses/{expense_id}",
        json=sample_expense(title="Coffee and snack", amount=8.0),
    )
    assert updated.status_code == 200
    assert updated.json()["amount"] == 8.0

    deleted = client.delete(f"/expenses/{expense_id}")
    assert deleted.status_code == 204
    assert client.get(f"/expenses/{expense_id}").status_code == 404


def test_invalid_amount_is_rejected(client):
    response = client.post("/expenses", json=sample_expense(amount=-10))
    assert response.status_code == 422


def test_summary_groups_expenses_by_category(client):
    client.post("/expenses", json=sample_expense())
    client.post("/expenses", json=sample_expense(title="Lunch", amount=10.5))

    response = client.get("/summary")
    assert response.status_code == 200
    body = response.json()
    assert body["total_expenses"] == 2
    assert body["total_amount"] == 15.0
    assert body["categories"][0]["category"] == "Food"
    assert body["categories"][0]["count"] == 2
