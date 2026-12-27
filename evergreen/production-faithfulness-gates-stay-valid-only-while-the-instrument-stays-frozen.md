---
type: "evergreen"
title: "Production faithfulness gates stay valid only while the instrument stays frozen"
created_at: "2026-12-27T01:12:19Z"
updated_at: "2026-12-27T01:12:19Z"
inputs: ["notes-on-ragas-in-production-five-failure-patterns", "claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context"]
provenance_urls: ["https://perun.au/insights/ragas-production/", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How does online claim-level faithfulness detect drift in the unsupported-claim list, and how often must the judge be re-calibrated?"]
---

# Production faithfulness gates stay valid only while the instrument stays frozen

Agent synthesis

Production CI faithfulness gates stay valid only while the judge, chunking, and sampler stay frozen. The offline check in [[claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context|the claim-level faithfulness note]] pins the extraction judge, the prompt structure, and temperature 0 at launch. According to [[notes-on-ragas-in-production-five-failure-patterns|the production failure patterns article]], a judge swap, an intentional cheaper-model move, or a provider silently upgrading an alias all change what the same score means: two 0.85 faithfulness scores from two different judges are not the same number, because each judge decomposes claims differently and applies different strictness to support, and a step change that crosses the CI gate threshold reads as a system regression when only the instrument moved.

The same instrument failure arrives through the chunk and the sampler. According to [[notes-on-ragas-in-production-five-failure-patterns|the production failure patterns article]], moving from 512-token to 256-token chunks redefines the retrieved-context unit, so context precision and recall drift mechanically with chunk size rather than retrieval quality, and LLM-judge sampling alone produces self-disagreeing runs on unchanged inputs, so a PR that makes no change to the system can pass one run and fail the next. The fix is to freeze the instrument the way the system is frozen: pin the exact judge version in the Faithfulness(llm=...) configuration, record chunking config as metadata on every run, store the judge identifier alongside every recorded score so cross-judge comparisons flag invalid, gate on the lower bound of 3-5 repetitions, and compare same-judge scores only. Temperature 0 reduces but does not eliminate variance, so the repetitions stay.

That reframes the online half of claim-level evaluation. Sampling 5-10% of production traffic is the right model, but the unsupported-claim list from a per-launch photograph goes stale at the first judge, chunking, or alias change, so the re-check runs per change event, not per calendar. The cost pressure is concrete: 2,000 examples times five metrics times 2-3 judge calls each yields 20,000-30,000 judge calls per run, so a CI-gating subset of 100-300 examples against a pinned, cheaper judge, with the full corpus reserved for periodic runs, keeps the gate fast. Answer relevancy must not gate alone: it penalizes correct narrowly-scoped answers that decline unanswerable sub-questions, so a low relevancy score paired with high faithfulness is often the desired behavior, and low relevancy cross-referenced against faithfulness is the only legitimate trigger for an investigation.

Pin the judge exactly, record the judge ID and chunking metadata with every score, re-run the unchanged regression set after any instrument change, and treat any step change across the gate as an instrument event until proven otherwise.

## Where it comes from

- [[notes-on-ragas-in-production-five-failure-patterns|RAGAS in production: five failure patterns]]

## What this builds on

- [[claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context|Claim-level faithfulness is the actionable check that a grounded model used its context]]
