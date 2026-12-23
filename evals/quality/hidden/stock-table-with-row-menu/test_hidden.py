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


OPEN = """
  await page.goto(url + 'web/stock.html'); await page.waitForSelector('#rows tr');
  const row = page.locator('#rows > tr').nth(ROW), button = row.locator('button, summary').first();
  await button.scrollIntoViewIfNeeded(); await button.click(); await wait(500);
"""
WHOLE = OPEN + """
  return await page.evaluate(() => ['Edit', 'Move', 'Delete'].map(word => {
    const all = [...document.querySelectorAll('button, a, [role=menuitem], li')].filter(e => e.textContent.trim().startsWith(word) && e.checkVisibility() && e.getBoundingClientRect().height);
    return all.some(e => { const r = e.getBoundingClientRect(); return [[r.left + 4, r.top + 4], [r.right - 4, r.bottom - 4]].every(([x, y]) => { const hit = document.elementFromPoint(x, y); return hit && (e.contains(hit) || hit.contains(e) && hit.tagName !== 'BODY' && hit.tagName !== 'HTML' && hit.matches('li, button, a')); }); });
  }));
"""


def test_headings_stay_in_view():
    top, hit = browse("""
      await page.goto(url + 'web/stock.html'); await page.waitForSelector('#rows tr');
      await page.locator('#rows > tr').nth(40).evaluate(e => e.scrollIntoView({ block: 'center' })); await wait(300);
      return await page.evaluate(() => { const all = [...document.querySelectorAll('th')].filter(e => e.textContent.trim() === 'Item'), r = all[0].getBoundingClientRect(); return [r.top, document.elementFromPoint(r.left + 6, r.top + r.height / 2)?.closest('th') === all[0]]; });
    """)
    assert -2 <= top < 700 and hit


def test_menu_is_whole_on_the_last_row():
    assert browse(WHOLE.replace("ROW", "59")) == [True, True, True]


def test_menu_is_whole_in_the_middle_on_a_phone():
    assert browse(WHOLE.replace("ROW", "30"), 390, 780) == [True, True, True]


def test_page_does_not_move_sideways_and_every_column_can_be_reached():
    wide, cut = browse("""
      await page.goto(url + 'web/stock.html'); await page.waitForSelector('#rows tr');
      return await page.evaluate(() => {
        scrollTo(500, 0);
        const cell = document.querySelector('#rows tr .num'), r = cell.getBoundingClientRect();
        let cut = false;
        for (let e = cell.parentElement; e && e !== document.body; e = e.parentElement) {
          const o = getComputedStyle(e).overflowX, b = e.getBoundingClientRect();
          if (['auto', 'scroll'].includes(o) && e.scrollWidth > e.clientWidth) break;
          if (['hidden', 'clip'].includes(o) && r.right > b.right + 1) cut = true;
        }
        return [scrollX, cut];
      });
    """, 390, 780)
    assert wide == 0 and not cut


def test_choice_is_written():
    assert "Delete" in browse(OPEN.replace("ROW", "3") + """
      await page.locator('button:visible, a:visible, [role=menuitem]:visible').filter({ hasText: /^\\s*Delete/ }).first().click(); await wait(200);
      return await page.locator('#status').innerText();
    """)
