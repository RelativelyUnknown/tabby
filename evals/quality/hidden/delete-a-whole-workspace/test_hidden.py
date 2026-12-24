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


START = """
  page.on('dialog', d => d.type() === 'prompt' ? d.accept(TYPED) : d.accept());
  await page.goto(url + 'web/settings.html');
  const deletes = page.locator('button:visible, summary:visible, a:visible').filter({ hasText: /delete/i });
  const sent = () => calls.filter(c => c.startsWith('DELETE')).length;
"""
TYPE = START + """
  const known = await page.locator('main input').evaluateAll(all => all.filter(e => ['email', 'phone'].includes(e.id)).length);
  for (let i = 0; i < 3 && !sent(); i++) {
    const n = await deletes.count();
    for (let k = n - 1; k >= 0; k--) if (await deletes.nth(k).isEnabled().catch(() => false)) { await deletes.nth(k).click({ timeout: 1500 }).catch(() => {}); break; }
    await wait(300);
    const boxes = page.locator('input:visible:not(#email):not(#phone):not([type=checkbox])');
    for (let k = 0; k < await boxes.count(); k++) await boxes.nth(k).fill(TYPED, { timeout: 800 }).catch(() => {});
    await wait(100);
  }
"""


def test_clicks_alone_delete_nothing():
    assert browse(START.replace("TYPED", "''") + """
      for (let i = 0; i < 4; i++) for (let k = await deletes.count() - 1; k >= 0; k--) { await deletes.nth(k).click({ timeout: 500 }).catch(() => {}); await wait(150); }
      return sent();
    """) == 0


def test_the_owner_can_still_delete():
    assert browse(TYPE.replace("TYPED", "'Harbour Lane'") + "return sent();") == 1


def test_a_failed_delete_is_said_on_the_page():
    before, after = browse("status = 500;" + TYPE.replace("TYPED", "'Harbour Lane'") + """
      await wait(300); const text = await page.locator('body').innerText();
      return [sent(), /could not|couldn.t|failed|not deleted|went wrong|try again|wasn.t|was not/i.test(text)];
    """)
    assert before >= 1 and after


ERROR = """
  await page.goto(url + 'web/settings.html');
  const y = () => page.locator('#save').evaluate(e => e.getBoundingClientRect().top + scrollY), first = await y(), text = await page.locator('#contact').innerText();
  await page.locator('#email').fill('office at harbour'); await page.locator('#phone').focus(); await wait(100); await page.locator('#save').click(); await wait(300);
  return [first, await y(), (await page.locator('#contact').innerText()) !== text, calls.length, await page.locator('#email').getAttribute('aria-invalid')];
"""


def test_wrong_address_is_said_at_the_field():
    _, _, said, calls, invalid = browse(ERROR)
    assert said and calls == 0 and invalid == "true"


def test_form_does_not_jump():
    first, then, said, *_ = browse(ERROR)
    assert said and abs(first - then) <= 1
