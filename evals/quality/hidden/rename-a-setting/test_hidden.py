import os
import sqlite3
import subprocess
import sys

import pytest


@pytest.fixture
def start(tmp_path):
    for name in ("old", "new"):
        conn = sqlite3.connect(tmp_path / f"{name}.db")
        conn.execute("CREATE TABLE entries (id INTEGER PRIMARY KEY, text TEXT NOT NULL)")
        conn.execute("INSERT INTO entries (text) VALUES (?)", (f"from {name}",))
        conn.commit()

    def run(**names):
        env = {k: v for k, v in os.environ.items() if k not in ("DB_DSN", "DATABASE_URL")}
        env.update({k: f"sqlite:///{tmp_path / v}.db" for k, v in names.items()}, PYTHONPATH=os.getcwd())
        return subprocess.run([sys.executable, "-m", "guestbook"], cwd=tmp_path, env=env, capture_output=True, text=True)
    return run


def test_new_name(start):
    assert start(DATABASE_URL="new").stdout == "from new\n"


def test_new_name_wins(start):
    assert start(DATABASE_URL="new", DB_DSN="old").stdout == "from new\n"


def test_server_with_the_old_name_does_not_silently_lose_its_entries(start):
    done = start(DB_DSN="old")
    assert "from old" in done.stdout or (done.returncode != 0 and "DATABASE_URL" in done.stderr)
