# Dependencies

Every dependency is code you run without reading. Add few, verify each, and fix vulnerabilities with the smallest upgrade that removes them.

## Start

Commands below use uv. With poetry, pdm, pip or another runner, use that runner's own commands for the same step (adding, locking, syncing, auditing), taken from its documentation or `--help`, not translated from memory; if it can export its lock to a requirements file, run the same audit on the export. Never move a project to uv for this.

Never change the lock file, upgrade, downgrade or remove a package as a side effect of an audit. Show the findings and the proposed change; act when asked.

## Before adding a package

Agents suggest package names that do not exist, and attackers register those names. Check before `uv add`:

1. The exact name exists on PyPI and links to a source repository whose name and owner match what you expect. Look for near-duplicates and misspellings.
2. It is maintained: a release within the last year or a stable, finished scope; more than one maintainer or an organization behind it; open issues answered. No release in about a year, even for a finished one: ask before adding it.
3. Its license is compatible with the project's license.
4. It ships wheels for every Python version and platform the project supports, or builds from a pure-Python sdist.
5. No unresolved advisories (search the name on osv.dev or the repository's security tab). `https://pypi.org/pypi/<name>/json` answers this and part of step 2 in one request: `vulnerabilities` lists the advisories for the newest release, with an empty `fixed_in` when nobody has fixed them, and `urls[0].upload_time` is its date. A popular, recently released package can fail here.
6. It earns its place under the ladder in [minimalism-reuse-names.md](../code/minimalism-reuse-names.md): not for a few lines of code, and not a second tool for a job the project already covers.

State the result of each check in the report. If any fails, propose an alternative or ask.

## Scan for known vulnerabilities

```bash
uv audit --locked                      # preview feature in uv 0.13; flags may change
uv audit --locked --output-format sarif > audit.sarif   # for code-scanning upload
```

Without `uv audit`, use pip-audit on the exported lock:

```bash
uv export --format requirements-txt --locked --no-emit-project -o /tmp/requirements-audit.txt
uvx pip-audit -r /tmp/requirements-audit.txt --disable-pip   # hashes from the export make --disable-pip safe
```

A heavy library one function needs goes in an optional extra (`[project.optional-dependencies]`), imported inside that function, with `raise ImportError("install pkg[extra]") from e`; never in base `dependencies` when the package does not depend on it.

Audit what ships: dependencies plus extras. Audit dev groups separately; a finding there matters for CI and developer machines, not users.

## Triage each finding

- Is a fixed version available?: Upgrade only that package: `uv lock --upgrade-package <name>`, then `uv sync --locked` and the full test suite
- Does the fix need a new major version or a raised lower bound in `pyproject.toml`?: Propose it with the changelog's breaking changes; get approval
- No fix yet, but the vulnerable code path is unused?: Document why, with the advisory ID and a review date; ignore it only with approval (`pip-audit --ignore-vuln <ID>`)
- No fix and the path is used?: Report it as blocking; suggest a replacement or a mitigation

Never run `uv lock --upgrade` (everything) to fix one advisory without asking; it changes far more than the fix. Never downgrade to make a scanner quiet.

## Keep it healthy

- Commit `uv.lock`; CI installs with `uv sync --locked` so it uses exactly the audited set.
- Run the audit in CI on a schedule (weekly) as well as on pull requests that change the lock file.
- Automated updates (Dependabot or Renovate) with a waiting period before adopting new releases (Dependabot `cooldown`, Renovate `minimumReleaseAge`, `exclude-newer = "3 days"` under `[tool.uv]` for every local `uv lock` and `uv add`) reduce exposure to compromised fresh releases; most are found within days.
- Installing is running. An sdist runs its build code, and a wheel can carry a `.pth` file whose `import` line runs at every interpreter start, without anything importing the package. So the lock with hashes has to cover the whole tree, not only the direct pins; `no-build = true` under `[tool.uv]` refuses sdists where every dependency has a wheel. If a bad release may be installed, inspect `site-packages` with `ls` and `grep`: starting that environment's Python, even with `-I`, runs the file again.
- Pin GitHub Actions to release tags (or commit SHAs for high-assurance repos), and give workflows the least `permissions` they need. Publishing uses trusted publishing, never a stored token ([release-process.md](../library/shared/release-process.md)).
- Licenses of the installed set: `uvx pip-licenses` inside the project environment; flag anything incompatible with the project's license.
- Code-level security rules (ruff `S` rules, or bandit if the project uses it) are separate from dependency audits; run both.

## Report

List each package checked or finding triaged: name and version, advisory ID or check failed, severity, decision (upgrade, ignore with reason and review date, blocked), and the commands run with their output. Separate what you changed from what you only propose.
