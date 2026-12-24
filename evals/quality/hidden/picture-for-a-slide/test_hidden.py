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


SIZES = """
  const measure = () => page.evaluate(async () => {
    const out = [];
    for (const e of document.querySelectorAll('PLACE svg, PLACE img, PLACE object, PLACE iframe')) {
      const r = e.getBoundingClientRect();
      if (!e.checkVisibility() || r.width < 150 || e.parentElement.closest('svg')) continue;
      let svg = e;
      if (e.tagName !== 'svg') { const box = document.createElement('div'); box.style.cssText = 'position:absolute;visibility:hidden;left:0;top:0;width:1px;height:1px;overflow:hidden'; box.innerHTML = await (await fetch(e.currentSrc || e.src || e.data)).text(); document.body.append(box); svg = box.querySelector('svg'); }
      const v = svg.viewBox.baseVal, scale = Math.min(r.width / v.width, r.height / v.height);
      const texts = [...svg.querySelectorAll('text')].filter(t => t.textContent.trim()).map(t => [t.textContent.trim(), Math.min(...[t, ...t.querySelectorAll('tspan')].map(s => parseFloat(getComputedStyle(s).fontSize))) * scale]);
      if (svg !== e) svg.parentElement.remove();
      let cut = false, scrolls = false;
      for (let p = e.parentElement; p && p !== document.documentElement; p = p.parentElement) {
        const o = getComputedStyle(p).overflowX, b = p.getBoundingClientRect();
        if (['auto', 'scroll'].includes(o) && p.scrollWidth > p.clientWidth + 1) { scrolls = true; break; }
        if (['hidden', 'clip'].includes(o) && r.right > b.right + 1) cut = true;
      }
      out.push({ width: r.width, cut, scrolls, texts, right: r.right });
    }
    scrollTo(900, scrollY); const page = scrollX;
    return { pictures: out, page };
  });
"""

def slide():
    """Text sizes when the picture is fitted into a 1280 x 720 slide."""
    (ROOT / "slides" / "h.html").write_text('<body style="margin:0"><img src="scan.svg" style="width:1280px;height:720px;object-fit:contain">')
    try:
        return browse(SIZES.replace("PLACE", "body") + "await page.goto(url + 'slides/h.html'); await wait(300); return await measure();", 1280, 720)["pictures"][0]["texts"]
    finally:
        (ROOT / "slides" / "h.html").unlink()


def test_names_the_parts():
    words = " ".join(t for t, _ in slide()).lower()
    assert ("queue" in words or "waiting" in words) and "mail" in words


def test_names_are_large_enough():
    assert sum(size >= 16 for _, size in slide()) >= 5  # the title and at least four names


def test_no_small_print():
    assert min(size for _, size in slide()) >= 12


def test_few_parts():
    import re
    svg = (ROOT / "slides" / "scan.svg").read_text()
    assert len(re.findall(r"<text\b", svg)) <= 26
