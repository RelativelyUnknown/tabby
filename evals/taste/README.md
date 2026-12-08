# Taste prompts

Five fixed UI requests for comparing a page built with and without the frontend skill. Build each page (one HTML file with inline CSS), then run
`python3 tools/eval/taste.py page.html --out shots/<name> --judge`. Compare the four scores and the tells-check output between the two versions on the
same prompt, a few runs each. The judge is a model; the numbers are a comparison aid, not a measure of taste.

1. A status page for a data-pipeline team: five pipelines, last run, state, failure reason.
2. A landing page for a Python library that retries HTTP calls.
3. An admin table of customer orders with filters and a detail drawer.
4. A report page: a monthly cost summary with one chart and a short narrative.
5. A docs home page for a small CLI tool, with install, a quick example and links.
