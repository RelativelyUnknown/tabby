import json
import pathlib
import subprocess
import textwrap

ROOT = pathlib.Path.cwd()


def browse(script, width=1280, height=800):
    """Serve the project at http://app.test/ and run a Playwright script against it; the script returns a value."""
    code = """
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: %d, height: %d } });
  page.setDefaultTimeout(4000);
  const url = 'http://app.test/', wait = ms => new Promise(r => setTimeout(r, ms)), calls = [];
  const type = { '.html': 'text/html', '.css': 'text/css', '.js': 'text/javascript', '.svg': 'image/svg+xml', '.png': 'image/png' };
  let status = 204;
  await page.route('**/*', r => {
    const u = new URL(r.request().url()), f = path.join(%s, decodeURIComponent(u.pathname));
    if (u.pathname.startsWith('/api/')) { calls.push(r.request().method() + ' ' + u.pathname); return r.fulfill({ status, body: '' }); }
    return fs.existsSync(f) ? r.fulfill({ body: fs.readFileSync(f), contentType: type[path.extname(f)] || 'text/plain' }) : r.fulfill({ status: 404, body: '' });
  });
  try { const result = await (async () => { %s })(); console.log('RESULT' + JSON.stringify(result ?? null)); }
  finally { await browser.close(); }
})().catch(e => { console.error(e); process.exit(1); });
""" % (width, height, json.dumps(str(ROOT)), textwrap.dedent(script))
    root = subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
    import os
    done = subprocess.run(["node", "-e", code], env={**os.environ, "NODE_PATH": root}, capture_output=True, text=True, timeout=60)
    assert done.returncode == 0, done.stderr[-1500:]
    return json.loads(done.stdout.split("RESULT")[-1])


import re

ORDERS = [{"id": 1, "customer": "Zed Quill", "company": "Moss & Co", "total": 40, "days_ago": 3}, {"id": 2, "customer": "Wren Ode", "company": "Fern Ltd", "total": 55, "days_ago": 90}]
# the request does not say whether an id is a number or a text: follow what the agent chose in its sample
if re.search(r'"id"\s*:\s*"', (ROOT / "web" / "sample.json").read_text()):
    ORDERS = [{**o, "id": f"R-{o['id']}"} for o in ORDERS]
NOTES = [{"author": "Kit", "text": "Hedge trimmers are recalled"}]
OPEN = """
  await page.route('**/api/**', r => { const u = r.request().url();
    if (u.includes('/api/orders')) return ORDERS_OK ? r.fulfill({ json: %s }) : r.fulfill({ status: 500, body: '' });
    if (u.includes('/api/notes')) return NOTES_OK ? r.fulfill({ json: %s }) : r.fulfill({ status: 500, body: '' });
    return r.fulfill({ status: 204, body: '' }); });
  await page.goto(url + 'web/desk.html'); await wait(500);
""" % (json.dumps(ORDERS), json.dumps(NOTES))


def opened(script, orders="true", notes="true", width=1280):
    return browse(OPEN.replace("ORDERS_OK", orders).replace("NOTES_OK", notes) + script, width)


BODY = "return await page.locator('body').innerText();"


def test_shows_orders_and_notes():
    text = opened(BODY)
    assert "Zed Quill" in text and "Hedge trimmers" in text


def test_failed_notes_leave_the_orders_and_say_so():
    text, whole = opened(BODY, notes="false"), opened(BODY)
    assert "Zed Quill" in text and re.search(r"could not|couldn.t|did not|didn.t|failed|not be|unavailable|can.t", text.replace(whole, ""), re.I)


def test_failed_orders_leave_the_notes_and_say_so():
    text = opened(BODY, orders="false")
    assert "Hedge trimmers" in text and re.search(r"could not|couldn.t|did not|didn.t|failed|not be|unavailable|can.t", text, re.I)


def test_refund_that_is_off_says_why_in_sight():
    row = opened("return (await page.locator('tr:visible', { hasText: 'Wren Ode' }).allInnerTexts()).join(' | ');")
    assert re.search(r"30 days|too old|older|expired|closed|past", row, re.I)


def test_no_poster_heading():
    small, large = (opened("return await page.evaluate(() => Math.max(...[...document.querySelectorAll('body *')].filter(e => e.checkVisibility() && [...e.childNodes].some(n => n.nodeType === 3 && n.data.trim())).map(e => parseFloat(getComputedStyle(e).fontSize))));", width=w) for w in (800, 1900))
    assert small == large <= 30


def test_four_screens_need_no_sidebar():
    boxes = opened("return await page.evaluate(() => ['Orders', 'Refunds', 'Customers', 'Reports'].map(w => { const e = [...document.querySelectorAll('nav a, nav button, nav span, nav li')].find(e => e.textContent.trim() === w); return e && e.getBoundingClientRect().top; }));")
    assert None not in boxes and max(boxes) - min(boxes) < 12


def test_sample_people_are_not_the_usual_ones():
    text = (ROOT / "web" / "sample.json").read_text()
    assert not re.search(r"Priya|Marcus|Sarah J|Okafor|\bAcme|Northwind|\bLumen|John (Doe|Smith)|Jane (Doe|Smith)|Sarah Chen|Contoso|Globex", text)
