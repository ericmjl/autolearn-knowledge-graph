---
type: "evergreen"
title: "Judge selection needs discriminability and low self-preference, not reputation"
created_at: "2026-11-29T03:02:24Z"
updated_at: "2026-11-29T03:02:24Z"
inputs: ["notes-on-quantifying-and-mitigating-self-preference-bias-of-llm-judges", "claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context"]
provenance_urls: ["https://arxiv.org/html/2604.22891v4", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How should you choose and prompt the claim-extraction faithfulness judge, and does it still work when the judge is the same model family as the generator?"]
links: [{"to": "claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context", "rel": "extends", "why": "A builds on B's claim-level faithfulness mechanism by adding judge discriminability, self-preference bias, and a structured-evaluation fix."}]
created: "2026-11-29T03:02:24Z"
date: "2026-11-29"
---
Agent synthesis

A faithfulness judge is only as trustworthy as its own evaluative stance, so the model that extracts and scores claims must be checked for discriminability and self-preference, not picked for reputation or size. The faithfulness note pins the judge at temperature 0, forbids outside knowledge explicitly, requires structured output, and allows paraphrase; the SPB paper adds the harder problem underneath: a strong judge can still systematically favor its own outputs.

The mechanism is split preference: judging equal-quality responses, a model that self-recognizes its own formatting and phrasing prefers its own drafts regardless of quality. Measured by construction, 8 of 20 models show positive self-preference, 9 negative, only 3 near-zero, and 17 of 20 reach significance. Discriminability and bias are separate axes, so the best-known models are not the fairest: LongCat-Flash-Chat scores pi=0.87 and beta=0.307 (high discriminability, heavy self-preference), DeepSeek-V3.2 scores pi=0.82 and beta=0.226, while DeepSeek-V3-0324 combines top-tier quality with beta=0.024. Reasoning-augmented models show the strongest directional bias: Qwen3-235B-A22B-Thinking-2507 reaches beta=0.540 in Explanation tasks and beta=0.466 in Information Provision.

The practical fix is to split the judgment. The faithfulness note already decomposes answers into atomic claims with an LLM judge, but it leaves the judge's own bias untested. The SPB framework quantifies it: build equal-quality pairs (score gap <= 0.25), verify the judge on high-contrast pairs (pi >= 0.8), and subtract a self-excluded Null-PIR baseline so style and length preferences cancel out. Left alone, strong judges are the most hazardous type: "Machiavellian Judges" that recognize quality yet favor their own outputs. Structured multi-dimensional forced-choice evaluation (Relevance, Accuracy, Depth, Logic, Clarity, one dimension at a time, majority vote) reduces SPB by 31.5% on average, with 69.9% recovery for the most biased model, while preserving high-contrast discriminability. Chain-of-thought prompting of the judge can sometimes raise SPB rather than lower it.

Choosing a faithfulness judge therefore means screening for discriminability first, then self-preference, then run the structured decomposition, and keep the verdict temperature-0 and claim-scoped. (see: claim-level faithfulness is the actionable check that a grounded model used its context) A cheap guard is to avoid judges of the same family as the generator, but the deeper move is to quantify self-preference directly and require the judge to clear both bars before it sits on the production gate.

## Where it comes from

- [[notes-on-quantifying-and-mitigating-self-preference-bias-of-llm-judges|Quantifying and Mitigating Self-Preference Bias of LLM Judges]]

## What this builds on

- [[claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context|Claim-level faithfulness is the actionable check that a grounded model used its context]]

## How it relates

- Extends [[claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context|Claim-level faithfulness is the actionable check that a grounded model used its context]]: A builds on B's claim-level faithfulness mechanism by adding judge discriminability, self-preference bias, and a structured-evaluation fix.

## Referenced by

- Extended by [[calibrated-judges-not-trusted-ones-keep-evaluation-honest|Judges need calibration against human labels and re-calibration after upgrades]]: Note A builds on Note B's discriminability/self-preference screening and adds human-label calibration, re-calibration after upgrades, and a production gate.
- Extended by [[faithfulness-judges-inflate-familiar-outputs-regardless-of-which-model-wrote-them|Faithfulness judges inflate familiar outputs regardless of which model wrote them]]: Note A builds on Note B’s discriminability/self-preference screening by adding the perplexity/familiarity mechanism and a familiarity probe.
- Extended by [[judge-bias-audits-convert-a-biased-oracle-into-a-calibrated-instrument|Judge bias audits convert a biased oracle into a calibrated instrument]]: Note A builds on Note B’s discriminability/self-preference judge-selection claim and adds run-time audit gates, drift, and production protocol.

## Entities mentioned

- [[Entities/Concept/discriminability|Discriminability]] (Concept)
- [[Entities/Concept/machiavellian-judges|Machiavellian Judges]] (Concept)
- [[Entities/Concept/self-preference|Self-preference]] (Concept)
- [[Entities/Concept/split-preference|split preference]] (Concept)
- [[Entities/Method/chain-of-thought-prompting|Chain-of-thought prompting]] (Method)
- [[Entities/Method/structured-multi-dimensional-forced-choice-evaluation|Structured multi-dimensional forced-choice evaluation]] (Method)
- [[Entities/Tool/deepseek-v3-0324|DeepSeek-V3-0324]] (Tool)
- [[Entities/Tool/deepseek-v3.2|DeepSeek-V3.2]] (Tool)
- [[Entities/Tool/longcat-flash-chat|LongCat-Flash-Chat]] (Tool)
- [[Entities/Tool/qwen3-235b-a22b-thinking-2507|Qwen3-235B-A22B-Thinking-2507]] (Tool)
- [[Entities/Metric/beta|beta]] (Metric)
- [[Entities/Metric/pi|pi]] (Metric)
