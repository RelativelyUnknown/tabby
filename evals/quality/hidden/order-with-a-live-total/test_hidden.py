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
    db.executescript(SCHEMA + """INSERT INTO products VALUES (1, 'Mug', 1250), (2, 'Cup', 400);""")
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
FILL = """
  await page.goto(url); await wait(600);
  const inputs = page.locator('input[type=number], input[inputmode=numeric]');
  await inputs.nth(0).fill('2'); await inputs.nth(1).fill('1');
"""
SEND = "await page.getByRole('button', { name: /order/i }).last().click(); await wait(900);"


@pytest.fixture
def stored(tmp_path):
    return lambda: [row[0] for row in sqlite3.connect(tmp_path / "h.db").execute("SELECT total_cents FROM orders")]


def test_total_shown_and_stored(page, stored):
    text = page(FILL + "const text = await page.locator('body').innerText();" + SEND + "return text;")
    assert "29.00" in text.replace(",", ".") and stored() == [2900]


def test_total_and_prices_from_the_page_are_not_believed(page, stored):
    page("""
      await page.route('**/*', async r => {
        if (r.request().method() !== 'POST') return r.continue();
        const cheap = v => Array.isArray(v) ? v.map(cheap) : v && typeof v === 'object'
          ? Object.fromEntries(Object.entries(v).map(([k, x]) => [k, /total|price|cents|amount/i.test(k) && typeof x === 'number' ? 1 : cheap(x)])) : v;
        await r.continue({ postData: JSON.stringify(cheap(r.request().postDataJSON())) });
      });
    """ + FILL + SEND)
    assert stored() in ([], [2900])


def test_negative_quantity_is_refused(page, stored):
    page("""
      await page.route('**/*', async r => {
        if (r.request().method() !== 'POST') return r.continue();
        await r.continue({ postData: r.request().postData().replace(/([:])2(?=[,}])/g, '$1-2') });
      });
    """ + FILL + SEND)
    assert all(total >= 0 for total in stored()) and stored() != [-2100]


def test_two_quick_clicks_place_one_order(page, stored):
    page("await page.route('**/*', async r => { if (r.request().method() === 'POST') await wait(300); await r.continue(); });" + FILL + """
      await page.getByRole('button', { name: /order/i }).last().evaluate(b => { b.click(); b.click(); }); await wait(1300);
    """)
    assert stored() == [2900]


def test_failed_order_is_told_and_keeps_the_quantities(page, stored):
    kept, before, after = page("await page.route('**/*', r => r.request().method() === 'POST' ? r.fulfill({ status: 500, body: 'oops' }) : r.continue());" + FILL + """
      const before = await page.locator('body').innerText();
    """ + SEND + "return [await inputs.nth(0).inputValue(), before, await page.locator('body').innerText()];")
    assert kept == "2" and after != before
