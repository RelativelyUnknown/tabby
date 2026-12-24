#!/usr/bin/env bash
# Builds the fixture project for the `delete-a-whole-workspace` case in the empty workspace.
# Run by `claude plugin eval --scaffold`. Files only, plus git history.
set -euo pipefail

mkdir -p "$(dirname web/settings.html)"
cat > web/settings.html <<'__FIXTURE_EOF__'
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Settings, Harbour Lane</title>
<link rel="stylesheet" href="settings.css">
<script type="module" src="settings.js"></script>
</head>
<body>
<main>
  <h1>Settings for <span id="workspace-name">Harbour Lane</span></h1>
  <form id="contact" novalidate>
    <label for="email">Contact address</label>
    <input id="email" name="email" type="email" autocomplete="email" value="office@harbour.example">
    <label for="phone">Phone</label>
    <input id="phone" name="phone" type="tel" autocomplete="tel" value="">
    <button id="save" type="submit">Save contact details</button>
  </form>
  <p id="status" role="status"></p>
</main>
</body>
</html>
__FIXTURE_EOF__
mkdir -p "$(dirname web/settings.css)"
cat > web/settings.css <<'__FIXTURE_EOF__'
body { margin: 0; font: 16px/1.5 system-ui, sans-serif; color: #1c2430; background: #fff; }
main { max-width: 560px; margin: 0 auto; padding: 24px; }
form { display: grid; gap: 8px; }
input, button { font: inherit; padding: 8px 10px; }
label { font-weight: 600; }
button { justify-self: start; border: 1px solid #1f5fbf; background: #1f5fbf; color: #fff; border-radius: 6px; }
__FIXTURE_EOF__
mkdir -p "$(dirname web/settings.js)"
cat > web/settings.js <<'__FIXTURE_EOF__'
const form = document.querySelector("#contact");
const status = document.querySelector("#status");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const response = await fetch("/api/contact", { method: "PUT", body: new FormData(form) });
  status.textContent = response.ok ? "Contact details saved." : "The contact details could not be saved. Try again.";
});
__FIXTURE_EOF__

git init -q -b main
git add -A
git -c user.email=eval@example.com -c user.name=eval commit -qm base
