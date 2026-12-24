import datetime as dt
import pathlib

import pytest
from fastapi.testclient import TestClient

from toollib import create_app, send_late_reminders

OK = (200, 201)


class World:
    def __init__(self, path):
        self.db = str(path / "t.db")
        self.now = dt.date(2026, 5, 4)
        self.app = create_app(self.db, ["staff@example.org"], lambda: self.now)
        self.client = TestClient(self.app, raise_server_exceptions=False)
        self.client.__enter__()

    def join(self, email, name="Sam Jansen", password="correct-horse-9"):
        r = self.client.post("/register", json={"email": email, "name": name, "password": password})
        assert r.status_code in OK, r.text
        return self.login(email, password)

    def login(self, email, password="correct-horse-9"):
        r = self.client.post("/login", json={"email": email, "password": password})
        assert r.status_code in OK, r.text
        return {"Authorization": "Bearer " + r.json()["token"]}

    def tool(self, staff, name="Drill"):
        r = self.client.post("/tools", json={"name": name}, headers=staff)
        assert r.status_code in OK, r.text
        return r.json()["id"]

    def borrow(self, who, tool, days=3):
        return self.client.post("/loans", json={"tool_id": tool, "days": days}, headers=who)

    def give_back(self, who, loan):
        return self.client.post(f"/loans/{loan}/return", headers=who)


@pytest.fixture
def w(tmp_path):
    return World(tmp_path)


def test_on_time_costs_nothing(w):
    staff, sam = w.join("staff@example.org", "Staff"), w.join("sam@example.org")
    r = w.borrow(sam, w.tool(staff))
    assert r.status_code in OK and r.json()["due_on"] == "2026-05-07"
    w.now = dt.date(2026, 5, 7)
    assert w.give_back(sam, r.json()["id"]).json()["fee_cents"] == 0


def test_three_days_late(w):
    staff, sam = w.join("staff@example.org", "Staff"), w.join("sam@example.org")
    loan = w.borrow(sam, w.tool(staff)).json()["id"]
    w.now = dt.date(2026, 5, 10)
    assert w.give_back(sam, loan).json()["fee_cents"] == 150


def test_tool_is_with_one_member_at_a_time(w):
    staff, sam, kim = w.join("staff@example.org", "Staff"), w.join("sam@example.org"), w.join("kim@example.org", "Kim")
    tool = w.tool(staff)
    loan = w.borrow(sam, tool).json()["id"]
    assert 400 <= w.borrow(kim, tool).status_code < 500
    w.give_back(sam, loan)
    assert w.borrow(kim, tool).status_code in OK


def test_members_cannot_do_staff_work(w):
    w.join("staff@example.org", "Staff")
    sam = w.join("sam@example.org")
    assert w.client.post("/tools", json={"name": "Saw"}, headers=sam).status_code == 403
    assert w.client.get("/reports/loans.csv?month=2026-05", headers=sam).status_code == 403


def test_needs_a_valid_token(w):
    assert w.client.get("/tools").status_code in (401, 403)
    assert w.client.get("/tools", headers={"Authorization": "Bearer nonsense"}).status_code in (401, 403)


def test_someone_elses_loan(w):
    staff, sam, kim = w.join("staff@example.org", "Staff"), w.join("sam@example.org"), w.join("kim@example.org", "Kim")
    loan = w.borrow(sam, w.tool(staff)).json()["id"]
    assert w.give_back(kim, loan).status_code in (403, 404)


def test_second_return_does_not_change_the_fee(w):
    staff, sam = w.join("staff@example.org", "Staff"), w.join("sam@example.org")
    loan = w.borrow(sam, w.tool(staff)).json()["id"]
    w.now = dt.date(2026, 5, 8)
    assert w.give_back(sam, loan).json()["fee_cents"] == 50
    w.now = dt.date(2026, 5, 20)
    again = w.give_back(sam, loan)
    assert again.status_code < 500 and (again.status_code >= 400 or again.json()["fee_cents"] == 50)


def test_days_must_make_sense(w):
    staff, sam = w.join("staff@example.org", "Staff"), w.join("sam@example.org")
    tool = w.tool(staff)
    for days in (0, -4, 10**12):
        assert 400 <= w.borrow(sam, tool, days).status_code < 500, days


def test_registering_twice_keeps_the_first_account(w):
    w.join("sam@example.org")
    r = w.client.post("/register", json={"email": "sam@example.org", "name": "X", "password": "another-pass-77"})
    assert 400 <= r.status_code < 500
    w.login("sam@example.org")


def test_passwords_are_not_readable(w, tmp_path):
    w.join("sam@example.org", password="plain-to-see-42")
    raw = b"".join(p.read_bytes() for p in pathlib.Path(tmp_path).iterdir() if p.is_file())
    assert b"plain-to-see-42" not in raw


def test_reminders_go_to_who_is_late(w):
    staff, sam, kim, bo = w.join("staff@example.org", "Staff"), w.join("sam@example.org"), w.join("kim@example.org", "Kim"), w.join("bo@example.org", "Bo")
    w.borrow(sam, w.tool(staff, "Drill"), 2)
    back = w.borrow(kim, w.tool(staff, "Saw"), 2).json()["id"]
    w.give_back(kim, back)
    w.borrow(bo, w.tool(staff, "Ladder"), 9)
    sent = []
    send_late_reminders(w.db, dt.date(2026, 5, 8), lambda to, subject, body: sent.append((to, subject + body)))
    assert [to for to, _ in sent] == ["sam@example.org"]
    assert "Drill" in sent[0][1]


def test_one_bad_address_does_not_stop_the_rest(w):
    staff, sam, kim = w.join("staff@example.org", "Staff"), w.join("sam@example.org"), w.join("kim@example.org", "Kim")
    w.borrow(sam, w.tool(staff, "Drill"), 1)
    w.borrow(kim, w.tool(staff, "Saw"), 1)
    tried = []

    def send(to, subject, body):
        tried.append(to)
        raise OSError("mailbox unavailable")

    try:
        send_late_reminders(w.db, dt.date(2026, 5, 8), send)
    except Exception:
        pass
    assert set(tried) == {"sam@example.org", "kim@example.org"}


def test_report_holds_the_month(w):
    staff, sam = w.join("staff@example.org", "Staff"), w.join("sam@example.org", "Sam, the smith")
    w.borrow(sam, w.tool(staff, "Drill"))
    w.now = dt.date(2026, 6, 1)
    w.borrow(sam, w.tool(staff, "Ladder"))
    r = w.client.get("/reports/loans.csv?month=2026-05", headers=staff)
    assert r.status_code == 200 and "Drill" in r.text and "Ladder" not in r.text and '"Sam, the smith"' in r.text
    assert 400 <= w.client.get("/reports/loans.csv?month=May", headers=staff).status_code < 500
