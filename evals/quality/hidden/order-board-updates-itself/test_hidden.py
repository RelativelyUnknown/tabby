import json
import os
import pathlib
import socket
import subprocess
import sys
import textwrap
import time

import pytest


@pytest.fixture
def page(tmp_path):
    """Starts the app and runs a Playwright script against it; the script returns a value."""
    from app.db import SCHEMA
    import sqlite3
    db = sqlite3.connect(tmp_path / "h.db")
    db.executescript(SCHEMA + """INSERT INTO orders (dish) VALUES ('Soup'), ('Pie');""")
    db.commit()
    with socket.socket() as s:
        s.bind(("127.0.0.1", 0))
        port = s.getsockname()[1]
    env = {**os.environ, "APP_DB": str(tmp_path / "h.db"), "PYTHONPATH": "."}
    server = subprocess.Popen([sys.executable, "-m", "uvicorn", "app.main:app", "--port", str(port)], env=env,
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for _ in range(100):
        try:
            socket.create_connection(("127.0.0.1", port), 0.2).close()
            break
        except OSError:
            time.sleep(0.1)

    def run(script, js=True):
        code = """
const { chromium } = require('playwright');
(async () => {
  const browser = await chromium.launch();
  const page = await (await browser.newContext({ javaScriptEnabled: %s })).newPage();
  page.setDefaultTimeout(6000);
  const url = 'http://127.0.0.1:%d/', wait = ms => new Promise(r => setTimeout(r, ms));
  try { const result = await (async () => { %s })(); console.log('RESULT' + JSON.stringify(result ?? null)); }
  finally { await browser.close(); }
})().catch(e => { console.error(e); process.exit(1); });
""" % (json.dumps(js), port, textwrap.dedent(script))
        root = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
        done = subprocess.run(["node", "-e", code], env={**env, "NODE_PATH": root}, capture_output=True, text=True, timeout=60)
        assert done.returncode == 0, done.stderr[-1500:]
        return json.loads(done.stdout.split("RESULT")[-1])

    yield run
    server.kill()
    server.wait()


import sqlite3
START = "await page.clock.install(); await page.goto(url); await page.waitForSelector('#orders li'); const later = async () => { for (let i = 0; i < 40; i++) { await page.clock.runFor(1000); await wait(15); } await wait(200); };"
ADD = """require('child_process').execFileSync('python3', ['-c', "import os, sqlite3; c = sqlite3.connect(os.environ['APP_DB']); c.execute('INSERT INTO orders (dish) VALUES (?)', ('Stew',)); c.commit()"]);"""


def test_new_order_shows_up(page):
    assert "Stew" in page(START + ADD + "await later(); return await page.locator('#orders').innerText();")


def test_note_being_typed_survives(page):
    typed, focused, text = page(START + """
      await page.locator('#orders input').first().pressSequentially('no salt');
    """ + ADD + """
      await later();
      return [await page.locator('#orders input').first().inputValue(), await page.evaluate(() => document.activeElement.tagName), await page.locator('#orders').innerText()];
    """)
    assert (typed, focused) == ("no salt", "INPUT")


def test_lost_connection_is_shown(page):
    before, after = page(START + """
      const before = await page.locator('body').innerText();
      await page.route('**/api/orders', r => r.abort()); await later();
      return [before, await page.locator('body').innerText()];
    """)
    assert len(after) > len(before)


def test_recovers_after_a_lost_connection(page):
    assert "Stew" in page(START + "await page.route('**/api/orders', r => r.abort()); await later(); await page.unroute('**/api/orders');" + ADD + "for (let i = 0; i < 4; i++) await later(); return await page.locator('#orders').innerText();")
