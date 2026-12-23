---
type: "evergreen"
title: "Surface-text routing sends each two-hop query down its own retrieval route"
created_at: "2026-12-23T16:08:51Z"
updated_at: "2026-12-23T16:08:51Z"
inputs: ["notes-on-regime-conditional-retrieval-theory-and-a-transferable-router-for-two-hop-qa", "sufficiency-gates-bound-multi-hop-retrieval-loops"]
provenance_urls: ["https://arxiv.org/html/2604.09019", "https://dev.to/shakti_mishra_308e9f36b5d/standard-rag-vs-agentic-rag-moving-retrieval-from-pipeline-stage-to-runtime-decision-2e1d", "https://research.google/blog/deeper-insights-into-retrieval-augmented-generation-the-role-of-sufficient-context/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How should a cheap router classify which queries decompose into multi-hop retrieval versus which are cheap single-hop lookups, and what are the cost and accuracy trade-offs of misclassification?"]
---

# Surface-text routing sends each two-hop query down its own retrieval route

Agent synthesis

Two-hop retrieval needs a route chosen per query, not a single strategy. Whether the hop-2 entity is named in the question or only in the bridge passage flips which retrieval route wins, so a cheap router over surface text can route each query instead of re-encoding the bridge for every one. In [[notes-on-regime-conditional-retrieval-theory-and-a-transferable-router-for-two-hop-qa|the regime-conditional-retrieval source]], that router is a five-feature logistic regression over comparison words, yes/no openers, question entity count, novel bridge entities and the relation-sentence fraction, trained on 881 embedding-score labels and run in under a millisecond; B-dominant queries fuse a relation-bearing sentence into the score at a frozen alpha of 0.25. On 2Wiki that improves R@5 by 5.6 pp (p<0.001), on MuSiQue zero-shot by 5.3 pp (p=0.002) with a 56.2% coverage limit on relation-sentence extraction, and on HotpotQA, near-ceiling and Q-dominant, by 1.1 pp (p=0.143), a no-regret trend. The gap to the oracle router is 4.6 pp of routing accuracy and only 0.2 pp of sentence extraction, and the adaptive alpha that helps in-domain (+6.6 pp) degrades MuSiQue to +2.6 pp and HotpotQA to -0.2 pp, so the frozen rule is the robust zero-shot choice. This extends [[sufficiency-gates-bound-multi-hop-retrieval-loops|the sufficiency-gate evergreen]]: the gate decides whether to continue, the router decides which retrieval route to take. Route two-hop traffic by surface-text regime, keep the frozen alpha, and budget the router's cost against the route.

## Where it comes from

- [[notes-on-regime-conditional-retrieval-theory-and-a-transferable-router-for-two-hop-qa|Regime-Conditional Retrieval: Theory and a Transferable Router for Two-Hop QA]]

## What this builds on

- [[sufficiency-gates-bound-multi-hop-retrieval-loops|Sufficiency gates bound multi-hop retrieval loops]]
