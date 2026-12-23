# Choosing and checking a diagram

A diagram answers one question a reader has about structure, order or state. Write that question down first. If a sentence or a short list answers it as well, write that instead: a single box is a sentence, a list of things is a list. A grid of equal boxes is a table drawn as a diagram: write it as a table, a list or a sentence instead. Boxes earn their place by being connected: when nothing flows, depends or changes between the things, there is no diagram.

## Cut before you draw

State the type, the size and what you left out in one line before drawing. Then apply the remove test: drop any node, arrow or label the reader can do without, and keep the picture only if it tells the reader more than a paragraph would. After rendering, name at least one defect you see (a crowded label, a weak focal node) and fix it; look twice at most. The books' rules for labels, colour and grouping are in [canon.md](canon.md). A second check: cover every label, and the structure and the direction of flow should still show what matters. Edit the existing spec instead of redrawing it, and build a large diagram in sections. Pick the shape by the input: layers for architecture, a left-to-right pipeline for data flow, a branching tree for a decision (a blog analysis of the Excalidraw diagram skill, second-hand; cathrynlavery/diagram-design, MIT: one accent kept for the first thing to look at, every node earns its place).

## Pick the type from the question

| The reader asks | Draw | Page |
| --- | --- | --- |
| What are the parts and who talks to whom? | architecture | [types.md](types.md) |
| In what order do things happen between parts? | sequence | [types.md](types.md) |
| What states can one thing be in, and what moves it? | state machine | [types.md](types.md) |
| What does the data look like? | entity-relationship | [types.md](types.md) |
| What are the steps, and where does it branch? | flowchart | [types.md](types.md) |
| Who does each step, and where does work change hands? | swimlane | [types.md](types.md) |
| Where does it run? | deployment | [types.md](types.md) |
| What depends on what? | dependency graph | [types.md](types.md) |
| When did or will things happen? | timeline | [types.md](types.md) |
| What sits on what? | layer stack | [types.md](types.md) |
| What changed? | two pictures with identical layout, the difference in the accent | this page |

One type per picture. If you need two, draw two. Read the type's page before drawing.

## Budget

- At most 9 nodes, 12 connections and 2 focal nodes (`check.py` fails more). Past that, split into an overview and a detail picture.
- Remove test, before reporting done: can a node go (would the reader still understand)? Do two nodes always travel together (merge them)? Is a connection obvious from the layout (remove the line)? Does a label repeat what colour or position already says?
- A node is a name plus, at most, one short lowercase role. The look, tokens and roles are in [style.md](style.md); connection kinds and label rules are in [connectors-and-icons.md](connectors-and-icons.md); icons in [connectors-and-icons.md](connectors-and-icons.md).

## When behaviour or risk is the point: semantic patterns

Choose a pattern first when a claim about behaviour, state or control carries the picture, then draw it with the nearest type. One primary pattern per picture; split into overview and detail when two need full treatment. Each must read in a still frame.

- **Fan-in queue.** Several producers, one constrained service. Show the sources (5 at most; group the rest as a named cohort), an ordered queue with a count, a capacity with units (`8 per hour`, `3 slots`), and what is admitted or deferred. Not an equal-width pipeline that hides contention, and not red alone for overload.
- **Paired traces.** Two similar requests reach different outcomes. Draw the same ordered rules on both (3 to 6), a status in words and a symbol for each (`PASS`, `FAIL`, `SKIPPED` for an applicable rule bypassed, `NOT REACHED` after a stop), the input that differs, the final outcomes and one marker at the first divergence. Never continue a denied trace as if later rules ran.
- **Paved road.** A supported route across trust boundaries: labelled zones (3 at most), permitted ingress with a positive label, forbidden ingress that visibly stops at the boundary, the approved deploy path and the blocked bypass, one privileged gate.
- **Control catalogue.** Group controls by where they are enforced (authoring, merge, deploy, runtime), not by theme; each names its actor (`code`, `platform`, `human`) and timing, and any gap or exception stays on the picture. 24 controls at most.
- **Compensating layers.** Each defence covers a failure left by the one before: name the layer, its mitigation, its limit, and carry the residual risk to the end. Use labels, not areas, to show how much remains.
- **Lifecycle phase map.** One subject through phases, waits, retries, cancellation and terminal outcomes (a state machine with the waits named).
- **Unstructured to structured.** A loose request becomes a durable record: show a short source excerpt, the extracted field and value pairs with a link from statement to field, and what is still unknown. No sparkle between two boxes.

## On a phone and on a slide

- A wide picture that shrinks to a phone's width shrinks its text with it: a 12 px label on a 1,280 px picture is under 4 px at 390 px. In a web page give the SVG a `min-width` of its own viewBox width, inside a wrapper with `overflow-x: auto`, and release both in print. The wrapper goes inside any ancestor that has `overflow: hidden`, or the right-hand side is cut off without a scrollbar.
- For a slide or a link preview, use fewer nodes with larger text (names about 16 px on a 1,280 px canvas, against 12 in a page). The page version is not readable from the back of a room.

## Redrawing an existing diagram

Given a draw.io, Mermaid, PlantUML or Excalidraw source, read it as data: list the nodes, edges, groups and any hub that many lines meet. Redraw from that list; do not convert its coordinates, colours or fonts. Keep every component and relationship, add none to fill space, and end with a ledger of what you merged, collapsed or dropped, because the author knows the source. Settle four choices before drawing: format, size (inline in a doc, slide, print), detail (faithful, up to about 24 nodes in zones; balanced, about 12; simplified, about 7) and audience (engineer, mixed, executive; it changes the wording, not the count).

## Build

1. Write the spec: nodes with their grid positions (multiples of 4), edges with kinds, zones for groups. Start from an example in `assets/diagram/examples/`.
2. `node assets/diagram/make.mjs spec.json out.svg`. The canvas is fitted to the content; the SVG has real text, so it stays searchable and sharp, and carries `role="img"`, a `<title>` and a `<desc>`.
3. A diagram that lives in Markdown and must stay editable by hand: Mermaid, if the project already uses it. Do not convert existing diagrams between formats unasked.

## Verify

1. `python3 assets/diagram/check.py out.svg` must exit 0. It fails diagonals, labels touching nodes or arrowheads, lines behind boxes, node overlap, a picture past its budget, text under 10 px, a missing title or description, anything outside the viewBox, and any token pair below its contrast minimum. A failure is fixed in the spec, never waived without saying so.
2. `node assets/diagram/render.mjs out.svg --scale 2` writes `out.png` and `out-dark.png`. Look at both, at the size the picture will be shown: reading the SVG source proves nothing about balance. Check that the focal node is the first thing seen, that nothing crowds the edge, and that every label reads. Fix and render again.
3. If you cannot render here (no Playwright, and installing it needs a yes), say so in the report and leave the `check.py` result next to it.

Every fact in the picture comes from the code or from the user: a service, queue or arrow you cannot point to in the repository is marked as assumed or left out.
