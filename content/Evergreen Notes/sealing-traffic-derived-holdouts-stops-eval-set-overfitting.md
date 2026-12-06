---
type: "evergreen"
title: "Sealing traffic-derived holdouts stops eval-set overfitting"
created_at: "2026-12-01T13:01:38Z"
updated_at: "2026-12-01T13:01:38Z"
inputs: ["notes-on-the-evaluation-crisis-why-nobody-actually-knowsif-their-llm-is-getting-better", "sealed-holdouts-and-real-case-task-suites-keep-agent-evals-honest"]
provenance_urls: ["https://www.theaiproductmarketer.com/post/the-evaluation-crisis-why-nobody-actually-knowsif-their-llm-is-getting-better", "https://levystreet.com/engineering/ai-agent-evaluations/", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["How do sealed holdouts interact with production traffic sampling to keep eval suites honest?"]
links: [{"to": "sealed-holdouts-and-real-case-task-suites-keep-agent-evals-honest", "rel": "extends", "why": "A builds on B's sealed-holdout/real-case-suite idea and adds new conditions and mechanisms: a 15% per-category floor, quarterly holdout rotation, online production signals, and Active/Holdout gap quantification."}]
created: "2026-12-01T13:01:38Z"
date: "2026-12-01"
---
Agent synthesis

Sealing a 30% holdout of traffic-derived cases stops eval-set overfitting, because the Active pool becomes a training target and the Holdout becomes an independent measure of real-world quality. The mechanism: every cycle of looking at failing cases and tuning the prompt leaks signal into the eval set, so its score trends upward while production quality stays flat; a Holdout that no prompt cycle can touch gives a periodic independent reading, and the gap between Active and Holdout scores quantifies the accumulated overfitting. The mechanism also depends on acquisition: cases come from production traffic, stratified with a 15% floor per meaningful query category, never uniform volume sampling, so rare but high-stakes refusal and edge-case categories survive. The evaluation-crisis source adds the operational cadence: every 90 days rotate a fraction of Holdout into Active and import new traffic cases, alongside online production signals (session continuation, follow-up rate, escalation, task completion) that ignore what the prompt says; the honest-evals source adds the discipline of a versioned suite graded on final system state and step traces, with a cheap full-suite cadence. Together, sealed holdouts and real-case suites are not two instruments but one system: the real-case suite supplies the inputs, the holdout rotation supplies the independent read. To run this, ingest from production, stratify with a floor, split 70/30, seal the 30%, rotate quarterly, and gate model upgrades on segment deltas plus online-signal baselines.

## Where it comes from

- [[notes-on-the-evaluation-crisis-why-nobody-actually-knowsif-their-llm-is-getting-better|The Evaluation Crisis:Why Nobody Actually KnowsIf Their LLM Is Getting Better]]

## What this builds on

- [[sealed-holdouts-and-real-case-task-suites-keep-agent-evals-honest|Sealed holdouts and real-case task suites keep agent evals honest]]

## How it relates

- Extends [[sealed-holdouts-and-real-case-task-suites-keep-agent-evals-honest|Sealed holdouts and real-case task suites keep agent evals honest]]: A builds on B's sealed-holdout/real-case-suite idea and adds new conditions and mechanisms: a 15% per-category floor, quarterly holdout rotation, online production signals, and Active/Holdout gap quantification.

## Entities mentioned

- [[Entities/Concept/30-holdout|30% holdout]] (Concept)
- [[Entities/Concept/active-pool|Active pool]] (Concept)
- [[Entities/Concept/eval-set-overfitting|eval-set overfitting]] (Concept)
- [[Entities/Concept/holdout|holdout]] (Concept)
- [[Entities/Concept/online-production-signals|online production signals]] (Concept)
- [[Entities/Concept/production-traffic|production traffic]] (Concept)
- [[Entities/Concept/real-case-suite|real-case suite]] (Concept)
- [[Entities/Concept/sealed-holdout|sealed holdout]] (Concept)
- [[Entities/Method/holdout-rotation|Holdout rotation]] (Method)
- [[Entities/Method/uniform-volume-sampling|uniform volume sampling]] (Method)
- [[Entities/Method/versioned-suite|versioned suite]] (Method)
- [[Entities/Metric/segment-deltas|segment deltas]] (Metric)
