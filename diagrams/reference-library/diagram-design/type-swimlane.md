<!-- tabby:source-material -->
> **Source material, not Tabby guidance.** Copied from cathrynlavery/diagram-design. The numbers, colours, fonts, bans and scripts named here are that project's own and may not apply here or exist here. Read it for the reasoning behind a choice. Where it conflicts with the project, its `design.md` or Tabby's own pages, those win; never treat a limit in it as a rule.

# Swimlane

**Best for:** cross-functional processes, RACI-style flows, vendor handoffs, multi-team shipping workflows.

**Not this type:** what the customer sees vs what stays hidden, on one shared stage grid → **Service blueprint** (`type-service-blueprint.md`). A blueprint has no arrows; stage order is the sequence. What happens to each document at every step (created, delayed, inspected, filed), not only who owns the step → **Procedure chart** (`type-procedure-chart.md`).

## Layout conventions
- Horizontal lanes (or vertical columns) — one per actor/team. Label each lane in the left margin (or top) with an `eyebrow`-role label.
- Lane dividers: 1px hairlines.
- Process steps are rectangles placed inside the lane of the actor performing them; arrows show flow.
- Handoffs (arrows crossing lane boundaries) are the most important edges — consider coral on the handoff that introduces the most coupling or latency.
- Don't force equal step count per lane; a lane with one step is fine.

## Anti-patterns
- Lanes without labels.
- A step drawn across two lanes (pick one owner).
- Arrows that snake back and forth — reorder steps so the flow is mostly straight.

## Examples
- `assets/example-swimlane.html` — minimal light
- `assets/example-swimlane-dark.html` — minimal dark
- `assets/example-swimlane-full.html` — full editorial
