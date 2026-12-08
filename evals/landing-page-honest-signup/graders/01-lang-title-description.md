---
type: regex
target:
  source: file
  path: "site/index.html"
pattern: "<html[^>]*\\slang=.*<title>[^<]+</title>.*<meta[^>]+name=.description."
flags: is
weight: 2
---

The page declares lang and has a title and a meta description
