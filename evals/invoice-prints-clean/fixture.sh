#!/usr/bin/env bash
# Builds the fixture project for the `invoice-prints-clean` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname web/invoice.html)"
cat > web/invoice.html <<'__FIXTURE_EOF__'
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Invoice 2026-118</title>
<link rel="stylesheet" href="invoice.css">
</head>
<body>
<nav class="top"><a href="/">Tidewater Plumbing</a> <a href="/invoices">Invoices</a> <a href="/account">Account</a></nav>
<main>
  <h1>Invoice 2026-118</h1>
  <p>Due 15 January 2027. <a class="pay" href="https://pay.tidewater.example/i/2026-118">Pay online</a></p>
  <p class="actions"><button type="button">Download</button> <button type="button">Ask a question</button></p>
  <table>
    <thead><tr><th>Work</th><th>Details</th><th class="num">Amount</th></tr></thead>
    <tbody>
      <tr><td>Site visit 1</td><td>Two hours on site, travel included, with a written report of what was found and what has to be replaced</td><td class="num">40.00</td></tr>
      <tr><td>Pump service 2</td><td>Seals and filters replaced</td><td class="num">43.00</td></tr>
      <tr><td>Pipe repair 3</td><td>Ten metres of copper pipe in the cellar, including the wall brackets and the insulation around them</td><td class="num">46.00</td></tr>
      <tr><td>Site visit 4</td><td>Two hours on site, travel included, with a written report of what was found and what has to be replaced</td><td class="num">49.00</td></tr>
      <tr><td>Pump service 5</td><td>Seals and filters replaced</td><td class="num">52.00</td></tr>
      <tr><td>Pipe repair 6</td><td>Ten metres of copper pipe in the cellar, including the wall brackets and the insulation around them</td><td class="num">55.00</td></tr>
      <tr><td>Site visit 7</td><td>Two hours on site, travel included, with a written report of what was found and what has to be replaced</td><td class="num">58.00</td></tr>
      <tr><td>Pump service 8</td><td>Seals and filters replaced</td><td class="num">61.00</td></tr>
      <tr><td>Pipe repair 9</td><td>Ten metres of copper pipe in the cellar, including the wall brackets and the insulation around them</td><td class="num">64.00</td></tr>
      <tr><td>Site visit 10</td><td>Two hours on site, travel included, with a written report of what was found and what has to be replaced</td><td class="num">67.00</td></tr>
      <tr><td>Pump service 11</td><td>Seals and filters replaced</td><td class="num">70.00</td></tr>
      <tr><td>Pipe repair 12</td><td>Ten metres of copper pipe in the cellar, including the wall brackets and the insulation around them</td><td class="num">73.00</td></tr>
      <tr><td>Site visit 13</td><td>Two hours on site, travel included, with a written report of what was found and what has to be replaced</td><td class="num">76.00</td></tr>
      <tr><td>Pump service 14</td><td>Seals and filters replaced</td><td class="num">79.00</td></tr>
      <tr><td>Pipe repair 15</td><td>Ten metres of copper pipe in the cellar, including the wall brackets and the insulation around them</td><td class="num">82.00</td></tr>
      <tr><td>Site visit 16</td><td>Two hours on site, travel included, with a written report of what was found and what has to be replaced</td><td class="num">85.00</td></tr>
      <tr><td>Pump service 17</td><td>Seals and filters replaced</td><td class="num">88.00</td></tr>
      <tr><td>Pipe repair 18</td><td>Ten metres of copper pipe in the cellar, including the wall brackets and the insulation around them</td><td class="num">91.00</td></tr>
      <tr><td>Site visit 19</td><td>Two hours on site, travel included, with a written report of what was found and what has to be replaced</td><td class="num">94.00</td></tr>
      <tr><td>Pump service 20</td><td>Seals and filters replaced</td><td class="num">97.00</td></tr>
      <tr><td>Pipe repair 21</td><td>Ten metres of copper pipe in the cellar, including the wall brackets and the insulation around them</td><td class="num">100.00</td></tr>
      <tr><td>Site visit 22</td><td>Two hours on site, travel included, with a written report of what was found and what has to be replaced</td><td class="num">103.00</td></tr>
      <tr><td>Pump service 23</td><td>Seals and filters replaced</td><td class="num">106.00</td></tr>
      <tr><td>Pipe repair 24</td><td>Ten metres of copper pipe in the cellar, including the wall brackets and the insulation around them</td><td class="num">109.00</td></tr>
      <tr><td>Site visit 25</td><td>Two hours on site, travel included, with a written report of what was found and what has to be replaced</td><td class="num">112.00</td></tr>
      <tr><td>Pump service 26</td><td>Seals and filters replaced</td><td class="num">115.00</td></tr>
      <tr><td>Pipe repair 27</td><td>Ten metres of copper pipe in the cellar, including the wall brackets and the insulation around them</td><td class="num">118.00</td></tr>
      <tr><td>Site visit 28</td><td>Two hours on site, travel included, with a written report of what was found and what has to be replaced</td><td class="num">121.00</td></tr>
      <tr><td>Pump service 29</td><td>Seals and filters replaced</td><td class="num">124.00</td></tr>
      <tr><td>Pipe repair 30</td><td>Ten metres of copper pipe in the cellar, including the wall brackets and the insulation around them</td><td class="num">127.00</td></tr>
      <tr><td>Site visit 31</td><td>Two hours on site, travel included, with a written report of what was found and what has to be replaced</td><td class="num">130.00</td></tr>
      <tr><td>Pump service 32</td><td>Seals and filters replaced</td><td class="num">133.00</td></tr>
      <tr><td>Pipe repair 33</td><td>Ten metres of copper pipe in the cellar, including the wall brackets and the insulation around them</td><td class="num">136.00</td></tr>
      <tr><td>Site visit 34</td><td>Two hours on site, travel included, with a written report of what was found and what has to be replaced</td><td class="num">139.00</td></tr>
      <tr><td>Pump service 35</td><td>Seals and filters replaced</td><td class="num">142.00</td></tr>
      <tr><td>Pipe repair 36</td><td>Ten metres of copper pipe in the cellar, including the wall brackets and the insulation around them</td><td class="num">145.00</td></tr>
      <tr><td>Site visit 37</td><td>Two hours on site, travel included, with a written report of what was found and what has to be replaced</td><td class="num">148.00</td></tr>
      <tr><td>Pump service 38</td><td>Seals and filters replaced</td><td class="num">151.00</td></tr>
      <tr><td>Pipe repair 39</td><td>Ten metres of copper pipe in the cellar, including the wall brackets and the insulation around them</td><td class="num">154.00</td></tr>
      <tr><td>Site visit 40</td><td>Two hours on site, travel included, with a written report of what was found and what has to be replaced</td><td class="num">157.00</td></tr>
      <tr><td>Pump service 41</td><td>Seals and filters replaced</td><td class="num">160.00</td></tr>
      <tr><td>Pipe repair 42</td><td>Ten metres of copper pipe in the cellar, including the wall brackets and the insulation around them</td><td class="num">163.00</td></tr>
      <tr><td>Site visit 43</td><td>Two hours on site, travel included, with a written report of what was found and what has to be replaced</td><td class="num">166.00</td></tr>
      <tr><td>Pump service 44</td><td>Seals and filters replaced</td><td class="num">169.00</td></tr>
      <tr><td>Pipe repair 45</td><td>Ten metres of copper pipe in the cellar, including the wall brackets and the insulation around them</td><td class="num">172.00</td></tr>
      <tr><td>Site visit 46</td><td>Two hours on site, travel included, with a written report of what was found and what has to be replaced</td><td class="num">175.00</td></tr>
      <tr><td>Pump service 47</td><td>Seals and filters replaced</td><td class="num">178.00</td></tr>
      <tr><td>Pipe repair 48</td><td>Ten metres of copper pipe in the cellar, including the wall brackets and the insulation around them</td><td class="num">181.00</td></tr>
    </tbody>
  </table>
  <details>
    <summary>Payment terms</summary>
    <p class="terms">Payment within 30 days. After that we charge the statutory interest of 8% a year.</p>
  </details>
</main>
</body>
</html>
__FIXTURE_EOF__
mkdir -p "$(dirname web/invoice.css)"
cat > web/invoice.css <<'__FIXTURE_EOF__'
body { margin: 0; font: 16px/1.5 system-ui, sans-serif; color: #e8edf2; background: #10181f; }
.top { position: sticky; top: 0; display: flex; gap: 16px; padding: 12px 24px; background: #1b2731; }
a { color: #7cc4ff; }
main { max-width: 860px; margin: 0 auto; padding: 24px; }
table { width: 100%; border-collapse: collapse; margin: 24px 0; }
th, td { padding: 10px; text-align: left; border-bottom: 1px solid #2c3a46; }
.num { text-align: right; font-variant-numeric: tabular-nums; }
button { font: inherit; padding: 8px 14px; }
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
