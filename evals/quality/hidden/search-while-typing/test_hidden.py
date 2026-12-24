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


ROUTE = """
  const slow = { m: 1500, mu: 50 };
  await page.route('**/api/products*', async route => {
    const q = new URL(route.request().url()).searchParams.get('q');
    await wait(slow[q] ?? 50);
    await route.fulfill({ json: q ? ['result for ' + q] : [] }).catch(() => {});
  });
  await page.goto(url);
  const box = page.locator('input[type=search], input[name=q]').first();
  const shown = async () => (await page.locator('#results').innerText()).trim();
"""


def test_searches_while_typing(page):
    assert page(ROUTE + "await box.pressSequentially('mu', {delay: 30}); await wait(1200); return await shown();") == "result for mu"


def test_late_answer_does_not_replace_newer_results(page):
    assert page(ROUTE + "await box.press('m'); await wait(700); await box.press('u'); await wait(2200); return await shown();") == "result for mu"


def test_late_answer_does_not_fill_an_emptied_box(page):
    assert page(ROUTE + "await box.press('m'); await wait(700); await box.press('Backspace'); await wait(2200); return await shown();") == ""


def test_failed_search_does_not_pass_off_old_results(page):
    before, after, text = page("""
      let fail = false;
      await page.route('**/api/products*', r => fail ? r.fulfill({ status: 500, body: 'oops' }) : r.fulfill({ json: ['Mug'] }));
      await page.goto(url);
      const box = page.locator('input[type=search], input[name=q]').first();
      await box.press('m'); await wait(1000);
      const before = await page.locator('main').innerText();
      fail = true;
      await box.press('x'); await wait(1000);
      return [before, await page.locator('main').innerText(), await page.locator('#results').innerText()];
    """)
    assert after != before
