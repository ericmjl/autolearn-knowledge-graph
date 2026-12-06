---
type: "evergreen"
title: "Purpose-built SLM judges beat LLM judges at high volume and stable criteria"
created_at: "2026-11-29T06:01:36Z"
updated_at: "2026-11-29T06:01:36Z"
inputs: ["notes-on-llm-judges-vs-slm-judges-when-to-use-which-splunk", "purpose-built-small-evaluators-make-product-specific-evals-run-on-every-transaction"]
provenance_urls: ["https://www.splunk.com/en_us/blog/learn/llm-judges-vs-slm-judges.html", "https://galileo.ai/blog/llm-evaluation-step-by-step-guide", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502", "https://galileo.ai/blog/multi-agent-ai-system-failure-recovery", "https://en.wikipedia.org/wiki/Test", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["What failure modes do purpose-built small evaluators miss that frontier judges catch?"]
links: [{"to": "purpose-built-small-evaluators-make-product-specific-evals-run-on-every-transaction", "rel": "extends", "why": "A builds on B’s every-transaction/product-specific-eval claim by adding a high-volume, stable-criteria decision rule and bounded failure modes."}]
created: "2026-11-29T06:01:36Z"
date: "2026-11-29"
---
Agent synthesis

Purpose-built SLM judges beat LLM judges at high volume and stable criteria, and their failure modes are specific and bounded. The mechanism is specialization: a 3-8B model trained for one judgment dedicates its capacity to that single task, cutting cost 10-30x and latency from 1-3 seconds to 15-150 milliseconds, while a frontier judge keeps paying for a generalist's vocabulary it never uses. The evidence comes from Splunk: 3B and 8B Llama-based judges cost $0.02 per million tokens, roughly 125x cheaper than GPT-4o, matching its F1 (0.95 vs 0.94) at 152ms average latency against 3,200ms.

The trade-off is not free. Fine-tuning buys 5-10% in-domain accuracy, but Splunk is blunt that fine-tuned judges are not general substitutes for frontier models: they win on the tasks they were trained for and generalize worse beyond them, landing within five F1 points of the judge they learned from. SLMs struggle with subjective quality, rapidly evolving criteria, complex multi-factor judgments, and novel failure modes they were not trained to catch, and subsampling 1% of traffic hides exactly the rare and segment-correlated failures that matter (see: purpose-built small evaluators make product-specific evals run on every transaction). The decision rule is volume above 10K/day plus criteria stable for 2+ months, with LLM escalation for low-confidence cases as the hybrid fallback.

Do not treat an SLM judge as a permanent replacement for a frontier judge; treat it as the right instrument once the criteria stop moving. Keep an LLM in the loop for novel failure modes and low-confidence escalations, and re-evaluate the SLM when criteria drift.

## Where it comes from

- [[notes-on-llm-judges-vs-slm-judges-when-to-use-which-splunk|LLM Judges vs. SLM Judges: When To Use Which | Splunk]]

## What this builds on

- [[purpose-built-small-evaluators-make-product-specific-evals-run-on-every-transaction|Purpose-built small evaluators make product-specific evals run on every transaction]]

## How it relates

- Extends [[purpose-built-small-evaluators-make-product-specific-evals-run-on-every-transaction|Purpose-built small evaluators make product-specific evals run on every transaction]]: A builds on B’s every-transaction/product-specific-eval claim by adding a high-volume, stable-criteria decision rule and bounded failure modes.

## Entities mentioned

- [[Entities/Concept/criteria-drift|Criteria drift]] (Concept)
- [[Entities/Concept/slm-judges|SLM judges]] (Concept)
- [[Entities/Method/fine-tuning|fine-tuning]] (Method)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Method/subsampling|subsampling]] (Method)
- [[Entities/Tool/frontier-judge|Frontier judge]] (Tool)
- [[Entities/Tool/gpt-4o|GPT-4o]] (Tool)
- [[Entities/Tool/llama-based-judges|Llama-based judges]] (Tool)
- [[Entities/Metric/f1|F1]] (Metric)
- [[Entities/Metric/latency|latency]] (Metric)
- [[Entities/Organization/splunk|Splunk]] (Organization)
