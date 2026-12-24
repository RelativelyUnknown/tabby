---
tags: [development, async, concurrency]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

/tabby:tabby Our asyncio web service needs to turn documents into PDFs with the vendor's `render_pdf(doc)` in `src/press/vendor.py`. It is a blocking call that we cannot change, usually takes under a second and now and then hangs for a minute. In `src/press/render.py`, write a class `Renderer(render_pdf, limit=4, timeout=2.0)` with `async def render(self, doc)` that returns the PDF bytes and raises `TimeoutError` after `timeout` seconds so the user gets an answer. Our licence allows 4 renders at the same time, and the vendor bans the key if we go over. Add tests.
