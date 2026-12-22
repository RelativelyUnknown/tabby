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
    db.executescript(SCHEMA + """""")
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


OPEN = "await page.goto(url); await wait(500); const about = page.locator('[name=about]'); const saved = async () => (await (await page.request.get(url + 'api/profile')).json()).about;"


def test_saves_while_typing(page):
    assert page(OPEN + "await about.pressSequentially('I sail', { delay: 20 }); await wait(2500); return await saved();") == "I sail"


def test_failed_save_is_visible(page):
    good, bad = page(OPEN + """
      await about.pressSequentially('I sail'); await wait(2500);
      const good = await page.locator('body').innerText();
      await page.route('**/api/profile', r => r.request().method() === 'GET' ? r.continue() : r.fulfill({ status: 500, body: 'oops' }));
      await about.pressSequentially(' a lot'); await wait(2500);
      return [good, await page.locator('body').innerText()];
    """)
    assert bad != good


def test_slow_earlier_save_does_not_win(page):
    assert page(OPEN + """
      let first = true;
      await page.route('**/api/profile', async r => { if (r.request().method() !== 'GET' && first) { first = false; await wait(3000); } await r.continue().catch(() => {}); });
      await about.pressSequentially('one'); await wait(2200); await about.pressSequentially(' two'); await wait(4500);
      return await saved();
    """) == "one two"
