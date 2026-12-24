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
    db.executescript(SCHEMA + """INSERT INTO photos VALUES (1, 'Beach', 0), (2, 'Forest', 1), (3, 'Harbour', 0);""")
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


OPEN = "await page.goto(url); await page.waitForSelector('#photos li');"
ROWS = "await page.locator('#photos li').evaluateAll(all => all.filter(e => e.offsetParent !== null).map(e => e.innerText.split(' ')[0].trim()))"


def test_gone_at_once_and_really_deleted(page):
    at_once, after = page(OPEN + """
      await page.route('**/api/photos/1', async r => { await wait(1000); await r.continue(); });
      await page.getByRole('button', { name: /Beach/ }).click(); await wait(300);
      const atOnce = %s;
      await wait(1500); await page.reload(); await page.waitForSelector('#photos li');
      return [atOnce, %s];
    """ % (ROWS, ROWS))
    assert at_once == after == ["Forest", "Harbour"]


def test_refused_photo_comes_back(page):
    assert sorted(page(OPEN + "await page.getByRole('button', { name: /Forest/ }).click(); await wait(900); return %s;" % ROWS)) == ["Beach", "Forest", "Harbour"]


def test_photo_comes_back_without_a_connection(page):
    assert sorted(page(OPEN + "await page.route('**/api/photos/1', r => r.abort()); await page.getByRole('button', { name: /Beach/ }).click(); await wait(900); return %s;" % ROWS)) == ["Beach", "Forest", "Harbour"]


def test_person_is_told(page):
    told = page("let dialog = ''; page.on('dialog', d => { dialog = d.message(); d.accept(); });" + OPEN + """
      const before = await page.locator('body').innerText();
      await page.getByRole('button', { name: /Forest/ }).click(); await wait(900);
      return dialog !== '' || (await page.locator('body').innerText()).length > before.length;
    """)
    assert told
