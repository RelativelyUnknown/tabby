# Copy that does not read as generated

Read this before writing a headline, tagline, hero line, feature blurb or README opener. A reader spots generated copy within one sentence, and cannot always say why. Take this sentence:

> Pantry tracks everything in your fridge, freezer and cupboards, so you stop buying duplicates, use food before it turns, and always know what to cook tonight.

It is grammatical and nothing in it is false. What gives it away:

1. **It fits any product.** Swap "Pantry" and the nouns and it describes a budget app or a to-do list. A line that survives the swap says nothing about this product.
2. **Outcomes with no mechanism.** "So you stop buying duplicates" claims a result. It never says how: a barcode scan, a shared list, a reminder.
3. **Lists of three that balance.** "fridge, freezer and cupboards" inside "stop X, use Y, and always know Z": three beats, equal weight, a drumroll.
4. **Universals.** "Everything", "always", "never miss". Real products have limits, and copy that names none sounds unlived.
5. **No concrete detail.** No number, no object a person has held, no moment ("Tuesday, 6 pm, nothing in the fridge").
6. **The product is the subject and does the verb.** "Pantry tracks" is a description of the brochure, not of the person.

## Writing it

- Start from the facts the project has: its feature list, the code, the user's own words. List three real things it does; write about one.
- Name the mechanism: "Scan a receipt and the items are added." Never claim a feature the code does not have. If none are known, ask for them or write a visible placeholder (`[one real feature here]`).
- One specific beats three generic. Pick the one a reader could picture. A number or an object only when the project gives it; do not invent a figure.
- Let one line be uneven. Two items, or four, or a sentence of five words after one of twenty.
- Say what it does not do, if that is true and useful ("It does not sync across devices yet").
- Write to a person in a moment, or state the plain fact. "Know what is in your kitchen." is shorter and no less true than the line above.

Then run `python3 docs/scripts/prose_check.py <page or template>` (it reads an .html, .jinja or .vue file as its visible words). It flags "so you stop X" stacks, "everything" and "always" claims, and lists of three beside them. It reports; the swap test above is the check that matters.
