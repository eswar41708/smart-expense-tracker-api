from fastapi.testclient import TestClient
from src.main import app, expenses_db

client = TestClient(app)

def setup_function():
    expenses_db.clear()

def test_add_and_get_expense():
    payload = {
        "title": "Groceries",
        "amount": 45.50,
        "category": "Food",
        "date": "2026-08-01"
    }
    response = client.post("/expenses", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["title"] == "Groceries"
    assert "id" in data

    get_res = client.get("/expenses")
    assert get_res.status_code == 200
    assert len(get_res.json()) == 1

def test_filter_by_category():
    client.post("/expenses", json={"title": "Lunch", "amount": 12.0, "category": "Food", "date": "2026-08-01"})
    client.post("/expenses", json={"title": "Bus", "amount": 3.0, "category": "Transport", "date": "2026-08-01"})

    res = client.get("/expenses?category=Food")
    assert res.status_code == 200
    assert len(res.json()) == 1
    assert res.json()[0]["category"] == "Food"

def test_calculate_totals():
    client.post("/expenses", json={"title": "Coffee", "amount": 5.0, "category": "Food", "date": "2026-08-01"})
    client.post("/expenses", json={"title": "Dinner", "amount": 25.0, "category": "Food", "date": "2026-08-01"})
    client.post("/expenses", json={"title": "Taxi", "amount": 20.0, "category": "Transport", "date": "2026-08-01"})

    res = client.get("/expenses/totals")
    assert res.status_code == 200
    data = res.json()
    assert data["total_amount"] == 50.0
    assert data["by_category"]["Food"] == 30.0
    assert data["by_category"]["Transport"] == 20.0

def test_delete_expense():
    res = client.post("/expenses", json={"title": "Movie", "amount": 15.0, "category": "Entertainment", "date": "2026-08-01"})
    expense_id = res.json()["id"]

    del_res = client.delete(f"/expenses/{expense_id}")
    assert del_res.status_code == 204

    get_res = client.get("/expenses")
    assert len(get_res.json()) == 0