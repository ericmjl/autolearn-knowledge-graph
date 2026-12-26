---
type: "evergreen"
title: "Per-class abstention thresholds make restraint a product decision"
created_at: "2026-12-26T12:13:22Z"
updated_at: "2026-12-26T12:13:22Z"
inputs: ["notes-on-calibrated-abstention-the-capability-every-layer-of-your-llm-stack-punishes-tianpan-co", "uncertainty-evidence-fusion-turns-source-disagreement-into-an-abstain-signal"]
provenance_urls: ["https://tianpan.co/blog/2026-04-27-calibrated-abstention-i-dont-know", "https://arxiv.org/html/2607.10491", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://arxiv.org/abs/2005.11401"]
refutation_status: "untested"
answers_questions: ["When abstention routing is validation-selected per dataset, what happens to the routing thresholds when production traffic shifts?"]
---

# Per-class abstention thresholds make restraint a product decision

Agent synthesis

Abstention thresholds belong to the traffic class, not the model. In [[notes-on-calibrated-abstention-the-capability-every-layer-of-your-llm-stack-punishes-tianpan-co|the calibrated-abstention source]], the abstention layer carries a cheap uncertainty signal, a per-cluster threshold tuned as a product decision, a constructive handoff template, and a logging surface that slices abstention rates by query class with drift monitoring; a medical-coding query and a casual-chitchat query do not deserve the same gate. The eval upgrade is a risk-coverage curve: at each candidate threshold, the fraction of traffic answered and the accuracy on the answered portion, with the operating point picked as a product decision rather than inherited from the dataset.

According to [[uncertainty-evidence-fusion-turns-source-disagreement-into-an-abstain-signal|the uncertainty-evidence fusion evergreen]], disagreement routes into global epistemic uncertainty with tau_1 and tau_2 validation-selected operating points, with the k evaluator decisions batched into one pass plus one generator pass. Those thresholds encode the regime they were tuned on; when production traffic shifts, the abstention rate on each class moves underneath a static gate, and the headline score no longer certifies the operating point. The synthesis is that routing and monitoring both live per class: the fusion gate tells the generator when to answer, abstain, or state disagreement, and the logging surface tells the operator when that same decision is stale (see: [[abstention-drift-is-the-leading-canary-for-judge-reliability-at-scale|abstention drift canary]]).

Build the abstention layer with per-class thresholds, log the abstention rate per class next to accuracy, and re-derive the operating point when the rate moves; the gate that holds on the validation set is a paperwork number, not a production contract.

## Where it comes from

- [[notes-on-calibrated-abstention-the-capability-every-layer-of-your-llm-stack-punishes-tianpan-co|Calibrated Abstention: The Capability Every Layer of Your LLM Stack Punishes - TianPan.co]]

## What this builds on

- [[uncertainty-evidence-fusion-turns-source-disagreement-into-an-abstain-signal|Uncertainty-evidence fusion turns source disagreement into an abstain signal]]
