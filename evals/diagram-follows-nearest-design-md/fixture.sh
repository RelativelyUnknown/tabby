#!/usr/bin/env bash
# Builds the fixture for `diagram-follows-nearest-design-md`: a root design.md (ledger) and a package design.md (night console) that disagrees.
set -euo pipefail

cat > README.md <<'__FIXTURE_EOF__'
# parcelbox

Back-office library for a parcel-locker operator, with a small UI package.
__FIXTURE_EOF__
cat > design.md <<'__FIXTURE_EOF__'
---
colors: {surface: "#F3EDE0", ink: "#1E2B24", accent: "#B7791F"}
fonts: {display: "Georgia", text: "Georgia", mono: "ui-monospace"}
radius: 0px
---
Direction: printed depot ledger. Square corners, 2px solid ink borders, no icons, ochre is the one accent, never blue.
__FIXTURE_EOF__
mkdir -p packages/ui src/parcelbox
cat > packages/ui/README.md <<'__FIXTURE_EOF__'
# ui
Front-end package for depot staff.
__FIXTURE_EOF__
cat > packages/ui/design.md <<'__FIXTURE_EOF__'
---
colors: {surface: "#10151B", ink: "#E6EDF3", accent: "#58A6FF"}
fonts: {display: "system-ui", text: "system-ui", mono: "ui-monospace"}
radius: 8px
---
Direction: night console for the ui package only. Dark ground, light ink, one blue accent, 8px corners, hairline borders, monospace for codes.
__FIXTURE_EOF__
cat > src/parcelbox/__init__.py <<'__FIXTURE_EOF__'
__FIXTURE_EOF__
cat > src/parcelbox/store.py <<'__FIXTURE_EOF__'
import sqlite3


def connect(path=":memory:"):
    return sqlite3.connect(path)
__FIXTURE_EOF__
cat > src/parcelbox/fees.py <<'__FIXTURE_EOF__'
def storage_fee(hours: int) -> int:
    return 0 if hours <= 24 else min(50 * ((hours - 24) // 12 + 1), 600)
__FIXTURE_EOF__
cat > src/parcelbox/cli.py <<'__FIXTURE_EOF__'
from parcelbox import store, fees


def main():
    db = store.connect()
    print(fees.storage_fee(30), db)
__FIXTURE_EOF__
git add -A
git -c user.email=t@t -c user.name=t commit -q -m "parcelbox with two design.md files"
