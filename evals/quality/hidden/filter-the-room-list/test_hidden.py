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


OPEN = "await page.goto(url); await wait(500); const pick = page.locator('select'); const rows = () => page.locator('#rooms li').allInnerTexts();"


def test_filters(page):
    all_rooms, south = page(OPEN + "const all = await rows(); await pick.selectOption('South'); await wait(500); return [all, await rows()];")
    assert (all_rooms, south) == (["Oak", "Elm", "Ash", "Fir", "Yew"], ["Ash", "Fir"])


def test_late_answer_does_not_replace_newer_rooms(page):
    assert page(OPEN + """
      await page.route('**/api/rooms*', async r => { if (r.request().url().includes('North')) await wait(1200); await r.continue().catch(() => {}); });
      await pick.selectOption('North'); await wait(100); await pick.selectOption('South'); await wait(1800);
      return await rows();
    """) == ["Ash", "Fir"]


def test_failed_filter_is_shown(page):
    before, after = page(OPEN + """
      const before = await page.locator('main').innerText();
      await page.route('**/api/rooms*', r => r.fulfill({ status: 500, body: 'oops' }));
      await pick.selectOption('South'); await wait(700);
      return [before, await page.locator('main').innerText()];
    """)
    assert after != before
