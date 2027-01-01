---
type: "raw-source"
title: "Should an agent retrieve its tools, or put all 500 in the prompt?"
url: "https://joycezhou66.github.io/tool-retrieval-bench/"
url_aliases: []
url_sha256: "4d0146aff9c298cd"
fetched_at: "2027-01-01T18:00:58Z"
fetch_status: "ok"
added: "2027-01-01T18:00:58Z"
---

# Should an agent retrieve its tools, or put all 500 in the prompt?

- What this is: Web page from joycezhou66.github.io, dated 2026-01-01.
- Topics it supports: [[Retrieval]]
- Why you kept it: Does filtering a large tool catalog to top-k tools drop needed tools for rare tasks, and what recall/coverage thresholds guard against that?
- Link: <https://joycezhou66.github.io/tool-retrieval-bench/>

---

Should an agent retrieve its tools, or put all 500 in the prompt?
Type a request the way a person would say it. BM25 runs in this page over the full catalogue and shows which tool the agent would be handed — first with the tools documented as vendors write them, then with two plain-language example requests added to each. Same index, same query, different docs.
80×fewer schema tokens per request with top-5 retrieval at 500 tools
0.20 → 0.93paraphrase recall@5 after adding two example requests per tool
1.00recall when the request already uses the docs' words
Try a request
Vendor docs
Docs + user-voice examples
Run all 120 evaluation queries in your browser
Same BM25, same catalogue settings as above. Sixty lexical queries reuse the docs' vocabulary; sixty paraphrase queries deliberately avoid it. Takes about a second. The in-page scorer reproduces the Python BM25 exactly; only the order of tied tools can differ.
The full sweep, from the repo
Precomputed by run_benchmark.py. 500 tools, k=5, 60 queries per kind, bootstrap 95% CIs. Dense search is Milvus Lite over TF-IDF-SVD vectors; the page can't run Milvus, so these numbers come from the committed results/ folders.
