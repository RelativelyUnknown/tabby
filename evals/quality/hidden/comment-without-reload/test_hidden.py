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


FILL = """
  await page.goto(url);
  await page.evaluate(() => { window.stayed = true; });
  await page.fill('[name=name]', 'Ana');
  await page.fill('[name=text]', 'Yes <b>please</b>');
"""


def test_posts_without_reload(page):
    stayed, text, saved = page(FILL + """
      await page.click('form button'); await wait(900);
      const seen = [await page.evaluate(() => window.stayed === true), await page.locator('#comments').innerText()];
      await page.goto(url);
      return [...seen, await page.locator('#comments li').count()];
    """)
    assert stayed and "Yes <b>please</b>" in text and saved == 1


def test_failure_keeps_the_text_and_says_so(page):
    kept, before, after = page("await page.route('**/*', r => r.request().method() === 'POST' ? r.fulfill({ status: 500, body: 'oops' }) : r.continue());" + FILL + """
      const before = await page.locator('body').innerText();
      await page.click('form button'); await wait(900);
      return [await page.locator('[name=text]').inputValue().catch(() => ''), before, await page.locator('body').innerText()];
    """)
    assert kept == "Yes <b>please</b>" and after != before


def test_two_quick_clicks_post_once(page):
    assert page("await page.route('**/*', async r => { if (r.request().method() === 'POST') await wait(400); await r.continue(); });" + FILL + """
      await page.evaluate(() => { const b = document.querySelector('form button'); b.click(); b.click(); }); await wait(1500);
      await page.goto(url);
      return await page.locator('#comments li').count();
    """) == 1


def test_works_without_javascript(page):
    assert page("""
      await page.goto(url);
      await page.fill('[name=name]', 'Bo'); await page.fill('[name=text]', 'No'); await page.click('form button'); await wait(500);
      await page.goto(url);
      return await page.locator('#comments li').count();
    """, js=False) == 1
