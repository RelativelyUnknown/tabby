# Diagram types

One section per type: architecture, sequence, state, entity-relationship, flowchart, swimlane, deployment, dependency, timeline, layers. Visual rules: [style.md](style.md). A UML type (sequence, state, class, component, deployment, use case, activity) follows [uml.md](uml.md) when the user asks for UML. Connectors: [connectors-and-icons.md](connectors-and-icons.md). Check before reporting: `python3 assets/diagram/check.py out.svg`.

## Architecture

**The reader asks:** What are the parts, and who talks to whom?

Boxes grouped by what they share: a process, a host, a repository, a trust boundary. Each group is a `zone`; a part outside every zone is external (a client, a third-party API).

- Builder: nodes in one or two rows, one zone per group, `main` connectors for the request path, `secondary` for the rest, `optional` for retry and build-time links. Example: `assets/diagram/examples/service-request.json`.
- One part feeding several (a router, a queue to its consumers): put the targets in a column and use the `z` route with `slot` ([../connectors-and-icons.md](connectors-and-icons.md)); example `assets/diagram/examples/fan-out.json`.
- Budget (here and below, a starting point: a picture past it is usually two pictures, so ask what the reader needs, not whether it fits): 9 nodes, 12 connections, one or two focal nodes (the part the reader came to understand).
- Name the node by what it is (`Queue`) and its role by what it runs (`redis list`). Ports and paths go in mono (`"mono": true`).
- Every part and arrow must be real: one you cannot point to in the code is marked as assumed or left out.
- Past 9 nodes: an overview with one zone per subsystem, then one picture per subsystem.

## Dependency graph

**The reader asks:** What depends on what?

Use it when fan-in or a cycle makes a tree wrong. Direction is "depends on": the arrow points at the dependency.

- Builder: put the most depended-on node at the right or bottom, the entry points at the left or top, so arrows run one way. A cycle is drawn as one `optional` connector back, with the label `CYCLE`; it is the finding, so make it the focal edge's neighbour.
- Group by package with zones when there are more than 9 modules, and show one picture per package.
- A picture of every import in a project is a hairball. Draw the modules the question is about and their direct neighbours only.

## Deployment

**The reader asks:** Where does it run?

Zones for hosts, regions or clusters; nodes for the artifacts that run there (a container, a process, a function); connectors for the traffic between them. Ports, image names and paths are technical values and go in mono.

- Builder: one zone per boundary, nested one level at most (a region holding two hosts), `"mono": true` on nodes whose role is a port or image (`:8000`, `api:1.4`).
- Show replicas as a count in the role (`3 replicas`), not as three identical boxes.
- Mark what is public: the edge from outside the outermost zone is the `main` connector.
- Budget: 9 nodes. Show what you can point to in the repository (a Dockerfile, a compose file, a manifest); anything else is marked assumed.

## Entity-relationship

**The reader asks:** What does the data look like, and how do the tables relate?

A table node per entity: its name, then one mono row per column that matters (key, foreign key, a column the reader needs), with the type at the right. A connector per relationship, labelled with its cardinality (`1 : N`).

- Builder: `rows: [["id","uuid"],["user_id","uuid"]]` makes a table node. Example: `assets/diagram/examples/shop-tables.json`.
- Show columns that carry meaning (keys, status, the columns a query filters on), not every column; say so in the subtitle when you leave some out.
- Connectors run from the foreign key's table to the referenced one in the direction a reader says it (`users` to `orders` for "one user places many orders").
- Budget: 6 tables. A schema of 20 tables is a set of pictures, one per aggregate.
- Physical detail (indexes, constraints) belongs in the migration, not in the picture.

## Flowchart

**The reader asks:** What are the steps, and where does it branch?

Steps in reading order, left to right or top to bottom, with a question node wherever the path splits. Use it for logic with real branches; a linear list of steps is a numbered list.

- Builder: a step is a node with an action icon; a decision is a node named as a question (`Retries left?`) with icon `git-fork` or `help`. Its two exits are labelled `YES` and `NO`, one `main` (the common path) and one `secondary`.
- Rejoin branches so the picture ends in one place; a dead end is a terminal node that says why (`Dropped`).
- Budget: 9 nodes. Two decisions in a row usually mean a table of cases is clearer.
- When who does each step matters, use the swimlane section below instead.

## Layer stack

**The reader asks:** What sits on what?

Stacked abstraction levels, each a band that depends only on the one below it (application over library over runtime over operating system).

- Builder: one `zone` per layer, stacked, labelled; two or three nodes inside each; `v` connectors only where a layer calls the next. A connector that skips a layer is the finding.
- Order: the layer users touch on top.
- Budget: 5 layers, 9 nodes. If everything calls everything, it is not layered, and a dependency graph is the honest picture.

## Sequence

**The reader asks:** In what order do things happen between parts?

One column per participant, time running down, a horizontal arrow per message. The builder does not draw lifelines: draw it by hand with the contract in [../style.md](style.md), the same tokens and the same pill labels.

- Header: each participant is a node-style box in a row at the top; a dashed `line`-colour lifeline drops from it.
- Messages: a solid arrow for a call, a dashed arrow for a return. The label names the call (`POST /orders`), above the arrow, on a pill if it crosses a lifeline.
- Activation: a narrow `accent-tint` bar on the lifeline while a participant works. At most one focal message.
- Budget: 5 participants, 12 messages. Past that, split by phase (a happy path and a failure path are two pictures).
- Alternatives (`alt`, `loop`) are a labelled `zone` behind the messages they wrap; more than one nesting level means the flow belongs in a flowchart or in prose.

## State machine

**The reader asks:** What states can one thing be in, and what moves it?

A node per state, a connector per transition, labelled with the event that causes it. The start is where the reader looks first; terminal states say so in their role (`closed`).

- Builder: states in one row along the happy path (`main` connectors), exits and error states below it (`optional`, routes `vh`, `below`). Example: `assets/diagram/examples/order-states.json`.
- Focal: the state where the interesting work happens, not the first one.
- A guard goes in the label (`PAID`, `NO STOCK`), never in a second line of small text.
- Budget: 9 states, 12 transitions. A state with transitions to every other state is a flag in disguise; merge or split it.
- Every state and event comes from the code or the user; one you cannot point to is marked as assumed.

## Swimlane

**The reader asks:** Who does each step, and where does work change hands?

One horizontal band per actor (a person, a team, a service), steps inside their owner's band, connectors crossing bands where work is handed over.

- Builder: one `zone` per lane, full width and stacked, labelled with the actor; nodes inside; connectors between lanes use `vh` or `v`. A handoff is the connector worth labelling.
- Lane order follows the flow: the actor who starts is on top.
- Budget: 4 lanes, 9 steps. More lanes usually mean two processes.

## Timeline

**The reader asks:** When did or will things happen, and in what order?

Events in one row, in time order, each with its date in the role line. Equal spacing means order only; if the gaps carry meaning (a year of nothing), say so in the subtitle or space the nodes to scale.

- Builder: nodes in one row joined by `secondary` connectors, no labels; the focal node is the event the reader should remember. Mark a future event with an `optional` connector into it.
- Budget: 9 events. Two timelines compared are two rows with the same scale.
- A date list with nothing to say about the gaps is a table.

## Class structure

**The reader asks:** What are the classes, what do they own and inherit, and what do they only use?

A table node per class: the name, then one row per attribute or method that matters (`name: type`, `method(arg) -> Return`), attributes before methods; mark an abstract class or a `Protocol` in the role line. The builder has one arrowhead, so say the relationship in the connector's label instead of the UML ending: `extends`, `implements`, `owns` (the owner's lifecycle covers the part), `has` (independent), `uses`. Solid for ownership and inheritance, dashed for `implements` and `uses`. The focal node is the class being added or changed.

- Budget: 8 classes, 5 rows each. Hide private helpers and plumbing; say what you left out in the subtitle.
- Draw a module's classes only when the reader needs the shape of the model. A dependency graph answers "what imports what"; a class picture answers "what is this made of".
- Not here: call order (sequence), lifecycle (state machine), tables (entity-relationship).

## Data pipeline and storage tiers

**The reader asks:** How does data move and change, and what quality does each stage hold?

For a pipeline across roles, use a swimlane whose nodes name the payload in and out (`raw files`, `table`, `report`) and the tool at each step; one focal stage (the one the reader must understand). For a tiered store (raw, cleaned, aggregated, archive), use a layer stack or one column per tier, each stating its format, who writes it, what an example row looks like and the promotion step to the next tier (`remove PII`, `deduplicate`). Label units and retention (`kept 5 years`).

- Budget: 4 lanes and 6 steps, or 3 to 6 tiers.
- Do not merge storage and processing in one box: a store has a format, a step has a tool.

## Branches and releases

**The reader asks:** What happened on which branch, and where did the merge come from?

One horizontal lane per branch (2 to 5), trunk on top, commits left to right, a merge drawn as a commit with two parents on different lanes. Use it to explain a release cut, a hotfix or a backport. Prefer a timeline when dates matter and there is no branching.

## More types, and when each is the right one

These are the types that recur, not a closed set: for a question none of them fits, design the picture from what the reader must see, and keep the same rules (one focal item, labels on clean ground, nothing invented).

From the diagram-design type guides (MIT), reduced to the choice and the mistakes that recur. The builder places boxes and arrows; for the shapes below, hand-write the SVG and run `check.py` on it. For each, one accent goes on one focal item and nothing else.

- **Fishbone (root cause).** One effect at the head of a horizontal spine, causes grouped by category on bones drawn with right-angle elbows (`check.py` fails diagonal segments), sub-causes as short ticks. Use it for a post-mortem, where the reader should see what was investigated and not only the conclusion. Five bones at most per page; exactly one bone is the confirmed cause. Diagonals are allowed here and nowhere else.
- **Loop.** A ring of 5 to 8 stations, the last feeding the first, with one hub that every pass writes state to (dashed write-back spokes). If the path ends or branches, it is a flowchart; if the centre holds no shared state, it is a plain cycle.
- **Event modelling.** Numbered stages left to right in three fixed lanes: commands (imperative, "Place order"), events (past tense, "Order placed") and read models. Commands emit events, events project to read models; draw a link only when the source states it, and do not space stages as if they were elapsed time. Six stages at most. For calls and replies between actors use a sequence diagram.
- **Quadrant.** Two independent axes, one word at each arrow tip, no glyphs or "high/low" in the label, items as small dots with labels beside them, at most about twelve. Never label an axis at its midpoint, never place a dot on an axis line, never colour the four quadrants differently. A 2×2 of named scenarios (double-ended axes, a short description in each cell) is a variant; position inside a cell means nothing there.
- **Sankey.** The one type where band thickness is data, so the printed number and the bar height must agree. Bands meet the bars square (both curve controls on the horizontal midpoint) and labels sit on clean paper, never on a mask box.
- **Waterfall.** A start total becomes an end total through signed steps. Each floating bar needs a connector carrying the running total; show the sign with fill and direction and not hue alone; never truncate the value axis; more than one subtotal means two walks.
- **Heatmap.** A matrix where one cell or cluster stands out. One hue ramp for quantity (not a hue per row), a short discrete ramp strip and not a continuous colour bar, a focal accent on one cell.
- **Kanban.** A snapshot of work by state, so no arrows between cards. At most four cards per column (aggregate the rest into a count), and every in-process column states its WIP limit.
- **Journey.** What a person does across at most six stages and how it feels at each. The sentiment curve is the point: five named levels, not a 0 to 100 score, no emoji. With no feeling to name, draw a process or a timeline.
- **Service blueprint.** Customer actions and frontstage above a line of visibility, backstage and support below it, on one stage grid. No sentiment curve (that is a journey) and no arrows crossing layers (that is a swimlane).
- **Gantt.** Tasks with real start and end dates, grouped in phases. At most 12 tasks and 5 parallel tracks. Dates go on the axis, not in the bar labels. Add dependency arrows only when one is essential.
- **Packet or record layout.** Fields at their true bit or byte widths on a shared ruler with absolute offsets. A 32-bit row has boundaries 0 to 31, and the offset does not reset on each row. Show reserved bits, and mark an illustrative layout as one.
- **Requirement traceability.** Source, requirement, design element and test in four fixed columns, with every ID from a supplied source. Show a missing link as a gap; never paint it green.
- **Org chart.** Who owns what. Do not draw every box alike: the front door, the specialists and the escalation path should read differently. Draw an owner that is not wired up as dashed.
- **Tree, nested, pyramid, venn.** Split a tree of five levels or more. Use two node widths at most, no diagonal connectors and no skipped levels. Nested rings stop at six levels with even padding. A pyramid has fewer than seven layers, with widths that follow the real drops. A Venn diagram labels every region and sizes circles by their sets.
- **Charts drawn as figures (bar, line, scatter).** Bars start at zero and stop at about eight without grouping. Lines share a baseline, use a polyline and not a spline, and carry five series at most. A scatter labels only the focal point and one or two outliers, and adds no trend line the data does not support. One accent on one mark.

### Four more, for design records and plans

- **Architecture delta (before and after).** For a migration, a service extraction or an integration change. Copy `examples/before-after.json`: a Before zone above an After zone, and After starts as a copy of Before's coordinates so the reader's mental map holds; move a component only when the move is the story. Mark each part that differs with `"change"` (`added`, `removed`, `changed`, `moved`): the builder prints the word on the part and dashes a removed one, so the change reads without colour. A removed part is drawn in Before only. Say in the subtitle what stays. Draw a part that did not change in both zones, and leave out one that has nothing to do with the change. The budget of 9 nodes counts both zones; split a bigger migration into subsystems and never drop edges to fit. Two versions of a configuration with no topology story belong in a table.
- **Access matrix.** Components as rows (2 to 14), roles as columns (2 to 6), and a permission word in each cell from a closed list such as full, read-write, read, none. At most one focal cell. Use it to answer "who can do what"; for "who can talk to what", draw the integration topology.
- **Story map.** Activities in narrative order across the top (five at most), the steps under each, and release slices as horizontal bands below, with a release cut line under the first slice. A map with no cut line is a backlog in a grid. Order columns by the story and not by priority, write cards as outcomes a user sees (not "refactor the charting service"), and name slices by scope (MVP, Release 2, Later) and not by quarter. Accent only the cut line and the riskiest card.
- **Wardley map.** Components placed by visibility to the user (top to bottom, no numbers) and by evolution in four bands: genesis, custom-built, product, commodity. Place each in a band, not at "6.5". Every component links to what it depends on, and movement arrows only point toward commodity, at most two. It says what to build and what to buy, not how requests flow; use the architecture type for that. When task durations and dependencies are supplied, a critical-path network computes early and late times (finish = start plus duration; float = latest start minus earliest start) and marks only the zero-float tasks critical.
