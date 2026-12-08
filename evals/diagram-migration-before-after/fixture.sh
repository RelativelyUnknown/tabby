#!/usr/bin/env bash
# Builds the fixture project for the `diagram-migration-before-after` case in the empty workspace.
set -euo pipefail

mkdir -p "$(dirname README.md)"
cat > README.md <<'__FIXTURE_EOF__'
# shop

Today: one Django monolith (web, orders, billing) talking to one Postgres.

Plan: extract billing into its own service `billing-api`, which gets its own database `billing-db`. The monolith calls `billing-api` over HTTP. The monolith keeps orders and web. Nothing else changes.

__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
