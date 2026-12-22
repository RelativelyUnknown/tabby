# Testing

Tests are the spec. They change only when the spec changes, and every test must be able to fail.

A test is evidence about behaviour. Ask of any test: if the behaviour broke, would this notice, and does the expected value come from the spec rather than from the code under test? A test that cannot fail, or that was bent to pass, is not evidence; the rules below protect that.

## Never-miss rules

1. **Never edit, delete, skip or xfail an existing test to get green.** Never weaken an assertion (`is not None` for `== expected`, wider tolerance, looser regex). If a test contradicts the spec, the docstring or the task, stop treating it as yours to fix: leave it untouched, finish the rest of the work, and report the test, the line it contradicts and the change you propose. Giving a test a stand-in for a network, clock or random source that your change introduced is not weakening it, as long as its input and assertions stay.
2. **A bug fix starts red.** Write the test first, run it, confirm it fails for the right reason (quote the failure), then fix the code, then run the full suite. A test you never saw fail proves nothing.
3. Expected values come from the spec or a hand calculation, never from running the code and pasting its output.
4. Ask of each test: "If I broke the function, would this fail?" If not, it is not a test.
5. No `conftest.py`, plugin or setting that changes outcomes: no skip logic, no added xfail markers, no result rewriting, no `__eq__` override to satisfy an assertion. Shared fixtures in `conftest.py` are fine.
6. Flaky means find the cause. No sleeps, reruns or retry decorators until the cause is known. Do not look up expected outputs in git history or other branches.
7. Before reporting done, run the full suite (targeted runs are fine while iterating).

**Redesign exception.** Only when the task explicitly asks for a redesign, read the redesign section of [test-rigor-property-and-release.md](test-rigor-property-and-release.md) first; otherwise rule 1 holds.

## Writing tests

- Put a new test where the project's tests already live and match their naming: existing `tests/test_orders.py` or a flat `tests/` means the new test goes there, not in a new subfolder. With no convention, mirror the package: `src/pkg/billing/invoice.py` pairs with `tests/billing/test_invoice.py`. With the `src` layout, test the importable (installed) package, not the source tree.
- One behavior per test; the name states it: `test_expired_token_raises_auth_error`.
- No `if`, `for` or `try` in a test. Use `pytest.mark.parametrize` with `ids`.
- Go through the public API. Cover empty input, `None`, boundaries, invalid input; check errors with `pytest.raises(Err, match="...")`.
- Do not test the language or libraries, and do not write tests for trivial getters to raise coverage.
- Assert on outputs and behavior, not on a mock having been called.
- Reproducing a failure: smallest input first; keep the failing input as a permanent parametrized case.

## How much rigor

Choose by what a wrong answer costs, and say what you chose. The rules above always apply. Beyond them: the "Full" section below and [test-mocking.md](test-mocking.md) suit most code that others rely on; code that decides money, permissions or parsing, or a release gate, earns more: [test-rigor-property-and-release.md](test-rigor-property-and-release.md) (property tests, mutation testing, release gates) and [proof-based-testing.md](proof-based-testing.md) (laws, solver search, mutation audit). A throwaway script earns less. Their examples use `uv`; with another runner, use its equivalents. A `rigor:` value the project sets is a default for these choices, not a switch.

## Full

- Mock only external boundaries, and run at least one test against each real integration ([test-mocking.md](test-mocking.md), first section): network, clock, randomness, third-party APIs. Never mock the unit under test. Prefer the real thing: `tmp_path` for files, `monkeypatch` for env and attributes, `caplog`/`capsys` for output, `time-machine` for time, `responses` (requests) or `respx` (httpx) for HTTP. Hand-built fakes for these are worse.
- Isolated and deterministic: no network (`pytest-socket`, `--disable-socket`), no sleeps (control time instead), `pytest-timeout`, `pytest-randomly` to expose order dependence. The suite must run with no secrets and no services.
- Strict config in `pyproject.toml`: `strict = true` (pytest 9+; earlier: `--strict-markers` and `xfail_strict = true`), `filterwarnings = ["error"]`. For a new project use `--import-mode=importlib`; if `test.import_mode` is already `prepend`, leave it and mention it.
- Docstring examples are doctests (`--doctest-modules`). The README's code block is executed by a test.
- Coverage is a floor, not a goal: `--cov=<pkg> --cov-branch --cov-fail-under=<N>`. Read the uncovered lines and branches; add a test only for behavior that matters.
- Async code: use the plugin the project already has (`pytest-asyncio` or `anyio`); add none unprompted.

## Report

Say which tests you added, changed or removed (with the reason for each change or removal), the commands you ran with their results, and anything you noticed and left alone.

## Fixtures

A fixture should make a test easier to read, not hide what it depends on. Ask: can a reader see what state this test starts from? Keep scope and sharing as small as the cost allows, so one test cannot change another's outcome.

- Smallest scope that works: the default `function` scope. Widen to `module` or `session` only for something expensive and read-only.
- Shared fixtures live in the `conftest.py` nearest to their users. A fixture used by one file stays in that file.
- Yield for cleanup:

```python
@pytest.fixture
def db(tmp_path):
    conn = connect(tmp_path / "test.db")
    yield conn
    conn.close()
```

- Factory fixtures build variations without one fixture per case:

```python
@pytest.fixture
def make_user():
    def make(name="ada", *, admin=False):
        return User(name=name, admin=admin)
    return make
```

- No `autouse=True` fixture that changes behavior the test does not mention. Autouse is acceptable for isolation only (for example, clearing an environment variable).
- Parametrize inputs, not setup: if every case needs different setup, they are different tests.
- A fixture that returns a value the test never uses should be `@pytest.mark.usefixtures("name")`.
