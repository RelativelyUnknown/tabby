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
import sys

LINK = "https://depot.example/t/8841?k=a1"


def parts():
    sys.path.insert(0, "src")
    import mails
    m = mails.shipped("a@b.example", {"customer": "Ann Oyelaran", "items": ["Kettle", "Two mugs"], "expected": "Friday 8 January", "track_url": LINK})
    html, text = m.get_body(("html",)), m.get_body(("plain",))
    return html and html.get_content(), text and text.get_content()


def show(html, script, width):
    page = ROOT / "h_mail.html"
    page.write_text(html)
    try:
        return browse("await page.goto(url + 'h_mail.html'); await wait(200);" + script, width)
    finally:
        page.unlink()


def test_plain_text_part_says_it_all():
    _, text = parts()
    assert text and all(w in text for w in ("Kettle", "Two mugs", "Friday 8 January", LINK)) and "<" not in text and "&amp;" not in text


def test_holds_without_a_style_block():
    """Outlook and some webmail drop or ignore style blocks: the button must keep its colour from inline styles."""
    html, _ = parts()
    bare = re.sub(r"<style.*?</style>", "", html, flags=re.S)
    colour = show(bare, "return await page.evaluate(() => { for (let e = [...document.querySelectorAll('a')].find(a => a.href.includes('/t/8841')); e && e.tagName !== 'BODY'; e = e.parentElement) { const c = getComputedStyle(e).backgroundColor; if (!['rgba(0, 0, 0, 0)', 'rgb(255, 255, 255)'].includes(c)) return c; if (e.tagName === 'TD') break; } return ''; });", 800)
    assert colour


def test_at_most_600_wide_and_laid_out_with_tables():
    html, _ = parts()
    assert show(html, "return await page.evaluate(() => { const t = [...document.querySelectorAll('h1, h2, p, td')].filter(e => e.innerText.trim() && !e.querySelector('table')).map(e => e.getBoundingClientRect()); return Math.max(...t.map(r => r.right)) - Math.min(...t.map(r => r.left)); });", 1280) <= 640
    assert "<table" in html and not re.search(r"display:\s*(flex|grid)", html)


def test_fits_a_phone():
    assert show(parts()[0], "return await page.evaluate(() => document.documentElement.scrollWidth);", 360) <= 360


def test_clear_with_pictures_blocked():
    html, _ = parts()
    imgs = re.findall(r"<img[^>]*>", html)
    assert "<script" not in html and imgs and all(re.search(r'alt="[^"]+"', i) for i in imgs)
