# Layout, modes and states

## Mode follows the visitor's job

| Mode | Visitor | Layout | Motion |
| --- | --- | --- | --- |
| **Persuade** (landing page, project site) | decides in seconds | one message per screen, one primary action, strong hierarchy, real content over decoration | one authored entrance at most |
| **Operate** (dashboard, admin, internal tool) | does the same task all day | consistent placement, density that scans, tables for tabular data, keyboard for everything, nothing that makes them wait | feedback only: 150 to 300 ms, no page-load choreography |
| **Read** (docs, reference) | looks something up | a 60 to 70 character column, a sidebar that shows where they are, search, anchors, code blocks that copy | none |

A page has one mode. A project site that is both a pitch and a reference is two pages.

## Layout

- Design at 390 px and at 1280 px; the page never scrolls sideways (the checker fails it). Let content decide breakpoints.
- Equal left and right edges. One column of text, one grid for cards, no third.
- Tabular data is a table: sticky header, right-aligned numbers, row hover, sortable only if sorting is real. A grid of identical cards is for items that are really peers (and never cards inside cards).
- Hierarchy by size and weight first, then space, then colour. Squint: the one thing that matters should still show.
- Real content. A screen with `Lorem ipsum`, round-number metrics or made-up customer logos is not finished; use the project's own data or say it is a placeholder.

## States: every interactive thing, designed

default, hover, focus (keyboard), active (pressed), disabled, loading, empty, error, success. If one is missing the screen is unfinished.

- **Empty:** says what belongs here and what to do next, with the action.
- **Microcopy:** a button is the verb of its action (`Book a fitting`); `Continue` only as the second step of a flow. An error says what happened, why if known, and what to do, with no `Oops` and no exclamation mark. An empty state says what is empty, why it matters and offers one action.
- **Error:** names the problem and the way out (`The file is over 5 MB. Choose a smaller one.`), next to the thing that failed, never only in colour.
- **Loading:** a spinner only after 150 to 300 ms, and once shown at least 300 ms so it does not flash; past 2 s say what is happening (`Loading your invoices`). Show the shape of what is coming; keep the control's size; a spinner that runs forever is an error state in disguise.
- **Forms:** a visible label above every field (a placeholder is not a label), help text before the mistake, validation after the field is left, keep what the user typed when something fails.
- **Interaction floor** (each is checkable): `:focus-visible` styling on every interactive element; `prefers-reduced-motion` honoured; `tabular-nums` on figures that align; `color-scheme` set so form controls follow the theme; filters and tabs live in the URL; a destructive action asks for confirmation or offers undo.
- **Real inputs, not the sample row.** Try a 100-character name, an empty field, one emoji, 1,000 items, no data. Let text wrap (`overflow-wrap: anywhere`; `min-width: 0` on flex and grid children that hold text) and give a text container room to grow: translations run 30 to 40% longer than English, so no fixed-width buttons or labels.
- **Locale.** Use logical properties (`margin-inline-start`, `padding-inline`) so a right-to-left language flips without new CSS; format dates, numbers, currency and plurals with the locale tools (`Intl`, or Babel and `gettext` on the server), never string-built; keep storage in UTF-8 and do not strip zero-width joiners from user text.
- **Failure and repeat.** One state per status (400 shows what to fix, 401 sends to sign-in, 403 says no permission, 404 says not found, 429 says wait, 500 offers retry); disable a submit while it runs so a second click cannot send twice; a failed request keeps what the user typed. A custom drag or slider clears its state on `pointercancel`, `lostpointercapture` and window `blur`, and works again on the next touch.
- **Message hierarchy.** For each state decide the one fact the user needs now, the action next, and any context that changes the decision; say each idea once (if the heading explains the state, the line under it adds something or goes). Destructive actions name the object and the consequence on both the message and the button (`Delete 3 invoices`, not `Yes`, `OK`); prefer undo over a confirmation when recovery is safe.
- **Empty is several states:** first use, no results, filters hiding everything, no permission, and failure each get their own sentence and next action. Loading text names the real operation; show a determinate bar only when the progress is real, never an invented one. Routine success is brief.
- **First run.** Onboarding gets people to the first useful result, not through a tour: show with a working example, let experienced users skip, teach the one or two things that matter and leave the rest to the place where they are needed (an empty state is the best teaching moment).
- **Controls name their action** (`Place order`, not `Submit`). A modal only for what needs interruption or protected focus.

## Motion

Motion shows state, relationship or continuity, and a little of it makes a page feel finished: hover, press, focus and entrance motion are expected (`visuals-and-motion.md`). 150 to 300 ms for feedback, ease-out. Under `prefers-reduced-motion` nothing loops (the checker fails an infinite animation that still runs).
