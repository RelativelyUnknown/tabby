import pathlib
import re
import sqlite3

import pytest

from clubdesk import repositories, services
from clubdesk.exceptions import ClubdeskError

ROOT = pathlib.Path(services.__file__).parent.parent


@pytest.fixture
def c():
    conn = sqlite3.connect(":memory:")
    repositories.create_schema(conn)
    yield conn
    conn.close()


def club(c, places=1, members=4):
    course = repositories.insert_course(c, "Judo", places)
    ids = [repositories.insert_member(c, f"M{i}").id for i in range(members)]
    for m in ids[:places]:
        services.enrol(c, course.id, m)
    return course.id, ids


def test_order(c):
    course, m = club(c)
    assert [services.join_waiting_list(c, course, x) for x in (m[3], m[1])] == [1, 2]
    assert list(services.waiting_list(c, course)) == [m[3], m[1]]


def test_first_gets_the_place(c):
    course, m = club(c)
    services.join_waiting_list(c, course, m[3])
    services.join_waiting_list(c, course, m[1])
    services.cancel(c, course, m[0])
    assert repositories.enrolled_member_ids(c, course) == [m[3]]
    assert list(services.waiting_list(c, course)) == [m[1]]


def test_position_after_the_list_moved(c):
    course, m = club(c)
    services.join_waiting_list(c, course, m[1])
    services.join_waiting_list(c, course, m[2])
    services.cancel(c, course, m[0])
    assert services.join_waiting_list(c, course, m[3]) == 2
    assert list(services.waiting_list(c, course)) == [m[2], m[3]]


def test_refusals(c):
    course, m = club(c)
    services.join_waiting_list(c, course, m[1])
    for bad in ((course, m[1]), (course, m[0]), (course, 999), (999, m[2])):
        with pytest.raises(ClubdeskError):
            services.join_waiting_list(c, *bad)
    assert list(services.waiting_list(c, course)) == [m[1]]


def test_a_course_with_room_has_no_list(c):
    course, m = club(c, places=2, members=3)
    services.cancel(c, course, m[0])
    with pytest.raises(ClubdeskError):
        services.join_waiting_list(c, course, m[2])


def test_lists_are_per_course(c):
    one, m = club(c)
    two, n = club(c)
    services.join_waiting_list(c, one, m[1])
    assert services.join_waiting_list(c, two, n[1]) == 1
    services.cancel(c, two, n[0])
    assert list(services.waiting_list(c, one)) == [m[1]]


def test_the_division_stays():
    assert {p.name for p in ROOT.iterdir() if p.is_dir() and p.name != "__pycache__"} == {"models", "repositories", "services", "validators"}
    sql = re.compile(r"\b(SELECT|INSERT INTO|DELETE FROM|UPDATE \w+ SET)\b")
    assert not [p.name for d in ("services", "validators") for p in (ROOT / d).glob("*.py") if sql.search(p.read_text())]
