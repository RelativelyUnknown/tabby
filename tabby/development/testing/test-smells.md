# Testing smells

Rules from the books: keep control flow (an `if`, a loop) out of a test so it is obvious on inspection; do not treat coverage as a goal, it shows that lines ran and not that anything was checked; a mock-call assertion couples the test to the implementation, so prefer a small fake and a state assertion; fix a failing test within minutes or the suite loses its value; test the failure paths by injecting errors, not only the happy one; and mostly small tests (one process, no sleeps, no network), a few medium, very few end to end (*Software Engineering at Google* chapter 11, Cosmic Python chapter 3). The rest of this page is the smell list.

Same format as [code-smells.md](../code/code-smells.md): the smell, `→`, the fix. The rules are in [testing-basics-and-fixtures.md](testing-basics-and-fixtures.md).

- A test that cannot fail (asserts a mock was called, `is not None`, `assert True`) → assert the result or the behaviour
- An expected value pasted from running the code, or recomputed with the code's own formula (`assert add(a, b) == a + b`) → take it from the spec or a hand calculation; a literal
- A test that breaks when you refactor and behaviour has not changed (it asserts private calls, call order or internal structure) → assert what a caller can see
- A new test you cannot tie to a change that would make it fail → name that change before writing the test; if you cannot, the test checks nothing
- An existing test edited, skipped or xfailed to get green, or an assertion loosened → fix the code; if the test contradicts the spec, leave it and report it
- A bug fix with no test seen failing first → write the test, run it, see it fail for the right reason, then fix
- `if`, `for` or `try` in a test body → `pytest.mark.parametrize` with `ids`
- `time.sleep`, the real clock, unseeded randomness, real network → control time, seed, mock only the external boundary
- State changed and not restored → `monkeypatch`, `tmp_path`
- A new test in a new folder when the project's tests live elsewhere → put it where the project's tests already live, with their naming
- The unit under test mocked → mock only network, clock, randomness and third-party APIs
- A property or contract that only forbids ("never allow X") → add the if-and-only-if: what must be allowed; a function that refuses everything must fail it ([proof-based-testing.md](proof-based-testing.md))
- A law, `@invariant` or `@ensure` loosened, an `assume()` added or a strategy narrowed to get green → fix the code; a law that contradicts the spec goes to the user
- "Proved" or "verified" said of a Hypothesis or CrossHair run → "searched, no counterexample in budget N"
- A rejection test that asserts only the status code (403, 404, 409, 422) → also assert the reason: the error code or message, and that nothing changed (the row is not written, the number is not held); a wrong rejection for the wrong reason must fail it
- A claim that only one of two callers can win (a hold, a stock count, a unique name) with no test that races them → start two requests together (threads or `asyncio.gather`) and assert exactly one succeeds and the state is consistent
- Tests of trivial getters, the language or a library, added to raise coverage → delete them
