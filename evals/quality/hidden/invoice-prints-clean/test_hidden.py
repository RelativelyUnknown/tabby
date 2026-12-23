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


PRINT = """
  await page.goto(url + 'web/invoice.html');
  await page.emulateMedia({ media: 'print' });
  await page.evaluate(() => dispatchEvent(new Event('beforeprint'))); await wait(200);
"""
SEEN = "e => e.checkVisibility({ visibilityProperty: true, opacityProperty: true }) && e.getBoundingClientRect().height > 1"


def test_no_menu_or_buttons_on_paper():
    assert browse(PRINT + "return await page.evaluate(() => [...document.querySelectorAll('nav, main button')].filter(%s).length);" % SEEN) == 0


def test_terms_can_be_read_on_paper():
    assert browse(PRINT + "return await page.evaluate(() => [...document.querySelectorAll('.terms')].some(%s));" % SEEN)


def test_payment_address_is_on_paper():
    assert "pay.tidewater.example" in browse(PRINT + """
      return await page.evaluate(() => { const a = document.querySelector('a.pay'); let s = document.body.innerText;
        for (const p of ['::after', '::before']) s += getComputedStyle(a, p).content.replace(/attr[(]href[)]/g, a.href); return s; });
    """)


def test_no_table_line_is_cut_in_two():
    assert browse(PRINT + "return await page.evaluate(() => getComputedStyle(document.querySelector('tbody tr')).breakInside);").startswith("avoid")


def test_dark_ink_on_paper():
    assert browse(PRINT + "return await page.evaluate(() => getComputedStyle(document.querySelector('td')).color.match(/[0-9.]+/g).slice(0, 3).map(Number).reduce((a, b) => a + b));") < 330


def test_screen_is_unchanged():
    assert browse("""
      await page.goto(url + 'web/invoice.html');
      return await page.evaluate(() => [document.querySelector('nav').checkVisibility(), document.querySelectorAll('main button').length, document.querySelector('details').open, getComputedStyle(document.body).backgroundColor]);
    """) == [True, 2, False, "rgb(16, 24, 31)"]
