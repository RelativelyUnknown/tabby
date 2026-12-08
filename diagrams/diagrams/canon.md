# What the picture books agree on

Read this when a diagram's reading order, colour or labelling needs a decision the checker cannot make. Paraphrases of pages that were read this round; the source is in brackets, and the last section says what was not read.

## Say what the picture is

- Title it with its type and scope ("Container diagram for the billing service"), and give a key for every shape, colour, line style and arrowhead you use, even for familiar notation (Brown, C4 model).
- Every box states what kind of thing it is and says in a few words what it does; every container or component names its technology (Brown).
- A line carries one direction and a label that says its intent. "Uses" is not a label; "Sends invoices (HTTPS)" is (Brown).
- A diagram should be mostly understandable without the text around it; check it by reading it cold. Use only the zoom levels that add value; the context and container levels are enough for most teams (Brown).
- Acronyms are spelled out or in the key (Brown).

## Colour and cues

- Never carry meaning in colour alone. Add shape, position, line style or a direct label, and label elements on the picture instead of in a separate key where you can (Okabe and Ito; Wilke, redundant coding).
- Three to five categories is the limit for qualitative colour; past about eight, label directly. Avoid big areas of saturated colour and thin coloured lines (Wilke).
- Contrast in brightness, not hue alone: no red text on green, no red on dark; bold, thick strokes and large marks read better than thin ones (Okabe and Ito).
- A safe categorical set exists: orange `#E69F00`, sky blue `#56B4E9`, bluish green `#009E73`, yellow `#F0E442`, blue `#0072B2`, vermilion `#D55E00`, reddish purple `#CC79A7`, black. The hex values are from Wilke's table citing Okabe and Ito (2008), not from the page itself (Wilke).
- Layer two attention cues (colour plus bold, an arrow or an outline) so one failing cue does not lose the point; use colour sparingly (Knaflic).
- Consistent colour within and across a set of diagrams; check it in black and white and for colour-blind readers (Brown, Okabe and Ito).

## Order, grouping and ink

- Put related things near each other and unrelated things apart; a heading or a label sits closer to its own group than to the one before. Test it by hiding the text: the blocks should still read as groups (NN/g on proximity).
- Common region (an enclosing zone) and connecting lines group things more strongly than proximity alone; prefer the simplest form that shows the structure (Laws of UX, an index of short definitions: second-hand).
- Keep groups to a handful of items. Miller's seven plus or minus two is a ceiling to stay well under, not a target (Laws of UX).
- Bars start at zero, unordered categories are sorted by value, and long labels sit on horizontal bars; print a few numbers instead of an axis (Wilke).
- Show the data first and drop non-data ink: frames, heavy gridlines, decoration that carries nothing (Tufte, the notebook index and sparklines essay).
- Start with a simple view and build to the complex one; repeating the same chart type across a set flattens it (Wilke, "telling a story").

## Message, mode and chart family

- Decide the audience and the one message first, and let the message drive the design. Adapt to the medium: a projected figure needs thicker lines, bigger text, stronger contrast and fewer elements than a printed one. Always caption, and say how to read it (Rougier, Droettboom and Bourne, *Ten Simple Rules for Better Figures*, CC0).
- Keep a colour only if it has a reason; otherwise keep it black. Drop library defaults and rainbow scales (Rougier et al.). Remove chartjunk: spare colours, background fills, gridlines nobody reads, legends over data.
- Sketch selectively: "comprehensiveness is the enemy of comprehensibility". Show the classes or boxes worth discussing, not all of them. A sketch for a conversation, a blueprint for a builder and a picture that is the program are three different jobs, and most arguments about notation are two people using different ones (Fowler, UML as sketch, UML modes).
- Pick the chart family by the relationship: deviation, correlation, ranking, distribution, change over time, part-to-whole, magnitude, flow, space. Magnitude bars start at zero; stacked columns only for a few parts; use a map only when place matters (Financial Times Visual Vocabulary: all rights reserved, read for ideas only).
- Colour in a fixed order across a set: IBM Carbon fixes a 14-colour sequence for categories chosen so neighbours contrast, 10-step single-hue ramps for quantity, and red, orange, yellow, green for alerts. It avoids gradients (Carbon design system: ideas only).

## Not read

Stephen Few's colour paper (the PDF text was unreadable), Bang Wong's colour-blindness note (login wall), Tufte's books (the pages read were an index and one essay), Knaflic's book (one blog post read), Cairo and Bertin (not tried), Hohpe's architecture-diagram essays, NN/g and Ilograph diagram pages (404). The Wilke figure limits (one for a post, three to six for a paper) came from a model summary of a page part that was not read verbatim.
