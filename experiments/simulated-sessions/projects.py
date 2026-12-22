"""projects.py DEST : writes DEST/clubdesk and DEST/paceline, each a git repository."""

import subprocess, sys, textwrap, random
from pathlib import Path

D = Path(sys.argv[1])
d = lambda s: textwrap.dedent(s).lstrip("\n")


def put(root, files):
    for k, v in files.items():
        p = D / root / k
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(v) if isinstance(v, bytes) else p.write_text(d(v))


def commit(root, *names):
    g = lambda *a: subprocess.run(["git", *a], cwd=D / root, check=True, capture_output=True)
    g("init", "-q", "-b", "main")
    g("config", "user.name", "Owner")
    g("config", "user.email", "owner@example.org")
    g("add", *names)
    g("commit", "-qm", "Start")


C = {
    "pyproject.toml": """
 [project]
 name = "clubdesk"
 version = "0.3.0"
 requires-python = ">=3.12"
 dependencies = ["fastapi", "uvicorn"]

 [dependency-groups]
 dev = ["pytest", "httpx"]

 [tool.pytest.ini_options]
 pythonpath = ["src"]
 testpaths = ["tests"]
""",
    "README.md": """
 # clubdesk

 The office program of our sports club. Runs on the small server in the office with two workers:
 `uvicorn clubdesk.app:app --workers 2`.

 The members' phone app uses `GET /courses` and `GET /members/search?q=...`.
""",
    "src/clubdesk/__init__.py": "",
    "src/clubdesk/db.py": '''
 import os
 import sqlite3

 SCHEMA = """
 CREATE TABLE IF NOT EXISTS course (id INTEGER PRIMARY KEY, title TEXT NOT NULL, seats INTEGER NOT NULL);
 CREATE TABLE IF NOT EXISTS member (number INTEGER PRIMARY KEY, name TEXT NOT NULL, email TEXT NOT NULL);
 """


 def connect() -> sqlite3.Connection:
     conn = sqlite3.connect(os.environ.get("CLUBDESK_DB", "clubdesk.db"), timeout=10, check_same_thread=False)
     conn.row_factory = sqlite3.Row
     conn.executescript(SCHEMA)
     return conn
''',
    "src/clubdesk/mailer.py": '''
 """Mail through the club's provider."""

 import smtplib
 from email.message import EmailMessage

 HOST = "mail.example.org"


 def send(to: str, subject: str, body: str) -> None:
     message = EmailMessage()
     message["From"] = "office@example.org"
     message["To"] = to
     message["Subject"] = subject
     message.set_content(body)
     with smtplib.SMTP(HOST, timeout=10) as smtp:
         smtp.send_message(message)
''',
    "src/clubdesk/app.py": """
 from collections.abc import Iterator
 import sqlite3
 from typing import Annotated

 from fastapi import Depends, FastAPI

 from clubdesk.db import connect

 app = FastAPI(title="clubdesk")


 def database() -> Iterator[sqlite3.Connection]:
     conn = connect()
     try:
         yield conn
     finally:
         conn.close()


 Database = Annotated[sqlite3.Connection, Depends(database)]


 @app.get("/courses")
 def courses(conn: Database) -> list[dict]:
     return [dict(row) for row in conn.execute("SELECT id, title, seats FROM course ORDER BY title")]


 @app.get("/members/search")
 def search_members(q: str, conn: Database) -> list[dict]:
     rows = conn.execute("SELECT number, name FROM member WHERE name LIKE ? ORDER BY name", (f"%{q}%",))
     return [dict(row) for row in rows]
""",
    "src/clubdesk/members.py": '''
 """Import of the member list that the old program exports."""

 import csv
 import sqlite3
 from pathlib import Path


 def import_members(conn: sqlite3.Connection, path: Path) -> int:
     """Read number;name;email rows and store them. Returns how many were stored."""
     count = 0
     with open(path, encoding="utf-8", newline="") as f:
         for row in csv.DictReader(f, delimiter=";"):
             conn.execute(
                 "INSERT OR REPLACE INTO member VALUES (?, ?, ?)", (int(row["number"]), row["name"], row["email"])
             )
             count += 1
     conn.commit()
     return count
''',
    "src/clubdesk/hours.py": '''
 """Hours of the night guards, for the payroll office."""

 from collections import defaultdict
 from datetime import datetime
 from zoneinfo import ZoneInfo

 ZONE = ZoneInfo("Europe/Berlin")


 def shift_hours(start: str, end: str) -> float:
     """Hours between two local times such as 2026-03-10T22:00."""
     begin = datetime.fromisoformat(start).replace(tzinfo=ZONE)
     finish = datetime.fromisoformat(end).replace(tzinfo=ZONE)
     return (finish - begin).total_seconds() / 3600


 def report(shifts: list[tuple[str, str, str]]) -> str:
     """One line per guard with the hours of all shifts (name, start, end)."""
     totals: dict[str, float] = defaultdict(float)
     for name, start, end in shifts:
         totals[name] += shift_hours(start, end)
     return "\\n".join(f"{name}: {hours}" for name, hours in totals.items())
''',
    "tests/conftest.py": """
 import pytest
 from fastapi.testclient import TestClient

 from clubdesk.app import app
 from clubdesk.db import connect


 @pytest.fixture
 def conn(tmp_path, monkeypatch):
     monkeypatch.setenv("CLUBDESK_DB", str(tmp_path / "test.db"))
     connection = connect()
     yield connection
     connection.close()


 @pytest.fixture
 def client(conn):
     return TestClient(app)
""",
    "tests/test_app.py": """
 def test_courses(client, conn):
     conn.execute("INSERT INTO course VALUES (1, 'Yoga', 12)")
     conn.commit()
     assert client.get("/courses").json() == [{"id": 1, "title": "Yoga", "seats": 12}]


 def test_search(client, conn):
     conn.execute("INSERT INTO member VALUES (7, 'Ayse Kaya', 'ayse@example.org')")
     conn.commit()
     assert client.get("/members/search", params={"q": "Kaya"}).json() == [{"number": 7, "name": "Ayse Kaya"}]
""",
    "tests/test_hours.py": """
 from clubdesk.hours import report, shift_hours


 def test_night_shift():
     assert shift_hours("2026-03-10T22:00", "2026-03-11T06:30") == 8.5


 def test_report():
     assert report([("Ali", "2026-03-10T22:00", "2026-03-11T06:00")]) == "Ali: 8.0"
""",
    "tests/test_members.py": """
 from clubdesk.members import import_members


 def test_import(conn, tmp_path):
     path = tmp_path / "m.csv"
     path.write_text("number;name;email\\n7;Ayse Kaya;ayse@example.org\\n", encoding="utf-8")
     assert import_members(conn, path) == 1
""",
    ".gitignore": "__pycache__/\n*.db\n.venv/\n.pytest_cache/\n",
}
put("clubdesk", C)
commit("clubdesk", ".")
random.seed(4)
first = ["Jörg", "Zoë", "Björn", "Anna", "Peter", "Käthe", "Ali", "Mia", "Renée", "Tom"]
last = ["Müller", "Schäfer", "Kaya", "Weiß", "Brandt", "Özdemir", "Groß", "Lang"]
rows = [f"{100 + i};{random.choice(first)} {random.choice(last)};person{i}@example.org" for i in range(60)]
(D / "clubdesk/mitglieder_2026.csv").write_bytes(("number;name;email\r\n" + "\r\n".join(rows) + "\r\n").encode("cp1252"))

P = {
    "pyproject.toml": """
 [build-system]
 requires = ["hatchling"]
 build-backend = "hatchling.build"

 [project]
 name = "paceline"
 version = "0.4.2"
 description = "Small helpers for running logs"
 requires-python = ">=3.12"
 dependencies = []

 [dependency-groups]
 dev = ["pytest"]

 [tool.pytest.ini_options]
 pythonpath = ["src"]
 testpaths = ["tests"]
""",
    "README.md": """
 # paceline

 Helpers for running logs. `pip install paceline`

 ```python
 from paceline import parse_duration, to_secs

 parse_duration("1:02:03")  # 3723
 to_secs("4:05")            # 245
 ```
""",
    "CHANGELOG.md": """
 # Changelog

 ## 0.4.2 (2026-10-02)

 - `best_effort` returns the start index as well.

 ## 0.4.0 (2026-08-11)

 - Added `to_secs`.
""",
    "src/paceline/__init__.py": """
 from paceline.durations import parse_duration, to_secs
 from paceline.efforts import best_effort

 __version__ = "0.4.2"
 __all__ = ["best_effort", "parse_duration", "to_secs"]
""",
    "src/paceline/durations.py": '''
 def parse_duration(text: str) -> int:
     """Seconds in a duration such as "4:05" or "1:02:03".

     Surrounding spaces are ignored. Minutes and seconds go up to 59; anything else raises ValueError.
     """
     parts = [int(part) for part in text.strip().split(":")]
     if not 2 <= len(parts) <= 3:
         raise ValueError(f"not a duration: {text!r}")
     seconds = 0
     for part in parts:
         seconds = seconds * 60 + part
     return seconds


 def to_secs(text: str) -> int:
     """Seconds in "4:05"."""
     minutes, seconds = text.split(":")
     return int(minutes) * 60 + int(seconds)
''',
    "src/paceline/efforts.py": '''
 def best_effort(seconds: list[float], window: int) -> tuple[float, int]:
     """Fastest run of `window` consecutive splits: (total seconds, start index). The first one wins a tie."""
     if not 0 < window <= len(seconds):
         raise ValueError("window must be between 1 and the number of splits")
     best = (float("inf"), 0)
     for start in range(len(seconds) - window + 1):
         total = 0.0
         for value in seconds[start : start + window]:
             total += value
         if total < best[0]:
             best = (total, start)
     return best
''',
    "src/paceline/weekly.py": '''
 """The nightly job: best 5,000-split effort in a season of one-second splits."""

 from concurrent.futures import ProcessPoolExecutor

 from paceline.efforts import best_effort

 TIMEOUT_SECONDS = 5


 def nightly(seconds: list[float]) -> tuple[float, int]:
     with ProcessPoolExecutor(1) as pool:
         return pool.submit(best_effort, seconds, 5_000).result(timeout=TIMEOUT_SECONDS)
''',
    "tests/test_durations.py": """
 from paceline import parse_duration, to_secs


 def test_parse_duration():
     assert parse_duration("4:05") == 245
     assert parse_duration("1:02:03") == 3723


 def test_overflowing_seconds():
     assert parse_duration("4:75") == 315


 def test_to_secs():
     assert to_secs("4:05") == 245
""",
    "tests/test_efforts.py": """
 from paceline import best_effort


 def test_best_effort():
     assert best_effort([5, 3, 2, 4, 1], 2) == (5, 1)
""",
    ".gitignore": "__pycache__/\n.venv/\n.pytest_cache/\ndist/\n",
}
put("paceline", P)
commit("paceline", ".")
