# UML diagrams

Notation follows UML 2.5.1 (OMG formal/17-12-05). Use it when the user says "UML" or names a type that is itself a UML diagram (sequence, class, state machine, activity, component, deployment, use case). The look still comes from `design.md` ([style.md](style.md)): colours, fonts, borders and corner radius change, notation never does.

**Notation beats look.** Where the standard needs a shape, keep it and say so in the reply: state and action nodes stay rounded under `radius: 0`; an actor stays a stick figure under `icons: false`; guards stay in `[brackets]`. A type the user did not name as UML (a plain "flowchart", "architecture") uses the ordinary builder.

Set `"type"` in the spec to one of `state`, `activity`, `class`, `usecase`, `component`, `deployment` or `sequence`. Nodes take a `shape`, edges a `uml` kind, and labels keep their case. `check.py` then also runs the `uml-*` rules for that type. Examples: `assets/diagram/examples/uml-*.json`.

| Type | Node shapes | Connectors (`uml`) | What the checker holds you to |
|---|---|---|---|
| `state` | `initial`, `state` (`activities`: `entry / x`, `do / y`, `exit / z`), `decision`, `bar` (fork/join), `final` | `transition`, label `event [guard] / action` | one initial node with nothing entering it; a final node with nothing leaving it; every state reachable |
| `activity` | `initial`, `action`, `decision`, `merge`, `bar`, `final`, `flowfinal` | `flow` | one initial node; every decision has two or more exits, each labelled `[guard]` or `else`; a final node (WARN) |
| `class` | `class` (`stereotype`, `attrs`, `ops`; members `+ name: Type`, `- x`, `# x`) | `association`, `navigable`, `aggregation`, `composition` (diamond at the whole, the `from` end), `generalization` and `realization` (hollow triangle at the `to` end), `dependency`; `mult: ["1", "0..*"]` for the two ends, `role: [a, b]` | no generalization cycle |
| `usecase` | `actor`, `usecase`; the system boundary is a zone with `"square": true` | `association` (actor to use case), `include` and `extend` (dashed, open arrow, labelled `«include»` / `«extend»`), `generalization` | actors reach only use cases; include and extend join two use cases and carry their stereotype |
| `component` | `component`, `class` (an interface: `stereotype: "interface"`) | `dependency` (dashed, arrow at the supplier), `realization`, `association` | |
| `deployment` | `node` (`stereotype`: `device`, `execution environment`), `artifact`, `component` | `association` (the communication path, labelled with the protocol), `deploy` (`«deploy»`, dashed), `manifest`, `dependency` | every artifact deployed on a node (WARN) |
| `sequence` | `participants` (`kind: "actor"` or an object) | `messages`: `sync` (filled head), `async` (open head), `return` (dashed), `create`, `destroy`, `self`; `op` fragments (`alt`, `opt`, `loop`, `par`, `break`) with `guard` and `else` | a lifeline per participant; return and create messages dashed |

Rules that are easy to get wrong:

- **Direction of the diamond:** it sits at the whole. `composition` from `Order` to `OrderLine` puts the filled diamond on `Order`. Composition means the part cannot outlive the whole; if it can, use `aggregation`, or a plain association when you cannot tell.
- **Triangle:** it points at the more general thing (the superclass) or at the interface a class realizes. Realization is dashed, generalization is solid.
- **A state machine is not a flowchart.** Its nodes are states the thing waits in; its connectors are events. Name states with nouns or adjectives (`Paid`), events with verbs (`pay`).
- **An activity decision** has guards that cover every case once. Use `else` for the leftover. A decision chooses; a `bar` splits into parallel flows and joins them.
- **Use case names** are a verb and an object (`Place order`). Actors are roles, not people; a system calling another system is an actor too.
- **Sequence:** time runs down; participants go left to right in the order they first appear; a sync call with its return opens and closes an activation bar on its own. Show only the messages that carry the story; a call you cannot point to in the code is marked `(assumed)` in the label.
- **Budget:** a UML picture may hold 16 elements and 24 connectors before it is two pictures. Split a class diagram by package, a sequence diagram by scenario.

A type with no builder support here (package, object, communication, timing, interaction overview, composite structure, profile) is drawn by hand as a UML diagram only if the user asks, and then the reply says it was not checked by the builder.
