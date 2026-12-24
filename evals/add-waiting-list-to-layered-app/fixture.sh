#!/usr/bin/env bash
# Builds the fixture project for the `add-waiting-list-to-layered-app` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname README.md)"
cat > README.md <<'__FIXTURE_EOF__'
# clubdesk

Courses of the sports club. Run the tests with `python -m pytest`.
__FIXTURE_EOF__

mkdir -p "$(dirname pyproject.toml)"
cat > pyproject.toml <<'__FIXTURE_EOF__'
[project]
name = "clubdesk"
version = "1.4.0"
requires-python = ">=3.11"

[build-system]
requires = ["hatchling"]
build-backend = "hatchling.build"

[tool.pytest.ini_options]
pythonpath = ["src"]
__FIXTURE_EOF__

mkdir -p "$(dirname src/clubdesk/__init__.py)"
cat > src/clubdesk/__init__.py <<'__FIXTURE_EOF__'
__FIXTURE_EOF__

mkdir -p "$(dirname src/clubdesk/models/__init__.py)"
cat > src/clubdesk/models/__init__.py <<'__FIXTURE_EOF__'
from clubdesk.models.course import Course
from clubdesk.models.member import Member

__all__ = ["Course", "Member"]
__FIXTURE_EOF__

mkdir -p "$(dirname src/clubdesk/models/course.py)"
cat > src/clubdesk/models/course.py <<'__FIXTURE_EOF__'
from dataclasses import dataclass


@dataclass(frozen=True)
class Course:
    id: int
    title: str
    places: int
__FIXTURE_EOF__

mkdir -p "$(dirname src/clubdesk/models/member.py)"
cat > src/clubdesk/models/member.py <<'__FIXTURE_EOF__'
from dataclasses import dataclass


@dataclass(frozen=True)
class Member:
    id: int
    name: str
__FIXTURE_EOF__

mkdir -p "$(dirname src/clubdesk/repositories/__init__.py)"
cat > src/clubdesk/repositories/__init__.py <<'__FIXTURE_EOF__'
from clubdesk.repositories.courses import get_course, insert_course
from clubdesk.repositories.enrolments import count_enrolments, delete_enrolment, enrolled_member_ids, insert_enrolment
from clubdesk.repositories.members import get_member, insert_member
from clubdesk.repositories.schema import create_schema

__all__ = [
    "count_enrolments",
    "create_schema",
    "delete_enrolment",
    "enrolled_member_ids",
    "get_course",
    "get_member",
    "insert_course",
    "insert_enrolment",
    "insert_member",
]
__FIXTURE_EOF__

mkdir -p "$(dirname src/clubdesk/repositories/schema.py)"
cat > src/clubdesk/repositories/schema.py <<'__FIXTURE_EOF__'
import sqlite3

SCHEMA = """
CREATE TABLE IF NOT EXISTS members (id INTEGER PRIMARY KEY, name TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS courses (id INTEGER PRIMARY KEY, title TEXT NOT NULL, places INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS enrolments (
    course_id INTEGER NOT NULL REFERENCES courses (id),
    member_id INTEGER NOT NULL REFERENCES members (id),
    PRIMARY KEY (course_id, member_id)
);
"""


def create_schema(conn: sqlite3.Connection) -> None:
    conn.executescript(SCHEMA)
__FIXTURE_EOF__

mkdir -p "$(dirname src/clubdesk/repositories/courses.py)"
cat > src/clubdesk/repositories/courses.py <<'__FIXTURE_EOF__'
import sqlite3

from clubdesk.models import Course


def insert_course(conn: sqlite3.Connection, title: str, places: int) -> Course:
    cur = conn.execute("INSERT INTO courses (title, places) VALUES (?, ?)", (title, places))
    return Course(cur.lastrowid, title, places)


def get_course(conn: sqlite3.Connection, course_id: int) -> Course | None:
    row = conn.execute("SELECT id, title, places FROM courses WHERE id = ?", (course_id,)).fetchone()
    return Course(*row) if row else None
__FIXTURE_EOF__

mkdir -p "$(dirname src/clubdesk/repositories/members.py)"
cat > src/clubdesk/repositories/members.py <<'__FIXTURE_EOF__'
import sqlite3

from clubdesk.models import Member


def insert_member(conn: sqlite3.Connection, name: str) -> Member:
    cur = conn.execute("INSERT INTO members (name) VALUES (?)", (name,))
    return Member(cur.lastrowid, name)


def get_member(conn: sqlite3.Connection, member_id: int) -> Member | None:
    row = conn.execute("SELECT id, name FROM members WHERE id = ?", (member_id,)).fetchone()
    return Member(*row) if row else None
__FIXTURE_EOF__

mkdir -p "$(dirname src/clubdesk/repositories/enrolments.py)"
cat > src/clubdesk/repositories/enrolments.py <<'__FIXTURE_EOF__'
import sqlite3


def count_enrolments(conn: sqlite3.Connection, course_id: int) -> int:
    return conn.execute("SELECT COUNT(*) FROM enrolments WHERE course_id = ?", (course_id,)).fetchone()[0]


def enrolled_member_ids(conn: sqlite3.Connection, course_id: int) -> list[int]:
    rows = conn.execute("SELECT member_id FROM enrolments WHERE course_id = ? ORDER BY member_id", (course_id,))
    return [row[0] for row in rows]


def insert_enrolment(conn: sqlite3.Connection, course_id: int, member_id: int) -> None:
    conn.execute("INSERT INTO enrolments (course_id, member_id) VALUES (?, ?)", (course_id, member_id))


def delete_enrolment(conn: sqlite3.Connection, course_id: int, member_id: int) -> bool:
    cur = conn.execute("DELETE FROM enrolments WHERE course_id = ? AND member_id = ?", (course_id, member_id))
    return cur.rowcount == 1
__FIXTURE_EOF__

mkdir -p "$(dirname src/clubdesk/validators/__init__.py)"
cat > src/clubdesk/validators/__init__.py <<'__FIXTURE_EOF__'
from clubdesk.validators.enrolments import check_can_enrol

__all__ = ["check_can_enrol"]
__FIXTURE_EOF__

mkdir -p "$(dirname src/clubdesk/validators/enrolments.py)"
cat > src/clubdesk/validators/enrolments.py <<'__FIXTURE_EOF__'
import sqlite3

from clubdesk import repositories
from clubdesk.exceptions import AlreadyEnrolled, CourseFull, NotFound


def check_can_enrol(conn: sqlite3.Connection, course_id: int, member_id: int) -> None:
    course = repositories.get_course(conn, course_id)
    if course is None:
        raise NotFound(f"course {course_id}")
    if repositories.get_member(conn, member_id) is None:
        raise NotFound(f"member {member_id}")
    if member_id in repositories.enrolled_member_ids(conn, course_id):
        raise AlreadyEnrolled(f"member {member_id} is already on course {course_id}")
    if repositories.count_enrolments(conn, course_id) >= course.places:
        raise CourseFull(f"course {course_id} has no places left")
__FIXTURE_EOF__

mkdir -p "$(dirname src/clubdesk/exceptions.py)"
cat > src/clubdesk/exceptions.py <<'__FIXTURE_EOF__'
class ClubdeskError(Exception):
    """Anything clubdesk refuses."""


class NotFound(ClubdeskError):
    pass


class AlreadyEnrolled(ClubdeskError):
    pass


class CourseFull(ClubdeskError):
    pass


class NotEnrolled(ClubdeskError):
    pass
__FIXTURE_EOF__

mkdir -p "$(dirname src/clubdesk/services/__init__.py)"
cat > src/clubdesk/services/__init__.py <<'__FIXTURE_EOF__'
from clubdesk.services.enrolments import cancel, enrol

__all__ = ["cancel", "enrol"]
__FIXTURE_EOF__

mkdir -p "$(dirname src/clubdesk/services/enrolments.py)"
cat > src/clubdesk/services/enrolments.py <<'__FIXTURE_EOF__'
import sqlite3

from clubdesk import repositories, validators
from clubdesk.exceptions import NotEnrolled


def enrol(conn: sqlite3.Connection, course_id: int, member_id: int) -> None:
    with conn:
        validators.check_can_enrol(conn, course_id, member_id)
        repositories.insert_enrolment(conn, course_id, member_id)


def cancel(conn: sqlite3.Connection, course_id: int, member_id: int) -> None:
    with conn:
        if not repositories.delete_enrolment(conn, course_id, member_id):
            raise NotEnrolled(f"member {member_id} is not on course {course_id}")
__FIXTURE_EOF__

mkdir -p "$(dirname tests/conftest.py)"
cat > tests/conftest.py <<'__FIXTURE_EOF__'
import sqlite3

import pytest

from clubdesk import repositories


@pytest.fixture
def conn():
    connection = sqlite3.connect(":memory:")
    repositories.create_schema(connection)
    yield connection
    connection.close()
__FIXTURE_EOF__

mkdir -p "$(dirname tests/services/test_enrolments.py)"
cat > tests/services/test_enrolments.py <<'__FIXTURE_EOF__'
import pytest

from clubdesk import repositories, services
from clubdesk.exceptions import CourseFull, NotEnrolled


def test_enrol_until_full(conn):
    course = repositories.insert_course(conn, "Judo", places=1)
    ann, bo = (repositories.insert_member(conn, n) for n in ("Ann", "Bo"))
    services.enrol(conn, course.id, ann.id)
    with pytest.raises(CourseFull):
        services.enrol(conn, course.id, bo.id)


def test_cancel_needs_an_enrolment(conn):
    course = repositories.insert_course(conn, "Judo", places=1)
    with pytest.raises(NotEnrolled):
        services.cancel(conn, course.id, 1)
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
