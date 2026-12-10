# Browser tests for the page

A page a person will use gets a browser test that runs with the project's suite, so the check done once by hand keeps running. Python projects use **pytest-playwright** (Playwright's own pytest plugin: a fresh `page` per test, `--base-url`) and **axe-playwright-python** (the axe-core rules, the same engine behind webhint's accessibility hints). Both are dev dependencies: ask before adding them if the project has none, and say what they cost (a one-time `playwright install chromium` download). If the project already uses Selenium or another runner, follow that instead.

```bash
uv add --dev pytest-playwright axe-playwright-python && playwright install chromium
```

Write three kinds of test, not twenty:

1. **The main path.** The one journey the page exists for, by what a person sees: fill the form, press the button, read the result. Locate by role and label (`page.get_by_role("button", name="Save")`), never by CSS class; assert the visible outcome and, for a failure case, the message and not only that something changed.
2. **Axe on each distinct page.** `assert Axe().run(page).violations_count == 0`. Run it again after the main path ends, on the result page, and with any dialog open.
3. **Keyboard and motion.** `page.keyboard.press("Tab")` and assert the first stop is the skip link; complete the main path with the keyboard only. For reduced motion, override the context: `browser_context_args` returning `{"reduced_motion": "reduce"}`, then assert the animated thing is at rest.

```python
import os, subprocess, sys, time, urllib.request
import pytest
from axe_playwright_python.sync_playwright import Axe

@pytest.fixture(scope="session")
def base_url(tmp_path_factory):                      # start the real app on a spare port
    p = subprocess.Popen([sys.executable, "-m", "uvicorn", "myapp.app:create_app", "--factory", "--port", "8310"],
                         env={**os.environ, "MYAPP_DB": str(tmp_path_factory.mktemp("db") / "t.db")})
    for _ in range(50):
        try: urllib.request.urlopen("http://127.0.0.1:8310/"); break
        except OSError: time.sleep(0.2)
    yield "http://127.0.0.1:8310"
    p.terminate()

def test_home_has_no_axe_violations(page, base_url):
    page.goto(base_url)
    result = Axe().run(page)
    assert result.violations_count == 0, result.generate_report()
```

Use a temporary database and a spare port, as above, so the test never touches real data. A test that is flaky gets a web-first wait (`expect(locator).to_be_visible()`), never `sleep`. Screenshots are for you to look at, not for asserting: pixel comparisons break on every font change. Say in the report which of the three kinds ran and which did not.
