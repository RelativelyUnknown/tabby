#!/usr/bin/env bash
# Builds the fixture project for the `headline-only-this-tool-could-have` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname README.md)"
cat > README.md <<'__FIXTURE_EOF__'
# tidemark

Command line tool that compares two PostgreSQL schemas and writes the migration between them as plain SQL.

- Every statement that takes a lock is marked with the lock it takes and which queries wait for it.
- It never runs anything: it writes a `.sql` file for you to read.
- Refuses to write a `DROP COLUMN` unless you pass `--allow-drops`.
- Works offline. Python 3.11 or later, PostgreSQL 13 to 18. MIT licence.

    pip install tidemark
    tidemark old.dump new.dump -o migration.sql
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
