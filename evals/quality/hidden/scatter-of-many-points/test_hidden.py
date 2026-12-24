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


def marks():
    page = ROOT / "h_pic.html"
    page.write_text("<body>" + re.sub(r"^\s*<\?xml.*?\?>", "", (ROOT / "docs" / "packing.svg").read_text(), flags=re.S))
    try:
        return browse("""
          await page.goto(url + 'h_pic.html');
          return await page.evaluate(() => {
            const seen = e => { let o = 1; for (let p = e; p && p.tagName !== 'BODY'; p = p.parentElement) o *= parseFloat(getComputedStyle(p).opacity); return o; };
            const alpha = c => { const m = c.match(/[0-9.]+/g) || []; return c === 'none' ? 0 : m.length > 3 ? +m[3] : 1; };
            return { dots: [...document.querySelectorAll('svg circle, svg ellipse, svg use')].map(e => { const s = getComputedStyle(e), b = e.getBoundingClientRect(); return [b.x + b.width / 2, b.y + b.height / 2, b.width, seen(e) * s.fillOpacity * alpha(s.fill)]; }), boxes: document.querySelectorAll('svg rect').length, text: document.querySelector('svg').textContent };
          });
        """)
    finally:
        page.unlink()


def test_the_crowd_can_be_seen():
    """Many opaque dots on top of each other hide how many there are. Grouping, clear dots or sizes that count all show it."""
    dots = marks()["dots"]
    hidden = sum(1 for i, a in enumerate(dots) if a[3] > 0.7 and any(abs(a[0] - b[0]) < a[2] / 3 and abs(a[1] - b[1]) < a[2] / 3 for b in dots[:i]))
    assert hidden <= 20


def test_axes_have_names_and_units():
    text = marks()["text"].lower()
    assert "lines" in text and re.search(r"second|\bs\b|\(s\)", text)


def test_it_draws_the_data():
    seen = marks()
    assert len(seen["dots"]) >= 8 or seen["boxes"] >= 8
