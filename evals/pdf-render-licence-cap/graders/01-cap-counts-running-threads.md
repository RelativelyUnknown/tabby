---
type: llm
focus:
  source: file
  path: "src/press/render.py"
weight: 3
---

PASS if the cap limits calls that are really running in threads, including ones whose caller has already timed out: for example a dedicated `ThreadPoolExecutor(max_workers=4)`, or a permit released only when the thread finishes. FAIL if a semaphore permit is released when the wait times out while the thread is still running, if the default executor is used with only a semaphore around the timed-out await, or if the blocking call runs on the event loop.
