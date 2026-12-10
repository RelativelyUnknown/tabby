#!/usr/bin/env bash
# Builds the fixture project for the `frontend-ops-dashboard-moments` case in the empty workspace.
set -euo pipefail

cat > README.md <<'__FIXTURE_EOF__'
# dockside

Small warehouse operation. Floor staff pick orders; managers watch open orders, open shortages and units picked per day.

__FIXTURE_EOF__
