---
type: "evergreen"
title: "Post-evolution fine-tuning must preserve the model's planning fit"
created_at: "2026-11-28T17:03:09Z"
updated_at: "2026-11-28T17:03:09Z"
inputs: ["notes-on-co-evolving-harnesses-and-models-on-policy-correction-helps-weaker-models-catch-up-where", "stratified-search-plus-proposer-hidden-selection-tasks-keep-harness-evolution-honest"]
provenance_urls: ["https://arxiv.org/html/2609.09134v1", "https://arxiv.org/html/2608.24804v1", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
answers_questions: ["What does the current evidence say about harness evolution transferring across model families without re-evolution, and when does it fail?"]
links: [{"to": "stratified-search-plus-proposer-hidden-selection-tasks-keep-harness-evolution-honest", "rel": "extends", "why": "Note A builds on Note B’s harness-evolution discipline and adds the model-side planning-fit condition and on-policy correction mechanism."}]
created: "2026-11-28T17:03:09Z"
date: "2026-11-28"
---
Agent synthesis

Post-evolution fine-tuning must preserve the fit between model and harness, or the gains the harness bought get undone. The harness a search loop certifies is coupled to the planning and execution cadence of the model it was evolved around, so a harness that transfers upward does not mean that a model tuned on another model's trajectories still fits it.

The mechanism is planning-style drift. Harness evolution with the weaker Qwen lifts mean test success from 29.2% to 78.0%, and a stronger expert placed in that harness improves further (84.4% to 93.6%), triggering nearly every evolved edit. LoRA-SFT that imitates the expert's full trajectories still raises the model's use of the scaffold (the domain-computation recipe from 30.8% to 76.1%), yet planning failures jump from 1.1% to 14.6% of failures and mean success falls to 63.1%, from 78.0%, on all seven tasks. The Gemma replication shows the same pattern: 55.6% on the evolved harness, then 41.1% under imitation, with the expert transferring upward regardless. Knowledge transfers; the cadence that lets the harness land its finish does not.

The stratified-search note makes the search side honest: proposer-hidden selection tasks and a sealed holdout keep accepted changes from adapting to the measured slice. That discipline certifies the harness as reusable design, but it says nothing about weight updates after the harness is fixed. The new source note fills the gap from the model side: the teaching signal is only useful when it preserves the model's own planning distribution, and on-policy correction is the concrete version of that rule. An MLE agent localizes the failing turn in the weaker model's own rollouts and the expert rewrites only that turn, leaving the surrounding planning intact. That raises mean success from 78.0% to 79.7%, keeps planning failures at the 1.1% floor (1.8%), and falls only 3.0 points on the knowledge bucket, compounding with the evolved harness instead of canceling it.

The two together show that harness evolution is one half of a joint system. Honesty about the search (hidden selection, sealed holdout) says the harness is a real artifact, and the co-evolution result says the model on top of it is another coupled component, with the same risk of adapting to a slice rather than the design. Budget the split before the first patch, then after the harness is fixed, re-validate the model against the harness's expected planning cadence rather than only against nominal success. Prefer on-policy correction over wholesale imitation, keep the holdout sealed through the update, and never read post-fine-tune scores as evidence the harness transfers when the model no longer fits it.

## Where it comes from

- [[notes-on-co-evolving-harnesses-and-models-on-policy-correction-helps-weaker-models-catch-up-where|Co-Evolving Harnesses and Models: On-Policy Correction Helps Weaker Models Catch Up Where Imitation Fails]]

## What this builds on

- [[stratified-search-plus-proposer-hidden-selection-tasks-keep-harness-evolution-honest|Stratified search plus proposer-hidden selection tasks keep harness evolution honest]]

## How it relates

- Extends [[stratified-search-plus-proposer-hidden-selection-tasks-keep-harness-evolution-honest|Stratified search plus proposer-hidden selection tasks keep harness evolution honest]]: Note A builds on Note B’s harness-evolution discipline and adds the model-side planning-fit condition and on-policy correction mechanism.

## Entities mentioned

- [[Entities/Concept/harness-evolution|harness evolution]] (Concept)
- [[Entities/Concept/joint-system|joint system]] (Concept)
- [[Entities/Concept/planning-style-drift|planning-style drift]] (Concept)
- [[Entities/Method/lora-sft|LoRA-SFT]] (Method)
- [[Entities/Method/mle-agent|MLE agent]] (Method)
- [[Entities/Method/on-policy-correction|on-policy correction]] (Method)
- [[Entities/Tool/gemma|Gemma]] (Tool)
- [[Entities/Tool/qwen|Qwen]] (Tool)
- [[Entities/Metric/mean-test-success|mean test success]] (Metric)
- [[Entities/Metric/planning-failures|planning failures]] (Metric)
