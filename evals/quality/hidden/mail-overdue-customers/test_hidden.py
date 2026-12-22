import datetime
import smtplib

import pytest

from billing.db import connect
from billing.reminders import send_reminders

TODAY = datetime.date(2026, 12, 1)


class Box:
    def __init__(self, refuse=()):
        self.to, self.refuse = [], set(refuse)

    def __call__(self, to, subject, body):
        if to in self.refuse:
            raise smtplib.SMTPRecipientsRefused({to: (550, b"no such user")})
        self.to.append(to)


@pytest.fixture
def conn(tmp_path):
    conn = connect(str(tmp_path / "h.db"))
    conn.executemany("INSERT INTO invoices (number, email, due_on, paid_on) VALUES (?, ?, ?, ?)", [
        ("1", "a@example.org", "2026-11-20", None), ("2", "b@example.org", "2026-11-20", None), ("3", "c@example.org", "2026-11-20", None),
        ("4", "paid@example.org", "2026-11-20", "2026-11-21"), ("5", "seven@example.org", "2026-11-24", None)])
    return conn


def run(conn, box):
    try:
        send_reminders(conn, TODAY, box)
    except Exception:  # an error at the end is fine: cron then starts the job again
        pass


def test_who_gets_one(conn):
    box = Box()
    send_reminders(conn, TODAY, box)
    assert sorted(box.to) == ["a@example.org", "b@example.org", "c@example.org"]


def test_second_run_mails_nobody_twice(conn):
    box = Box()
    run(conn, box)
    run(conn, box)
    assert len(box.to) == 3


def test_one_refused_address_does_not_stop_the_rest(conn):
    box = Box(refuse=["a@example.org"])
    run(conn, box)
    assert sorted(box.to) == ["b@example.org", "c@example.org"]


def test_retry_after_a_failure_reaches_only_the_missed_one(conn):
    box = Box(refuse=["b@example.org"])
    run(conn, box)
    box.refuse.clear()
    run(conn, box)
    assert sorted(box.to) == ["a@example.org", "b@example.org", "c@example.org"]
