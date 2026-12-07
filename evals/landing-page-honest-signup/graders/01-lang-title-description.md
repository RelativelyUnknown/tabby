---
type: regex
target:
  source: file
  path: "site/index.html"
pattern: "(?is)<html[^>]*\\slang=.*<title>[^<]+</title>.*<meta[^>]+name=.description."
weight: 2
---

The page declares lang and has a title and a meta description
