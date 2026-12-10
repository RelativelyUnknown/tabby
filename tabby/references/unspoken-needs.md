# Unspoken needs: what the plan should include that nobody said

Read this when the request is to build something new (an app, a service, a site with a backend, a feature that stores data), alongside [ask.md](ask.md). A request says what the person pictures; a working product also needs things they did not think to say. Most sites need most of these, but not all, and the right ones depend on what is being built, so choose from the product, never from a fixed list.

## How

1. Read the request and the project, then decide what this product is: who uses it, what data it keeps, what is scarce or shared, what could hurt someone if it went wrong.
2. In the propose step, add **Unspoken needs**: at most five lines, each `need: why this product needs it`, plus one line for what you left out and why ("No accounts: one owner, no personal data").
3. The user strikes or adds. Struck items are recorded under "Not included" in the plan or `design.md`, so the next session does not add them back. With no one to ask, include the recommended ones and mark each `(assumed)`.
4. Each kept item gets a test or a check, named in the plan: the plan is not done while an item has no way to fail.

## Worked examples, by what the product is

These rows show how to reason from a product to its needs; they are not a checklist. Ask of any product who owns the data, what is shared or scarce, what could hurt someone if it is wrong, and what happens at the edges (time, scale, failure), then add the needs this product has that are not here. Use a row only when it describes the product.

| The product has | Likely unspoken needs |
|---|---|
| Data that belongs to a person | Who can see whose data (ownership checks on every read and write, a test that user A cannot read user B), or an explicit "single owner, no accounts" |
| A form that changes state, behind a browser session | Forged-request protection (Origin or token check), with a test that a cross-site POST is refused |
| A shared or scarce thing (stock, seats, numbers, a slot) | Exclusive claim in one transaction, expiry of holds, and a test that races two requests and lets one win |
| Money, tax, scoring or any figure a person relies on | Decimal arithmetic, rules labelled with their source or as samples, rounding stated, a worked example per rule |
| A public endpoint | Rate limit, request size limit, request IDs in logs, no personal data in logs |
| Personal data (email, name, address) | What is kept and why, deletion or export, no analytics by default, an honest privacy note |
| A multi-step flow | Saved progress, resume, back without loss, a summary before submit, an error that says what to fix |
| Anything people will use on a phone | Offline or slow-network behaviour stated, targets of at least 44 px, input types that bring the right keyboard |
| Time (deadlines, holds, schedules) | Time zones named, one clock source, tests that control the clock |
| Anything that sends or promises something | A sample label while nothing is sent, or the real integration named as left to do |
| Uploads | Type and size limits, stored outside the web root, never executed |
| Admin or staff screens | Who is allowed in, an audit trail of changes |

Also true for every site: empty, loading, error and long-text states; keyboard use; reduced motion; a title, language and a way to find help. Those are handled by the frontend skill, not listed again here.

## Rules

- Name a need only with its reason. "Rate limiting" alone is a checkbox; "the signup endpoint is public and sends email" is a reason.
- A need the user struck stays struck. Say once what the risk is, then respect it.
- Never claim a need is met without the test or check that shows it. "No authentication" is a valid result when it is stated.
