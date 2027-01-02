---
type: "evergreen"
title: "Tiered canary thresholds and cost-tiered judging turn drift into an alert ladder"
created_at: "2027-01-02T09:05:13Z"
updated_at: "2027-01-02T09:05:13Z"
inputs: ["notes-on-canary-evaluation-for-production-ai-agents-a-practical-guide", "sliced-structural-signals-and-canary-replay-catch-drift-before-scores-move"]
provenance_urls: ["https://prefactor.tech/blog/canary-evaluation-silent-drift-production-agents", "https://latentmesh.ai/blog/drift-detection-patterns-for-production-agents/", "https://wandb.ai/site/articles/evaluating-llms-in-production/", "https://mlflow.org/articles/judge-consistency-llm/", "https://arxiv.org/html/2606.19544v1", "https://langfuse.com/resources/engineering/rag-faithfulness-evaluation", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model", "https://mlflow.org/articles/continuous-llm-evaluation/", "https://arxiv.org/html/2608.18300v3", "https://builder.aws.com/content/3H8qTeKHyPXyLX8Nf8HTElUBZJR/a-practitioners-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://alignment.anthropic.com/2026/agentic-misalignment-summer-2026/"]
refutation_status: "untested"
answers_questions: ["How do deployed systems size and schedule the canary replay set and decide which response path to pre-bind when structural signals fire, before aggregates move?"]
---

# Tiered canary thresholds and cost-tiered judging turn drift into an alert ladder

Agent synthesis

Tiered canary thresholds and cost-tiered judging make a scheduled replay fire the right response path before aggregate scores move. In [[notes-on-canary-evaluation-for-production-ai-agents-a-practical-guide|the canary-evaluation source]], a golden dataset of thirty to one hundred representative requests per category replays daily against production model IDs, while two to five percent of live traffic is sampled and scored against the same rubric; daily replays catch one to two silent regressions per quarter that infrastructure dashboards miss (see: [[sliced-structural-signals-and-canary-replay-catch-drift-before-scores-move|canary replay catches drift before scores move]]). Thresholds are set per request category rather than globally: a drop of two to three percent below the rolling seven-day baseline triggers engineer review, five percent or more triggers a priority alert, and ten percent or more across two consecutive runs triggers a circuit breaker, with a ten percent drop paired with activity-schema violations giving the strongest rollback evidence. Cost tiering keeps the loop affordable: cheap groundedness checks run on every trace and expensive judge calls run only on flagged traces, so one customer support agent lifted overall success from 84 to 95 percent with the full loop running in minutes.

In [[sliced-structural-signals-and-canary-replay-catch-drift-before-scores-move|the sliced structural evergreen]], every alert pre-binds a documented response path: rollback, prompt patch, retriever reindex, tool contract update, evaluator recalibration, temporary routing restriction, or a human-only fallback. Pairing the replay with the alert ladder pins the sizing (thirty to one hundred requests per category), the cadence (daily replay plus two to five percent live sampling), the level of intervention (review, on-call alert, circuit breaker), and the action. The replay decides when to look, the threshold ladder decides how hard to intervene, and the pre-bound path decides what happens. Start with the golden dataset, replay daily, and document the response path with each alert.

## Where it comes from

- [[notes-on-canary-evaluation-for-production-ai-agents-a-practical-guide|Canary evaluation for production AI agents: a practical guide]]

## What this builds on

- [[sliced-structural-signals-and-canary-replay-catch-drift-before-scores-move|Sliced structural signals and canary replay catch drift before scores move]]
