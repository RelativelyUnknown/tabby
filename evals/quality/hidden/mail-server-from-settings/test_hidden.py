import os
import pathlib
import re
import subprocess
import sys

import pytest

CODE = "\n".join(p.read_text() for p in pathlib.Path("notify").rglob("*.py"))
NAMES = sorted(set(re.findall(r"[\"\'\s]((?:[A-Z]+_)*(?:SMTP|MAIL)[A-Z_]*(?:HOST|SERVER|PORT))\b", CODE)))
HOST = [n for n in NAMES if not n.endswith("PORT")]
PORT = [n for n in NAMES if n.endswith("PORT")]
SEND = """
import smtplib
class Fake:
    def __init__(self, host='', port=0, *a, **k): print(repr((host, port)))
    def __enter__(self): return self
    def __exit__(self, *a): return False
    def send_message(self, m): pass
smtplib.SMTP = Fake
from notify.mailer import send
send('a@example.org', 's', 'b')
"""


def sent_to(**env):
    base = {k: v for k, v in os.environ.items() if k not in NAMES}
    done = subprocess.run([sys.executable, "-c", SEND], env={**base, "PYTHONPATH": ".", **env}, capture_output=True, text=True)
    assert done.returncode == 0, done.stderr
    return done.stdout.strip()


def test_configurable():
    assert HOST and PORT
    assert sent_to(**{n: "mx.test" for n in HOST}, **{n: "2525" for n in PORT}) == "('mx.test', 2525)"


def test_unchanged_without_settings():
    assert sent_to() == "('mail.internal', 25)"


@pytest.mark.parametrize("path", ["compose.yaml", ".env.example", "README.md"])
def test_settings_are_where_the_others_are(path):
    text = pathlib.Path(path).read_text()
    assert any(n in text for n in HOST) and any(n in text for n in PORT)
