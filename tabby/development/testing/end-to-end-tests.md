# End-to-end tests

An end-to-end test drives the system the way a user or a client does, through its real entry point (an HTTP API, a CLI, a browser), against real components. It is the slowest and most fragile kind of test, so few of them cover the journeys that must never break, and the rest of the suite carries the detail.

## How many, and which

- A handful per product: sign up and sign in, the main purchase or save path, the export or the report the business depends on. One test per journey, asserting the end result and not every screen on the way.
- Put the rules in unit and integration tests (`testing/proof-based-testing.md`): the boundary of a permission, a price, a parser. An e2e test that re-checks all of them is slow and tells you less.
- A bug found only end to end gets a smaller test at the layer where it lives, as well as the journey test if the journey is critical.

## For a Python service

- **API and CLI journeys:** start the real application with a real database from a container. Use the ASGI app through the test client for speed, or the real server in a container for fidelity, and call it with `httpx` or the framework's client. Assert status, body and the stored state. For a CLI, run the entry point with `subprocess.run([...], capture_output=True)` and assert exit code, output and files.
- **Browser journeys:** use Playwright for Python with `pytest-playwright`. Locate by role and accessible name (`get_by_role("button", name="Save")`), which also checks the page is accessible; do not select by CSS class or position. Wait on a condition (`expect(locator).to_be_visible()`), never `time.sleep`.
- **Set up state through the API or the database,** not by clicking through the UI before each test. Log in once and reuse the session state. The UI is the thing under test only for the step you are testing.
- **Isolation:** each test creates its own data with unique names and cleans up, or runs in a transaction or a throwaway database. Tests must pass in any order and in parallel.
- **Determinism:** fix the clock and random seed where the app allows. Stub third parties you do not own (a payment provider, an email service) at the network boundary. Add one contract test against the real thing, run on a schedule and not on every commit.
- **Failures must be readable:** on failure keep a screenshot or a Playwright trace, the server log and the response body. Record traces on the first retry only, because tracing every test costs about a third of the run. A failure you cannot diagnose from the artifacts gets rerun once, then fixed or deleted.

## In CI

- Run them after the fast jobs pass, against the image only built, with the compose services up. Gate merging on them only when they are stable; a test that fails one run in twenty is quarantined with a ticket and a date, then fixed (`testing/flaky-tests.md`), never retried silently.
- Keep the whole e2e job under about ten minutes; split by marker (`-m e2e`) so developers can run the unit suite alone.

## Smells

- Dozens of UI journeys covering what a unit test could: slow, flaky, expensive to maintain.
- Sleeps, retries inside the test, or a "wait for 5 seconds" to hide a race.
- Tests that depend on data left by another test, or on production-like data nobody controls.
- Asserting the markup or the exact wording of a message that product changes weekly.
