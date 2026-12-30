---
type: "evergreen"
title: "Coverage only fires when the decomposition behind it is grounded"
created_at: "2026-12-30T01:06:15Z"
updated_at: "2026-12-30T01:06:15Z"
inputs: ["notes-on-a-closer-look-at-claim-decomposition", "sequential-support-gates-keep-agreeing-sources-from-shipping-unsupported-answers"]
provenance_urls: ["https://arxiv.org/html/2403.11903", "https://hokstadconsulting.com/blog/rag-abstention-thresholds-balancing-errors-refusals", "https://arxiv.org/html/2607.10491", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://arxiv.org/abs/2005.11401"]
refutation_status: "untested"
answers_questions: ["How do sequential support gates treat agreement-of-sources vs coverage of claims when a corpus is adversarially corrupted: does coverage still fire or does blind agreement slip through?"]
---

# Coverage only fires when the decomposition behind it is grounded

Agent synthesis

Coverage only fires when the decomposition behind it is grounded. A support gate counts fully supported material claims against total material claims, but that count inherits every flaw of the decomposition that turned the passage into those claims.

The mechanism comes from [[notes-on-a-closer-look-at-claim-decomposition|the decomposition source]]: the number and nature of subclaims a metric scores depend entirely on the decomposition method, so a factual-precision score moves for the same text. High atomicity and coverage beat high coherence alone, and DecompScore, the count of subclaims supported by the original sentence, separates methods: 42.3 for the Russell/neo-Davidsonian approach built from manually atomized examples, about 32 for FActScore-style and Chen-style examples, 29.2 for PredPatt, 27.1 for CoNLL-U, and 20.0 for the WiCE Claim-Split method, less than half of the best. In-context examples drive decomposition more than prompt wording, and the manual examples of the Russell-style approach split the Hitchcock sentence's "suspenseful" from "thrilling" and always split "captivate and inspire", which other methods keep as one unit.

According to [[sequential-support-gates-keep-agreeing-sources-from-shipping-unsupported-answers|the support-gates note]], disagreement routes to abstention and blind agreement does not pass the gate, because the gate counts coverage of material claims, not agreement among sources. The gate has a blind spot: a coverage count is only as trustworthy as the subclaims behind it, and a bad decomposition can undercount real gaps or inject unclaimed information, so the gate fires as if the count were exact. Filtering subclaims that do not cohere with the original claim raises FActScore in 80 of 84 cases, which shows that coherence failure and support failure travel together.

Run decomposition with atomic, coherent, high-coverage subclaims, measure it with DecompScore, drop subclaims that do not cohere, and feed only the filtered subclaims into the coverage gate. Treat the coverage count as evidence of support, not as a substitute for full support of high-impact claims.

## Where it comes from

- [[notes-on-a-closer-look-at-claim-decomposition|A Closer Look at Claim Decomposition]]

## What this builds on

- [[sequential-support-gates-keep-agreeing-sources-from-shipping-unsupported-answers|Sequential support gates keep agreeing sources from shipping unsupported answers]]
