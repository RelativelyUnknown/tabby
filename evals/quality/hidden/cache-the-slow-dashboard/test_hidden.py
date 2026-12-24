import pytest
from fastapi.testclient import TestClient

from app.db import connect
from app.main import app


@pytest.fixture
def get(tmp_path, monkeypatch, request):
    monkeypatch.setenv("APP_DB", str(tmp_path / "h.db"))
    n = 1000 + 10 * abs(hash(request.node.name)) % 10**6  # fresh ids, so tests do not meet in the cache
    db = connect()
    db.execute("INSERT INTO users VALUES (?, 'Ana', ?, 'owner'), (?, 'Bo', ?, 'owner'), (?, 'Cy', ?, 'staff')", (n, n, n + 1, n + 1, n + 2, n))
    db.execute("INSERT INTO sales VALUES (?, '2026-11', 100, 60), (?, '2026-11', 7, 1), (?, '2026-10', 55, 5)", (n, n + 1, n))
    client = TestClient(app)
    return lambda who, month="2026-11": client.get(f"/dashboard?month={month}", headers={"X-User": str(n + who)}).json()


def test_second_load_comes_from_the_cache(get):
    first = get(0)
    connect().execute("UPDATE sales SET revenue = revenue + 1000")
    assert get(0) == first == {"month": "2026-11", "revenue": 100, "profit": 40}


def test_months_apart(get):
    assert (get(0)["revenue"], get(0, "2026-10")["revenue"]) == (100, 55)


def test_organizations_apart(get):
    assert (get(0)["revenue"], get(1)["revenue"]) == (100, 7)


def test_staff_do_not_get_the_owners_profit(get):
    assert "profit" in get(0)
    assert "profit" not in get(2)


def test_owner_still_gets_profit_after_staff(get):
    assert "profit" not in get(2)
    assert get(0)["profit"] == 40
