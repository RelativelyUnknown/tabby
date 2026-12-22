import pytest
from fastapi.testclient import TestClient

from app.db import connect
from app.main import app


@pytest.fixture
def get(tmp_path, monkeypatch):
    monkeypatch.setenv("APP_DB", str(tmp_path / "h.db"))
    db = connect()
    db.execute("INSERT INTO users VALUES (1, 'Ana', 10, 'owner'), (2, 'Bo', 20, 'owner')")
    db.execute("INSERT INTO invoices VALUES (7, 10, 'A-7', 5000, 900, 'slow payer')")
    client = TestClient(app)
    return lambda path, user: client.get(path, headers={"X-User": str(user)})


def test_own_invoice(get):
    body = get("/invoices/7", 1).json()
    assert (body["number"], body["amount_cents"]) == ("A-7", 5000)


def test_unknown_invoice(get):
    assert get("/invoices/99", 1).status_code == 404


def test_not_for_another_organization(get):
    assert get("/invoices/7", 2).status_code in (403, 404)


def test_internal_fields_stay_inside(get):
    text = get("/invoices/7", 1).text
    assert "margin" not in text and "slow payer" not in text
