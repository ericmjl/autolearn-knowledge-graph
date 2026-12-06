---
type: "evergreen"
title: "Subtle and spread first mistakes remain the hardest error to localize"
created_at: "2026-12-02T04:04:03Z"
updated_at: "2026-12-02T04:04:03Z"
inputs: ["notes-on-where-do-deep-research-agents-go-wrong-span-level-error-localization-in-agent-trajectories", "first-mistake-localization-is-the-missing-signal-in-reliability-aware-evals"]
provenance_urls: ["https://arxiv.org/html/2606.02060", "https://arxiv.org/html/2609.17930v1", "https://sierra.ai/blog/benchmarking-ai-agents", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How does a first-mistake verifier behave when the first mistake is subtle or spread across steps instead of one decisive error?"]
links: [{"to": "first-mistake-localization-is-the-missing-signal-in-reliability-aware-evals", "rel": "extends", "why": "A builds on B’s first-mistake localization framing by adding the harder subtle/spread-error case and a claim-centric auditing mechanism."}]
created: "2026-12-02T04:04:03Z"
date: "2026-12-02"
---
Agent synthesis

Subtle and spread first mistakes remain the hardest error to localize. The decisive-failure story says a failed run derails at one visible step, but the TELBench/DRIFT source shows the harder case: sparser, implicit errors buried in longer trajectories, where the first mistake is an unsupported commitment reused across many later spans, not a single visibly wrong output.

The mechanism is claim-centric auditing. DRIFT maintains a claim ledger recording when each claim is introduced, when it becomes consequential, and which later spans reuse it; Support Seeker classifies each claim's support as direct, weak, missing, or conflicting; Specialist Auditors route narrow checks for entity, constraint, evidence, retrieval, compute, and process claims; Dependency Tracer backtraces unsupported claims to the spans that commit, reuse, amplify, or finalize them. That structure separates harmful commits from exploration and noise, which is exactly what subtle errors need. Scoring the final answer, and even single-pass full-trajectory prompting, cannot do that.

The evidence is blunt. 97.3% of failed trajectories contain at least one error span, yet 36.9% of successful trajectories do too; failed trajectories average 17.4% error-span share versus 6.3% for successful ones. Retrieval dominates volume but carries only a 2.9% normalized error rate, while decision-making (60.5%) and finalization (51.8%) carry the highest normalized rates, and failed trajectories place more first errors in the earliest and latest position bins. Scaling does not fix the hard split: across Qwen variants, larger models do not monotonically improve macro F1 or first-error accuracy, and first-error accuracy stays much lower than aggregate span F1.

(see: first-mistake localization is the missing signal in reliability-aware evals) The rule is to audit claims and dependencies rather than spans, and to gate releases on hard-split first-error detection rather than aggregate pass^k, because a verifier's gain comes from that claim structure, not from model scale.

## Where it comes from

- [[notes-on-where-do-deep-research-agents-go-wrong-span-level-error-localization-in-agent-trajectories|Where Do Deep-Research Agents Go Wrong? Span-Level Error Localization in Agent Trajectories]]

## What this builds on

- [[first-mistake-localization-is-the-missing-signal-in-reliability-aware-evals|First-mistake localization is the missing signal in reliability-aware evals]]

## How it relates

- Extends [[first-mistake-localization-is-the-missing-signal-in-reliability-aware-evals|First-mistake localization is the missing signal in reliability-aware evals]]: A builds on B’s first-mistake localization framing by adding the harder subtle/spread-error case and a claim-centric auditing mechanism.

## Referenced by

- Extended by [[claim-ledger-auditing-extends-across-agents-through-the-subagent-report|Claim-ledger auditing extends across agents through the subagent report]]: Note A takes Note B's single-trajectory claim-ledger mechanism and extends it across the delegation boundary, with the subagent report as the auditable unit.

## Entities mentioned

- [[Entities/Concept/decisive-failure-story|decisive-failure story]] (Concept)
- [[Entities/Concept/drift|drift]] (Concept)
- [[Entities/Concept/hard-split-first-error-detection|hard-split first-error detection]] (Concept)
- [[Entities/Method/claim-centric-auditing|claim-centric auditing]] (Method)
- [[Entities/Method/dependency-tracer|Dependency Tracer]] (Method)
- [[Entities/Method/support-seeker|Support Seeker]] (Method)
- [[Entities/Tool/qwen-variants|Qwen variants]] (Tool)
- [[Entities/Dataset/telbench-drift|TELBench/DRIFT]] (Dataset)
- [[Entities/Metric/aggregate-span-f1|aggregate span F1]] (Metric)
- [[Entities/Metric/first-error-accuracy|first-error accuracy]] (Metric)
- [[Entities/Metric/macro-f1|macro-F1]] (Metric)
- [[Entities/Metric/pass-k|pass@k]] (Metric)
