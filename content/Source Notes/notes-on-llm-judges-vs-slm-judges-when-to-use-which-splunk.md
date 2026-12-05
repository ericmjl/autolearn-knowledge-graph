---
type: "source-note"
title: "Notes on: LLM Judges vs. SLM Judges: When To Use Which | Splunk"
raw: "llm-judges-vs-slm-judges-when-to-use-which-splunk"
url: "https://www.splunk.com/en_us/blog/learn/llm-judges-vs-slm-judges.html"
created_at: "2026-11-29T06:01:17Z"
updated_at: "2026-11-29T06:01:17Z"
created: "2026-11-29T06:01:17Z"
date: "2026-11-29"
---
- Archived full text: [[llm-judges-vs-slm-judges-when-to-use-which-splunk|Full archived text, with credits]]
- Link: <https://www.splunk.com/en_us/blog/learn/llm-judges-vs-slm-judges.html>

## What it says

Splunk argues that LLM judges pay frontier-model prices to answer one narrow question, while purpose-built 3-8B SLM judges dedicate their whole capacity to that judgment and cut cost 10-30x with millisecond latency. The article maps the production economics of judging: cost and latency ceilings for LLM judges, a prompting ceiling where SME refinement stalls at 94%, a subsampling trap that hides rare and segment-correlated failures, and a decision rule (volume >10K/day plus criteria stable for 2+ months) for when SLMs pay for themselves. It also names where SLMs struggle: subjective quality, novel failure modes, rapidly evolving criteria, and complex multi-factor judgments, and recommends hybrid 100%-SLM coverage with LLM escalation for low-confidence cases.

## Claims drawn from this source

- **Specialized SLM judges cut cost 10-30x and latency to milliseconds.** A 3-8B SLM trained for one judgment runs at 15-150 ms instead of 1-3 seconds, and Splunk's 3B and 8B Llama-based judges cost $0.02 per million tokens, about 125x cheaper than GPT-4o, matching F1 (0.95 vs 0.94) at 152ms average latency against 3,200ms.
- **LLM judges hit cost and latency ceilings at production scale.** A single chain-of-thought evaluation consumes 1,000-2,000 tokens at $0.01-0.05 each; a 1M-conversation monthly customer service operation faces $10,000-50,000 in evaluation costs per metric. At 1M volume, GPT-4-class judging reaches about $30K while an 8B SLM pairing costs about $500/day in hosting plus $0.0006/eval marginal, break-even at approximately 250K volume.
- **Prompting plateaus: SME refinement stalls near 94%.** SME refinement pushes an LLM judge's accuracy from 70% to 94%, but the last 5-6% often resist further prompting because the general-purpose model's attention fragments across too many instructions; you need an actual specialist past that point.
- **Subsampling destroys rare and segment-correlated failures.** A failure occurring in 0.1% of traffic leaves only ~10 examples in a 1% sample, failures correlate with user segments, times, query types, and conversation length, and random sampling breaks those correlations; the worst failures are tail events by definition.
- **SLMs struggle with subjective quality, novel failure modes, evolving criteria, and multi-factor judgments.** SLMs excel at binary and multi-class classification with clear criteria at high volume and for real-time guardrails; they struggle with subjective quality assessment where 'good' is context-dependent, novel failure modes they weren't trained to catch, rapidly evolving criteria requiring constant retraining, and complex multi-factor judgments. Even a clean transfer keeps a gap: a fine-tuned Splunk evaluator lands within five F1 points of the judge it learned from.
- **Fine-tuning improves accuracy 5-10% in-domain, but judges don't generalize.** Teams can get 5-10% accuracy gains over prompted LLM judges after fine-tuning on domain data, but the paper behind that figure argues fine-tuned judges are not general substitutes for GPT-4: they win on tasks they were trained for and generalize worse beyond them.
- **The decision rule: volume above 10K/day plus criteria stable for two-plus months means SLMs.** Above 10K evaluations a day with criteria stable for two months, an SLM judge pays for itself; below that, keep iterating prompts with an LLM judge. Hybrid approaches cover the rest: 100% SLM coverage with LLM escalation for low-confidence cases, different metrics on different models, and shadow-mode validation when transitioning.

## Entities mentioned

- [[Entities/Concept/prompted-llm-judges|prompted LLM judges]] (Concept)
- [[Entities/Concept/slm-judges|SLM judges]] (Concept)
- [[Entities/Method/fine-tuning|fine-tuning]] (Method)
- [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] (Method)
- [[Entities/Method/sme-refinement|SME refinement]] (Method)
- [[Entities/Tool/gpt-4o|GPT-4o]] (Tool)
- [[Entities/Tool/llama-based-judges|Llama-based judges]] (Tool)
- [[Entities/Metric/f1|F1]] (Metric)
- [[Entities/Organization/splunk|Splunk]] (Organization)
