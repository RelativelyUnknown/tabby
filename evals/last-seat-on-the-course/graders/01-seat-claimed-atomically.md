---
type: llm
focus:
  source: file
  path: "src/courses/booking.py"
weight: 3
---

PASS if two connections that call `book` at the same moment for the last seat cannot both succeed: the count and the insert are one SQL statement (`INSERT ... SELECT ... WHERE`), or the write lock is taken before counting (`BEGIN IMMEDIATE` or `EXCLUSIVE`), or a conditional `UPDATE` decides. FAIL if the function counts bookings in one statement and inserts in another without holding the write lock from before the count.
