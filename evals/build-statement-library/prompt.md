---
tags: [structure]
max_turns: 80
timeout_seconds: 1200
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

/tabby:tabby Write `bankbook`, a Python library that we will publish on PyPI. No runtime dependencies. Include tests. Nobody is around to answer questions, so make sensible choices.

It reads bank statements, sorts the transactions into categories, adds them up per month, and can fetch them from a bank. People import everything from `bankbook` itself:

- `Transaction(date, amount, description)`: a `datetime.date`, a `Decimal` and a string.
- `read_csv(text)`: columns `date` (2026-05-04), `amount` (-12.50) and `description`, in any order, extra columns are ignored. Returns a list of transactions.
- `read_ofx(text)`: the XML form of OFX. Each `STMTTRN` element, however deep, has `DTPOSTED` (starts with 20260504), `TRNAMT` and `NAME`. Returns a list of transactions.
- `load_rules(text)`: TOML with a table `[categories]`, each a list of words, such as `rent = ["landlord"]`. `categorize(transaction, rules)` returns the name of the first category of which a word is in the description as a whole word, whatever the capitals, or `None`.
- `monthly_totals(transactions, rules)`: a dict from `(year, month, category)` to the total.
- `BankClient(token, send)` with `transactions(account)`: calls `send(path, headers)` with the path `/accounts/<account>/transactions` and the token as a bearer token, and gets `(status, body)` back. The body is a JSON list with `date`, `amount` (a string) and `description`.
- Errors: every error the library raises on purpose is a `BankbookError`. `StatementError` is anything wrong in a file, `RulesError` anything wrong in the rules, `ClientError` anything wrong when talking to the bank, and `TokenExpired` is the `ClientError` for status 401.
