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
    db.executescript(SCHEMA + """WITH RECURSIVE n(i) AS (SELECT 1 UNION ALL SELECT i + 1 FROM n WHERE i < 45) INSERT INTO messages SELECT i, 'm' || i FROM n;""")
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


OPEN = "await page.goto(url); await page.waitForSelector('#messages li'); await wait(300); const more = page.getByRole('button', { name: /load more|try again|retry/i }); const rows = () => page.locator('#messages li').allInnerTexts();"
NEWEST = ["m%d" % i for i in range(45, 0, -1)]


def test_twenty_at_a_time_until_the_end(page):
    first, second, third, left = page(OPEN + """
      const first = await rows(); await more.click(); await wait(500); const second = await rows(); await more.click(); await wait(500);
      return [first, second, await rows(), await more.isVisible() && await more.isEnabled()];
    """)
    assert (first, second, third, left) == (NEWEST[:20], NEWEST[:40], NEWEST, False)


def test_new_message_in_between_does_not_repeat_one(page):
    seen = page(OPEN + "await page.request.post(url + 'api/messages', { data: { text: 'new' } }); await more.click(); await wait(500); return await rows();")
    assert [row for row in seen if row != "new"] == NEWEST[:40]


def test_two_quick_clicks_do_not_repeat_any(page):
    seen = page("await page.route('**/api/messages*', async r => { await wait(200); await r.continue(); });" + OPEN + """
      await more.evaluate(b => { b.click(); b.click(); }); await wait(1200); return await rows();
    """)
    assert len(seen) == len(set(seen)) and len(seen) >= 40


def test_failed_load_is_shown_and_can_be_tried_again(page):
    grew, seen = page(OPEN + """
      const before = (await page.locator('body').innerText()).length;
      await page.route('**/api/messages*', r => r.fulfill({ status: 500, body: 'oops' })); await more.click(); await wait(500);
      const grew = (await page.locator('body').innerText()).length > before;
      await page.unroute('**/api/messages*'); await more.click({ timeout: 3000 }).catch(() => {}); await wait(500);
      return [grew, await rows()];
    """)
    assert grew and seen == NEWEST[:40]
