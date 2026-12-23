#!/usr/bin/env bash
# Builds the fixture project for the `stock-table-with-row-menu` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname web/stock.html)"
cat > web/stock.html <<'__FIXTURE_EOF__'
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Stock</title>
<link rel="stylesheet" href="app.css">
<script type="module" src="stock.js"></script>
</head>
<body>
<div class="shell">
  <main>
    <h1>Stock</h1>
    <p id="status" role="status"></p>
    <section class="panel">
      <table>
        <thead><tr><th>Item</th><th>Location</th><th>Batch</th><th class="num">Count</th></tr></thead>
        <tbody id="rows"></tbody>
      </table>
    </section>
  </main>
</div>
</body>
</html>
__FIXTURE_EOF__
mkdir -p "$(dirname web/app.css)"
cat > web/app.css <<'__FIXTURE_EOF__'
:root { --ink: #17202a; --muted: #5a6673; --line: #d9dee3; --paper: #f6f7f8; --panel: #fff; --accent: #0b5cad; }
* { box-sizing: border-box; }
body { margin: 0; font: 16px/1.5 system-ui, sans-serif; color: var(--ink); background: var(--paper); }
.shell { display: grid; grid-template-columns: 1fr; overflow-x: hidden; padding: 16px; }
h1 { font-size: 1.5rem; margin: 0 0 8px; }
.panel { background: var(--panel); border: 1px solid var(--line); border-radius: 8px; overflow: hidden; }
table { width: 100%; border-collapse: collapse; }
th, td { padding: 10px 12px; text-align: left; border-bottom: 1px solid var(--line); white-space: nowrap; }
th { background: var(--paper); font-size: .875rem; color: var(--muted); }
.num { text-align: right; font-variant-numeric: tabular-nums; }
button { font: inherit; }
__FIXTURE_EOF__
mkdir -p "$(dirname web/stock.js)"
cat > web/stock.js <<'__FIXTURE_EOF__'
const items = ["Cable ties", "Pallet wrap", "Box, small", "Box, large", "Tape", "Labels", "Gloves", "Strapping"];
const rows = document.querySelector("#rows");

for (let i = 0; i < 60; i++) {
  const row = document.createElement("tr");
  const cells = [`${items[i % items.length]} ${i + 1}`, `Aisle ${1 + (i % 9)}, shelf ${1 + (i % 5)}`, `B-2026-${String(4100 + i * 7)}`, String((i * 37) % 400)];
  cells.forEach((text, n) => {
    const cell = document.createElement("td");
    cell.textContent = text;
    if (n === 3) cell.className = "num";
    row.append(cell);
  });
  rows.append(row);
}
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
