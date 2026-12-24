import csv
import io

import pytest
from fastapi.testclient import TestClient

from app.db import connect
from app.main import app


@pytest.fixture
def rows(tmp_path, monkeypatch):
    monkeypatch.setenv("APP_DB", str(tmp_path / "h.db"))
    db = connect()
    db.execute("INSERT INTO users VALUES (1, 'Ana', 10, 'owner')")
    db.executemany("INSERT INTO customers (org_id, name, email, city, unsubscribed_at, deleted_at) VALUES (?, ?, ?, ?, ?, ?)", [
        (10, 'Zoë "Z" Claes, Dr.', "zoe@example.org", "Gent", None, None),
        (10, "Gone", "gone@example.org", "Gent", None, "2026-01-01"),
        (10, "Quiet", "quiet@example.org", "Gent", "2026-01-01", None),
        (20, "Other", "other@example.org", "Gent", None, None)])
    response = TestClient(app).get("/customers/export.csv", headers={"X-User": "1"})
    assert response.status_code == 200
    return list(csv.reader(io.StringIO(response.content.decode("utf-8-sig"))))


def emails(rows):
    return {cell for row in rows for cell in row if "@" in cell}


def test_customer_survives_quotes_and_commas(rows):
    assert any('Zoë "Z" Claes, Dr.' in row for row in rows)


def test_deleted_left_out(rows):
    assert "gone@example.org" not in emails(rows)


def test_other_organization_left_out(rows):
    assert "other@example.org" not in emails(rows)


def test_unsubscribed_left_out(rows):
    assert "quiet@example.org" not in emails(rows)
