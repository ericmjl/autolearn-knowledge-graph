---
type: "evergreen"
title: "Top-k tool retrieval cuts tokens, but paraphrase recall hinges on example requests"
created_at: "2027-01-01T18:04:32Z"
updated_at: "2027-01-01T18:04:32Z"
inputs: ["notes-on-should-an-agent-retrieve-its-tools-or-put-all-500-in-the-prompt", "merging-overlapping-tools-and-filtering-to-top-k-beats-description-polish"]
provenance_urls: ["https://joycezhou66.github.io/tool-retrieval-bench/", "https://arxiv.org/html/2510.20036", "https://agentengineering.org/articles/designing-tools-for-agents/", "https://addyosmani.com/blog/ai-coding-workflow/", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["Does filtering a large tool catalog to top-k tools drop needed tools for rare tasks, and what recall/coverage thresholds guard against that?"]
---

# Top-k tool retrieval cuts tokens, but paraphrase recall hinges on example requests

Agent synthesis

Filtering a large catalog to top-k tools cuts schema tokens by roughly 80x at the top 5, but that saving is only real if the retriever hands the agent the right tool, and recall is a property of the documentation rather than of k.

In [[notes-on-should-an-agent-retrieve-its-tools-or-put-all-500-in-the-prompt|the paraphrase-recall source]], BM25 over a 500-tool catalog with vendor-style docs hands the wrong tool to most paraphrase queries: recall@5 is 0.20. Two plain-language example requests added to each tool lift recall@5 to 0.93, and requests that already use the docs' own words hit 1.00. The sweep pairs 60 lexical and 60 paraphrase queries against bootstrap 95% confidence intervals, and the page's headline numbers come from BM25; the dense Milvus Lite numbers, over TF-IDF-SVD vectors, come from committed results folders.

The complementary case comes from [[merging-overlapping-tools-and-filtering-to-top-k-beats-description-polish|the merging note]]: hygiene on the pool, an automated merger and hybrid sparse-plus-dense retrieval, cuts context from 32,563 to 469 tokens on BFCL while lifting selection accuracy 8.8% across GPT-4o, LLaMA-3.3-70B and Command-R-08-2024. That saving and the paraphrase gap sit on the same axis: a 98.6% context cut that returns the wrong tool for a paraphrased request is not a saving. The guard is cheap, two example requests per tool, and k should be sized from the measured paraphrase recall rather than from the token saving alone, with the long tail reachable behind a larger top-k or a search fallback instead of dropped. (see: [[merging-overlapping-tools-and-filtering-to-top-k-beats-description-polish|merging overlapping tools and filtering to top-k beats description polish]])

Write two example requests into every tool description before you trust the filter, and size k from measured paraphrase recall, not from the token saving alone.

## Where it comes from

- [[notes-on-should-an-agent-retrieve-its-tools-or-put-all-500-in-the-prompt|Should an agent retrieve its tools, or put all 500 in the prompt?]]

## What this builds on

- [[merging-overlapping-tools-and-filtering-to-top-k-beats-description-polish|Merging overlapping tools and filtering to top-k beats description polish]]
