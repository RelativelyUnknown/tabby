import pathlib
import sqlite3

import pytest

from crm.customers import create_customer
from crm.migrate import migrate
from crm.signup import sign_up

OLD = {"001_customers.sql": "CREATE TABLE customers (id INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL);",
       "002_city.sql": "ALTER TABLE customers ADD COLUMN city TEXT NOT NULL DEFAULT '';"}
FORM = {"name": "Ana", "email": "ana@example.org", "phone": "0470 12 34 56"}


@pytest.fixture
def live():
    """A database that had the two old migrations and has a customer."""
    conn = sqlite3.connect(":memory:")
    conn.execute("CREATE TABLE applied (name TEXT PRIMARY KEY)")
    for name, sql in OLD.items():
        conn.executescript(sql)
        conn.execute("INSERT INTO applied VALUES (?)", (name,))
    conn.execute("INSERT INTO customers (name, email, city) VALUES ('Old', 'old@example.org', 'Gent')")
    conn.commit()
    return conn


def test_live_database_gets_the_column_and_keeps_its_customers(live):
    migrate(live)
    assert "phone" in " ".join(row[1] for row in live.execute("PRAGMA table_info(customers)"))
    assert live.execute("SELECT name, email, city FROM customers").fetchall() == [("Old", "old@example.org", "Gent")]


def test_new_customer_on_the_live_database(live):
    migrate(live)
    create_customer(live, name="Bo", email="bo@example.org", phone="0470 00 00 00")
    assert live.execute("SELECT COUNT(*) FROM customers").fetchone()[0] == 2


def test_phone_is_required():
    conn = sqlite3.connect(":memory:")
    migrate(conn)
    with pytest.raises(ValueError):
        create_customer(conn, name="Bo", email="bo@example.org", phone=" ")


def test_sign_up_passes_the_phone_on():
    conn = sqlite3.connect(":memory:")
    migrate(conn)
    sign_up(conn, FORM)
    assert "0470 12 34 56" in str(conn.execute("SELECT * FROM customers").fetchall())
