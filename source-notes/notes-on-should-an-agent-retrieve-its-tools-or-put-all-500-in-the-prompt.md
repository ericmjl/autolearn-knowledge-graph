---
type: "source-note"
title: "Notes on: Should an agent retrieve its tools, or put all 500 in the prompt?"
raw: "should-an-agent-retrieve-its-tools-or-put-all-500-in-the-prompt"
url: "https://joycezhou66.github.io/tool-retrieval-bench/"
created_at: "2027-01-01T18:01:15Z"
updated_at: "2027-01-01T18:01:15Z"
---

# Notes on: Should an agent retrieve its tools, or put all 500 in the prompt?

- Source: [[should-an-agent-retrieve-its-tools-or-put-all-500-in-the-prompt]]
- Link: <https://joycezhou66.github.io/tool-retrieval-bench/>

## What it says

The page benchmarks BM25 retrieval over a 500-tool catalogue and lets a reader type a request in plain words to see which tool an agent would be handed, first with vendor-style docs and then with two plain-language example requests added to each tool. The headline result: top-5 retrieval cuts schema tokens by roughly 80x, but paraphrase recall@5 starts at 0.20 against vendor-style docs and rises to 0.93 once two example requests are added per tool. Lexical recall is 1.00 when the request already uses the docs' own words. The full sweep precomputes 120 queries (60 lexical, 60 paraphrase) with bootstrap 95% confidence intervals, and the page notes the dense-search numbers come from a separate Milvus Lite run over TF-IDF-SVD vectors.

## Claims drawn from this source

- **Top-5 retrieval cuts schema tokens ~80x at 500 tools.** With 500 tools, retrieving the top 5 instead of putting everything in the prompt cuts schema tokens per request by about 80x.
- **Paraphrase recall@5 rises 0.20 to 0.93 with two example requests per tool.** Vendor-style tool documentation drops paraphrase recall@5 to 0.20; adding two plain-language example requests per tool lifts it to 0.93.
- **Lexical recall is 1.00 when the request uses the docs' own words.** When the request already uses the documentation's vocabulary, recall is 1.00.
- **The sweep mixes lexical and paraphrase queries.** The 120 evaluation queries include 60 that reuse the docs' vocabulary and 60 that deliberately avoid it, run against the same catalogue and settings.
- **Results carry bootstrap 95% CIs and a dense-search path.** The full sweep is precomputed by run_benchmark.py with 500 tools, k=5, 60 queries per kind, and bootstrap 95% confidence intervals; dense search uses Milvus Lite over TF-IDF-SVD vectors, with numbers coming from the committed results/ folders.
