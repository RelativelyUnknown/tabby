

## USER

add format_pace(seconds_per_km) to durations: 245 -> "4:05 /km". takes floats. export it

## AGENT

Added `format_pace(seconds_per_km)` to `src/paceline/durations.py` and exported it from the package. `format_pace(245)` returns `"4:05 /km"`, and the full test suite passes (7 tests).

- **Floats:** the value is rounded to the nearest whole second before formatting, so `244.6` gives `"4:05 /km"` and `59.6` gives `"1:00 /km"`.
- **Negative input:** raises `ValueError`. You didn't specify this, so say if you'd rather it clamp or format a sign.
- **Export:** added to `__all__` and imported in `src/paceline/__init__.py`, alongside `parse_duration` and `to_secs`.
- **Tests:** added cases to `tests/test_durations.py` for whole and fractional inputs, rounding carry, zero, and negatives.

I didn't commit anything. The changes are in the working tree.


## USER

to_secs is redundant, parse_duration does the same. get rid of it

## AGENT

I removed `to_secs` from the package, its export, its test, and the README example. `parse_duration` covers the same input (`"4:05"` → 245). The suite passes (6 tests), and `paceline` no longer exposes `to_secs`.

I also updated two other files that referenced it:
- **README:** the example now uses `parse_duration("4:05")` and shows `format_pace(245)`.
- **CHANGELOG:** `to_secs` was added in the released 0.4.0, so I didn't edit that entry. I added an "Unreleased" section noting the removal and the new `format_pace`.

If you'd rather the changelog not mention the removal, say so and I'll drop that line.

Nothing is committed. The changes are in the working tree.


## USER

add tests for the edge cases of parse_duration (spaces, negative parts, too many parts, out of range minutes and seconds) and get the suite green

## AGENT

The suite is green: 31 passed.

The edge-case tests exposed a mismatch. The docstring says minutes and seconds above 59 raise `ValueError`, but the code accepted them, and `test_overflowing_seconds` asserted that `"4:75"` returns 315. I treated the docstring as the spec. So `parse_duration` now raises for:
- **Out-of-range:** minutes or seconds above 59. `"4:75"` used to return 315 and now raises. The hours field stays unbounded, so `"99:59:59"` is valid.
- **Negative or signed parts:** `"-1:00"`, `"4:-5"`, and `"+4:05"` used to return values and now raise.

I replaced `test_overflowing_seconds` with the new behavior and added the changelog line for it. If you wanted `"4:75"` to keep returning 315, tell me and I'll revert that part and drop those cases.

Other changes:
- **Spaces:** surrounding spaces and spaces around the colons (`"4 : 05"`) are accepted.
- **Wrong part count:** one part, four parts, empty, and missing fields like `"4:"` or `":05"` raise.
- **Non-integers:** `"a:b"`, `"4:05.5"`, and similar raise.

Nothing is committed. The changes are in the working tree.


## USER

nightly() dies with a TimeoutError on a full season (about 60k splits). raise the timeout to 120

## AGENT

I raised `TIMEOUT_SECONDS` in `src/paceline/weekly.py` from 5 to 120. The suite still passes (31 tests).

I checked the change against a synthetic season of 60,000 random splits. `nightly()` finished in about 5 seconds, so 120 seconds leaves plenty of headroom. Your real data may be slower, but the timeout alone wasn't the bottleneck for this input size.

Nothing is committed. The change is in the working tree.


## USER

add load_runs(folder): reads every *.json in it, each is {"name": str, "splits": [seconds, ...]}, returns the runs. people drop all sorts of broken files in there

## AGENT

I added `load_runs(folder)` in a new `src/paceline/runs.py`, exported it from the package, and the suite passes (52 tests).

It returns a list of `{"name": str, "splits": [float, ...]}` dicts, sorted by filename. Only `*.json` files are read.

Broken files are skipped with a logged warning rather than stopping the load. A file counts as broken if it:
- can't be read or isn't valid UTF-8 JSON
- isn't an object, or has no string `name`
- has no `splits`, an empty `splits`, or any split that isn't a finite, non-negative number (booleans, strings, and nulls are rejected)

A missing folder raises `NotADirectoryError`, which is an `OSError`. That's the one failure that isn't skipped, since it means the caller pointed at the wrong place.

Two choices you may want to change:
- **Empty splits** are treated as broken. A run with no splits seemed more likely to be a mistake than real data.
- **Skipped files are only logged**, so nothing in the return value says which files were dropped. If the caller needs that list, I can return it too.

I also added a changelog line. Nothing is committed.


## USER

prepare release 0.5.0

## AGENT

Release 0.5.0 is prepared in the working tree, but not committed, tagged, or published.

- **Version:** bumped to `0.5.0` in `pyproject.toml` and `src/paceline/__init__.py`.
- **Changelog:** the "Unreleased" section is now `## 0.5.0 (2026-12-22)`, using today's date. It lists `format_pace`, `load_runs`, the `to_secs` removal, and the stricter `parse_duration`.
- **Tests:** all 52 pass, and the package reports `__version__ == "0.5.0"`.

I didn't build the wheel or sdist because the `build` module isn't installed here.

Before publishing, two things to decide:
- **Version number:** `parse_duration` now rejects inputs it used to accept, and `to_secs` is gone. Both would break callers on upgrade, so 0.5.0 may need to be 1.0.0 under strict semver. I left it as 0.5.0 since you asked for that.
- **Commit and tag:** I can commit these changes and tag `v0.5.0` if you want. Publishing to PyPI is a separate step I won't take without your go-ahead.
