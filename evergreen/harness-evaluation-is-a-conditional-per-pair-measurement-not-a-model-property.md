---
type: "evergreen"
title: "Harness evaluation is a conditional, per-pair measurement, not a model property"
created_at: "2026-12-29T14:10:36Z"
updated_at: "2026-12-29T14:10:36Z"
inputs: ["notes-on-what-makes-harness-design-evaluation-distinct-from-model-capability-evaluation-research", "sealed-harnesses-leave-harness-choice-as-a-hidden-confound", "pairing-specific-failures-and-token-cost-set-the-harness-choice"]
provenance_urls: ["https://inquiringlines.com/inquiring-lines/what-makes-harness-design-evaluation-distinct-from-model-capability-evaluation/", "https://arena.ai/blog/coding-agents-harness-tax", "https://cursor.com/blog/reward-hacking-coding-benchmarks", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://arxiv.org/html/2610.32131", "https://composio.dev/bench/research/agent-harness-benchmark"]
refutation_status: "untested"
answers_questions: ["Which harness choice controls the harness-cost confound when comparing models across sealed harnesses?"]
---

# Harness evaluation is a conditional, per-pair measurement, not a model property

Agent synthesis

A harness is not a property you measure once; it is a measurement of one model at one budget, and the rerun noise of that measurement is where the harness-cost confound lives. Comparing models across sealed harnesses without a rerun baseline and without a cost report leaves a harness advantage indistinguishable from noise, because rerunning the same harness flips task outcomes about as often as swapping in a different one, and a 13-point accuracy gap is caught only half the time on typical task set sizes.

The mechanism is conditional value and fixed-overhead cost. Context management pays most under tight windows, planning shifts from accuracy booster for weaker models to cost reducer for stronger ones, and only mid-tier agents gain substantially from harness updates, since weak agents fail to activate or follow the changes and strong agents have less headroom. Cost differences come from fixed overhead in system prompts and tool schemas multiplied by step count: across three production harnesses and five models, pass rates stayed inside rerun variation while token cost moved up to threefold. That is the same confound the [[sealed-harnesses-leave-harness-choice-as-a-hidden-confound|sealed-harness note]] treats as a standard-versus-strict mix, but [[notes-on-what-makes-harness-design-evaluation-distinct-from-model-capability-evaluation-research|the new harness-evaluation source]] names its two measurable channels: noise and cost.

Harness evolution deserves the same control. Reported gains must beat a same-budget task-level search control, otherwise better design and more effort are indistinguishable; across six frontier models, harness revisions drove improvements while heavier training lowered scores in eight of ten comparisons. A strong builder model can also nearly double a weak model's performance by writing inference-time scaffolds that offload shaky reasoning into deterministic code, which is why many model capability numbers are quietly model-plus-harness numbers (see: [[pairing-specific-failures-and-token-cost-set-the-harness-choice|harness choice is set by pairing-specific failures and token cost]]).

Pin the harness before scoring, rerun the pairing to a noise floor, report cost per resolved task next to the model name, and gate harness evolution gains against a matched search control.

## Where it comes from

- [[notes-on-what-makes-harness-design-evaluation-distinct-from-model-capability-evaluation-research|What makes harness design evaluation distinct from model capability evaluation? · research question answered from AI papers]]

## What this builds on

- [[sealed-harnesses-leave-harness-choice-as-a-hidden-confound|Sealed harnesses leave harness choice as a hidden confound]]
- [[pairing-specific-failures-and-token-cost-set-the-harness-choice|Pairing-specific failures and token cost set the harness choice]]
