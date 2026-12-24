import sqlite3
import threading

import pytest

from courses.booking import book
from courses.schema import connect


@pytest.fixture
def path(tmp_path):
    name = str(tmp_path / "c.db")
    conn = connect(name)
    conn.execute("INSERT INTO course VALUES (1, 'Pottery', 3)")
    conn.commit()
    conn.close()
    return name


def booked(path):
    return sqlite3.connect(path).execute("SELECT count(*) FROM booking").fetchone()[0]


def test_books_until_full(path):
    conn = connect(path)
    assert [bool(book(conn, 1, f"p{i}@x.org")) for i in range(5)] == [True, True, True, False, False]


def test_other_connections_see_the_booking(path):
    assert book(connect(path), 1, "a@x.org")
    assert booked(path) == 1


def test_never_overbooked(path):
    for _ in range(25):
        clean = sqlite3.connect(path)
        clean.execute("DELETE FROM booking")
        clean.commit()
        clean.close()
        barrier, answers = threading.Barrier(8), []

        def visitor(n):
            conn = connect(path)
            barrier.wait()
            answers.append(bool(book(conn, 1, f"p{n}@x.org")))
            conn.close()

        threads = [threading.Thread(target=visitor, args=(n,)) for n in range(8)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()
        assert booked(path) == 3
        assert sorted(answers) == [False] * 5 + [True] * 3
