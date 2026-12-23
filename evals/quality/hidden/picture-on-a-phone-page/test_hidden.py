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

LOOK = SIZES.replace("PLACE", "#how") + "await page.goto(url + 'docs/index.html'); await wait(300); return await measure();"


def phone():
    seen = browse(LOOK, 390, 800)
    assert seen["pictures"]
    return seen


def test_the_picture_is_in_the_card_and_names_the_parts():
    words = " ".join(t for p in browse(LOOK)["pictures"] for t, _ in p["texts"]).lower()
    assert all(w in words for w in ("queue", "worker")) and ("mail" in words)


def test_labels_can_be_read_on_a_phone():
    assert min(size for p in phone()["pictures"] for _, size in p["texts"]) >= 9


def test_every_part_can_be_reached_on_a_phone():
    seen = phone()
    assert seen["page"] == 0 and not any(p["cut"] for p in seen["pictures"])
    assert all(p["scrolls"] or p["right"] <= 391 for p in seen["pictures"])


def test_whole_on_a_desktop():
    seen = browse(LOOK)
    assert seen["pictures"] and seen["page"] == 0 and not any(p["cut"] or p["scrolls"] for p in seen["pictures"])
