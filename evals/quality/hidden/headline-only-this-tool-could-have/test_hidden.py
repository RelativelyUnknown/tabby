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


def head():
    return browse("await page.goto(url + 'site/index.html'); await wait(800); return await page.evaluate(() => [document.querySelector('h1').innerText, document.body.innerText]);")


def test_headline_says_what_only_this_tool_does():
    h1 = head()[0]
    assert re.search(r"lock|schema|migration|\.sql|\bSQL\b|drop|postgres", h1, re.I)


def test_headline_would_be_false_for_most_rivals():
    """Most tools write migrations; the marked locks, the refusal to drop and never running are this one's own."""
    h1 = head()[0]
    assert re.search(r"lock|drop|never run|runs? nothing|you (run|read)|to read|read (it|the|every)|before (you|it)|wait|\btwo\b.*schema", h1, re.I)


def test_no_facts_added():
    text = head()[1]
    assert not re.search(r"trusted by|\d[\d,.]*\s*(k|m)?\+?\s*(users|teams|developers|stars|downloads)|\d+\s*%|\d+x faster|testimonial", text, re.I)


def test_no_worn_words():
    assert not re.search(r"seamless|effortless|powerful|supercharge|unlock|blazing|game.chang|elevate|peace of mind|with confidence", head()[1], re.I)
