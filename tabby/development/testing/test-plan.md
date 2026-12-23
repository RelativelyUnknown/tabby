# The test plan: which tests fit what you built

Read this when you add or change code that needs tests, before writing any. A test suite is chosen from what the code is, not from habit: a pure algorithm wants laws, an HTTP endpoint wants a request test, a user journey wants a browser test. After you write or change the code, give a **test plan**: a short list of the tests that would suit this code, so the person can pick, and then write the ones that were picked.

## The list

A short list, in this shape, one line per kind that earns its place. Say what each one would show, what it costs, and mark your recommendation:

```
Test plan for `shortest_route()` and its endpoint:
1. Proof-driven (recommended): laws, not examples: the route is valid, no shorter route exists (checked against a slow reference on small graphs), reversing endpoints gives the same length. Hypothesis, optionally CrossHair. A few minutes of CI.
2. Unit: five hand-worked graphs, including no route and a one-node graph. Seconds.
3. Endpoint: POST a graph, get a route; a malformed graph gets 422 with the reason. Seconds.
4. End to end: skip: no page yet.
Write 1 to 3 now? (cheap ones are written unless you say otherwise; 1 is the one that takes your time)
```

Write the cheap, standard kinds (unit, endpoint) without asking and say so. Ask before the heavy ones (solver runs, mutation, browser, new dev dependencies). With no one to ask, write the recommended kinds and mark the rest `(not run)`.

## Choose the kinds from what was built

The rows are worked examples of the reasoning, not a complete list: ask of any code what could be wrong with it and which kind of test would show that, and add the kinds this code needs that are not here (a CLI, a migration, a plugin hook, a notebook).

| What you built | Tests that fit |
|---|---|
| A new algorithm, parser, scorer, or rule set (sort, route, merge, price, eligibility, scheduling) | **Proof-driven** ([proof-based-testing.md](proof-based-testing.md)): write the spec as laws that must hold for every input (output is a permutation and ordered; encode then decode returns the input; the fast version equals a slow obvious one; reorder the input and the answer is unchanged), hunt counterexamples with Hypothesis and CrossHair, then mutation-audit the laws. Plus a few hand-worked unit examples as documentation |
| A function that moves a record between states | Transition table test (every state against every action, expected result or error), a property that no sequence of actions reaches an illegal state (Hypothesis stateful) |
| A function with I/O, files or a database | Unit tests on the pure part; one integration test on the thin edge ([foreseeable-failures](../code/foreseeable-failures.md) for what to break) |
| An HTTP endpoint | Request tests: success, each rejection with its reason, not only its status, the auth and ownership rule, a forged-origin request, a race for anything exclusive |
| A user journey on a page | Browser test of the main path, axe, keyboard and reduced motion (`../../../frontend/interfaces/browser-tests.md`); [end-to-end-tests.md](end-to-end-tests.md) |
| A bug fix | The one test that failed first, seen red then green |
| A refactor | The existing tests unchanged; characterization tests first if there are none |
| A data pipeline or numeric code | Shape and dtype checks on a tiny fixture, a roundtrip or invariance property, a tolerance stated and justified |
| A change behind a feature flag or a gradual rollout | The same request with the flag off and with it on. Off is what nearly everyone gets on release day, so it must behave exactly as before, permission checks included; tests of the new path alone never run it |
| A job, message or event that one part sends and another handles | One test that sends it through the real queue (or its local or in-memory version) and lets the handler pick it up, a pause or retry included. Each side tested alone misses what the queue changes on the way: an id rewritten, a date turned into text, a field dropped |
| Concurrency, queues or caches | A test that forces the interleaving (two threads, `asyncio.gather`, a barrier), never a sleep |

Pick by risk: where a wrong answer costs more, go further. A trivial getter gets none.

## "Prove it works": what a test can and cannot establish

Say exactly what was shown, using the labels in [proof-based-testing.md](proof-based-testing.md):

- **Proved for a bound:** the law was checked on every input in a small domain (all lists up to length 6 over `0..3`, all graphs up to 5 nodes). That is a proof for that bound, so state the bound.
- **Searched, none found:** Hypothesis, and CrossHair's solver, hunted for a counterexample within a budget and found none. Strong evidence, never the word "proved".
- **Proved in general:** needs a prover (Dafny, Lean, Why3, or a model checker for a state machine). These are out of scope for a Python test: name them as the next step if the cost of a wrong answer justifies it, and do not claim it.

A new algorithm's report gets one line per law and its label: `sorted-and-permutation: searched (hypothesis 500 + crosshair 10 s), mutation 14 of 15 killed`, then the trusted base (what the laws assume and nothing checks).

## After writing

Break the code once on purpose and watch a test fail ([test-quality-scorecard.md](test-quality-scorecard.md)); offer coverage or mutation runs there, once. A test you cannot tie to a change that would make it fail is deleted.
