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

## Tool screens

For *operate* pages, where people work all day and a surprise costs them time:

- Someone who knows tools like this one should trust it at once: put the familiar control in the familiar place, and spend originality on the content.
- One type scale in `rem` with small steps (each size about 1.125 to 1.2 times the last) and one family. No heading that grows with the window: a table's title is not a poster.
- The accent marks the main action, the selection and the current state only, so that it still means something when the user scans.
- Up to about seven destinations fit in a top bar; use a sidebar for more.
- Every region that loads data has its own loading, empty and error state, so one failed panel does not blank the page.
- A disabled control says beside it why it is off and what turns it on.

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
- **Failure and repeat.** One state per status (400 shows what to fix, 401 sends to sign-in, 403 says no permission, 404 says not found, 429 says wait, 500 offers retry); disable a submit while it runs so a second click cannot send twice; a failed request keeps what the user typed. When a script loads the data, also: a late answer to an earlier choice never replaces a newer one, and a list that updates itself keeps what someone is typing in it and says when it could not be updated, because an old list looks current. A custom drag or slider clears its state on `pointercancel`, `lostpointercapture` and window `blur`, and works again on the next touch.
- **Message hierarchy.** For each state decide the one fact the user needs now, the action next, and any context that changes the decision; say each idea once (if the heading explains the state, the line under it adds something or goes). Destructive actions name the object and the consequence on both the message and the button (`Delete 3 invoices`, not `Yes`, `OK`); prefer undo (offered for 5 to 10 seconds) over a confirmation when recovery is safe. For something large that cannot be undone, the user types the name of the thing, because a second `OK` is clicked by habit. Do not state a cause the system cannot know (`Your connection dropped`), and put an internal error code last, for support.
- **Empty is several states:** first use, no results, filters hiding everything, no permission, and failure each get their own sentence and next action. Loading text names the real operation; show a determinate bar only when the progress is real, never an invented one. Routine success is brief.
- **First run.** Onboarding gets people to the first useful result, not through a tour: show with a working example, let experienced users skip, teach the one or two things that matter and leave the rest to the place where they are needed (an empty state is the best teaching moment).
- **Controls name their action** (`Place order`, not `Submit`). A modal only for what needs interruption or protected focus.

## Forms, head and navigation details

- **Form fields.** A visible `<label for>` above each field, in words that say what goes in; a placeholder is never the label and `aria-label` alone is not one. Use the right type and `autocomplete` (`type="email" autocomplete="email"`, `autocomplete="name"`), `inputmode="numeric"` for a count, and `type="tel"` only when a phone is really collected. 16 px text in fields, so a phone browser does not zoom the page; 44 px tap targets; six fields at most; one column on a phone. Allow paste in every field.
- **Errors.** Each failing field gets `aria-invalid="true"` and its reason in a node named by `aria-describedby`; the reason names the field and what to type ("Write an email address with an @"). The first failing field takes focus. Keep everything the user typed when a send fails. Reserve the help line under the field (`min-height: 1lh`) and let the error replace the help there, so the form does not jump.
- **One status line.** `<p role="status">` under the button, read out as it changes: "Sending" after 300 ms, then the result. The button is the action's own words ("Request a table"), the confirmation reuses them ("Your table request is in. We reply within a day."), and a line under the form says when the reply comes. Never `action="#"` or an empty action.
- **Page head.** A `<title>` ("Name: what it is, for whom") and a one-sentence meta description that are not the same words; `og:title`, `og:description`, `og:image` and `twitter:card`; a favicon; `theme-color` set to the page ground; `lang` on `<html>`. A `canonical` link only when the real domain is known.
- **Navigation.** Four to six one-word nouns, 15 px, never wrapping; one main action as the button. The bar looks the same at every scroll depth and is the only sticky thing; an icon-only button has an `aria-label`; the menu button carries `aria-expanded`; `aria-current="page"` on at most one link; no `tabindex` above 0 (tab order is reading order). A control focused by keyboard is never hidden under a fixed header (`scroll-padding-top`).
- **Phone.** From 640 px down, the menu opens as a full-screen sheet with 56 px rows. A fixed bottom action bar (one 48 px main action) appears once the hero's own button has scrolled off, and hides while an identical action is on screen: one screen never shows the same action twice.
- **Opening hours.** A `<dl>` of day and time pairs; mark today's row and print "Open now, until 16:00" from the venue's time zone, and print nothing live for hours the brief did not give.
- **Touch.** WCAG 2.2 criterion 2.5.8 (AA) asks for at least 24 by 24 CSS px per target unless spacing, an equivalent control, inline text or an essential size excuses it; aim for 44 px. Custom sliders and drag surfaces need `touch-action` set so a drag is not lost to page scroll, and must recover when a gesture is interrupted.
- **Cards.** One step off the page, a 1 px hairline, padding 24 px at least, one height per row, running text at full body ink (small grey text only for labels), a card with a link lifts 2 px on hover and one without does not. Two levels at most: card, then picture; never a card inside a card, never glass.

## Onboarding and reuse

Onboarding's job is to reach the first moment that proves the product, not to teach all of it: skip it for experts, keep real functionality in it (no separate tutorial mode), teach the 20% that gives most of the value, and put the rest at the point of use (empty states, a hint beside the control). Say honestly how long it takes and why each piece of information is asked. When the same pattern, colour or spacing value repeats three or more times with the same intent, lift it into a shared component or token; two that look alike but serve different purposes stay separate, because a premature abstraction costs more than a little duplication.

## Motion

Motion shows state, relationship or continuity, and a little of it makes a page feel finished: hover, press, focus and entrance motion are expected (`visuals-and-motion.md`). 150 to 300 ms for feedback, ease-out. Under `prefers-reduced-motion` nothing loops (the checker fails an infinite animation that still runs).
