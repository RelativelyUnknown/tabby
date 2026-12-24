# Errors

An error is information about a broken assumption. Ask of each failure path: who can act on this, and what do they need to know? Fail at the first place the assumption breaks, so the cause is next to the symptom. A swallowed or defaulted error moves the failure away from its cause and turns a clear crash into wrong data later. Catch only what you can handle, say what went wrong and how to fix it, and keep the cause attached. The rules below follow from that.

- No bare `except:`. No `except Exception:` except at a top-level boundary that logs or reports and then re-raises or exits. Never `except: pass`.
- Catch narrowly, close to the source. Keep `try` blocks short; the success path goes in `else`.
- Never return `None`, `[]`, `{}` or `""` from an except block so the caller appears to work. Absence that is a normal answer is handled by name (`except FileNotFoundError`) and documented.
- Required data crashes when missing: `d["key"]`, not `d.get("key", "")`. No silent fallbacks: no stub imports, no defaults that mask missing config, no mock data in production code.
- No `hasattr`, `getattr` or `isinstance` to paper over an unknown type; find out what the type is.
- Let library exceptions propagate. Add a custom exception only when callers must handle a condition no existing exception expresses; wrap with `raise ... from e`, or attach context with `e.add_note(...)`.
- Error messages name the bad value, the valid choices and the fix: `f"unknown region {region!r}; expected one of {sorted(REGIONS)}"`.

## Keep the cause and add context

`raise ... from error` keeps the original as `__cause__` and shows both tracebacks. `raise ... from None` hides the context; use it only when the original is noise for the caller. `error.add_note("...")` (3.11+) adds context to an exception you re-raise without wrapping it in a new type.

```python
from pathlib import Path

def load(path: str) -> str:
    try:
        return Path(path).read_text(encoding="utf-8")
    except FileNotFoundError as error:
        error.add_note(f"while loading the settings file {path!r}")
        raise

try:
    load("/nonexistent/settings.toml")
except FileNotFoundError as error:
    assert error.__notes__ == ["while loading the settings file '/nonexistent/settings.toml'"]

def wrapped() -> None:
    try:
        int("x")
    except ValueError as error:
        raise RuntimeError("bad config value") from error

try:
    wrapped()
except RuntimeError as error:
    assert isinstance(error.__cause__, ValueError)
```

## A batch where some items fail

Decide first whether the batch is all or nothing. If it is not, process every item, collect the failures, and report them together at the end; do not stop at the first one and do not swallow them. `ExceptionGroup` (3.11+) carries all of them, and `except*` handles them by type.

```python
from collections.abc import Callable, Iterable

def process_all[T](items: Iterable[T], handle: Callable[[T], None]) -> int:
    done = 0
    errors: list[Exception] = []
    for item in items:
        try:
            handle(item)
        except Exception as error:  # noqa: BLE001 - collected and re-raised below
            error.add_note(f"item: {item!r}")
            errors.append(error)
        else:
            done += 1
    if errors:
        raise ExceptionGroup(f"{len(errors)} of {done + len(errors)} items failed", errors)
    return done

def handle(n: int) -> None:
    if n % 2:
        raise ValueError(n)

try:
    process_all(range(5), handle)
except* ValueError as group:
    assert [e.args[0] for e in group.exceptions] == [1, 3]
```

A script exits non-zero when any item failed and prints one line per failure; an API answers with the successes and the failures, not an error for the whole request. Retries and timeouts around the calls: [service-smells.md](../application/service-smells.md).

The batch above holds live exceptions, which is right when they are raised a moment later. For a long batch over large items, or errors kept past the run, see the next section.

## Keeping an error for later

An exception object is not a message: its traceback holds every frame it passed through, and each frame holds its locals. A list, cache, job record or log buffer of exceptions therefore keeps alive whatever those functions were working on, and garbage collection cannot help because the references are real. In a run on Python 3.13, twelve stored errors from a function with an 8 MiB buffer held 96 MiB; the same errors as text held about 10 KiB.

Ask how long the error outlives the `except` block. Raised or logged at once: keep the object. Stored, queued or buffered: keep what a reader needs, as text.

```python
import traceback
from dataclasses import dataclass

@dataclass(frozen=True)
class Failure:
    item_id: str
    kind: str
    message: str
    trace: str

    @classmethod
    def of(cls, item_id: str, error: Exception) -> "Failure":
        trace = "".join(traceback.format_exception(error))
        return cls(item_id, type(error).__name__, str(error), trace)

def parse(raw: bytes) -> int:
    buffer = bytearray(raw)  # stays alive for as long as the exception does
    return int(buffer.decode())

failures: list[Failure] = []
try:
    parse(b"twelve")
except ValueError as error:
    failures.append(Failure.of("row-7", error))

assert failures[0].kind == "ValueError"
assert "in parse" in failures[0].trace
```

- Clearing the traceback (`error.with_traceback(None)`) is not a substitute. `__cause__` and `__context__` keep their own tracebacks, and some exceptions carry the data themselves: `json.JSONDecodeError.doc` is the whole document. Both still held 96 MiB in the same run.
- `traceback.TracebackException.from_exception(error)` keeps the structure when text is not enough. Leave `capture_locals` off: it writes the `repr` of every local, secrets included, into the result.
- Logging handlers that buffer records (`logging.handlers.MemoryHandler`) hold `exc_info`, so the same applies; `QueueHandler` formats the record first and drops it. An exception passed in `extra=` survives either way.

## Validation at the edge

Turn raw input into a domain type where it enters, and raise one error that says what was expected and what arrived. Inner code then takes the typed value and does not re-check it. Convert library errors once, at the layer boundary, not at every call site.

```python
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation

@dataclass(frozen=True)
class Money:
    amount: Decimal
    currency: str

    @classmethod
    def parse(cls, raw: str) -> "Money":
        try:
            number, currency = raw.split()
            return cls(Decimal(number), currency)
        except (ValueError, InvalidOperation) as error:  # only the lines that can fail are inside
            raise ValueError(f"expected '<amount> <CURRENCY>' like '12.50 EUR', got {raw!r}") from error

assert Money.parse("12.50 EUR") == Money(Decimal("12.50"), "EUR")
try:
    Money.parse("twelve")
except ValueError as error:
    assert "got 'twelve'" in str(error)
```

## Logging

A log line is for the person debugging at 3 a.m. who has only the log. Ask: what would they need to see, once, in the right place? Not the same fact twice, not a secret, not noise that buries the line that matters.

- Log or raise, never both. `logger = logging.getLogger(__name__)` per module; lazy formatting: `logger.info("loaded %s rows", n)`. Never log secrets, tokens or full request bodies.
- Log a caught error with `logger.exception`, not `logger.error(str(e))`.
- A library never configures handlers or calls `basicConfig`: see `library/shared/public-api-design.md`.
