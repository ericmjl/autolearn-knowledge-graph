---
type: "evergreen"
title: "Eval baselines need a re-baseline cadence matched to the domain, not a one-time validation"
created_at: "2026-12-01T14:02:44Z"
updated_at: "2026-12-01T14:02:44Z"
inputs: ["notes-on-genai-drift-monitoring-why-your-model-s-behavior-changes-even-when-you-don-t-touch-it", "eval-graders-should-turn-scores-into-a-baseline-decision-not-a-headline"]
provenance_urls: ["https://agility-at-scale.com/ai/generative/continuous-evaluation-and-drift-monitoring/", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How often should an eval baseline be re-baselined as model behavior drifts, and what breaks when you never do?"]
links: [{"to": "eval-graders-should-turn-scores-into-a-baseline-decision-not-a-headline", "rel": "extends", "why": "Note A builds on Note B’s baseline/decision rule and adds the domain-matched re-baseline cadence and drift mechanism."}]
created: "2026-12-01T14:02:44Z"
date: "2026-12-01"
---
Agent synthesis

An eval baseline is a borrowed reference: it certifies the behavior of some past day, so it needs a scheduled re-baseline cadence matched to how fast the world moves, not a one-time validation at launch. Drift is not a glitch. Input distributions shift (data drift), the inputs-to-outputs relationship shifts (concept drift), and schemas shift (feature drift), and an eval that scores against a stale baseline blesses a snapshot of yesterday. The drift note details the fix: weekly or biweekly batch comparison against the prior window with threshold alerts, real-time monitoring of predictions, latency and confidence, champion-challenger shadow runs, and per-model cadence tuned to criticality, with e-commerce recommendation models needing retraining every 2-4 weeks and less than half of production models carrying any continuous evaluation.

According to the grader note, the missing decision layer is that gains write themselves into the baseline, losses wait for a person, and a missing result is never a pass. Drift is the missing-result case writ large. A model whose accuracy quietly erodes still returns plausible outputs, so the baseline rots before the gate notices, and the person-gated loss rule only works if the nightly job can actually tell the person what moved. The synthesis is that grader design and baseline design are one problem of measurement, with grader trust earned by surfacing what changed and baseline trust earned by a scheduled re-baseline that names what drifted and why.

Start with a baseline file in version control, re-establish it on a cadence matched to the domain (weekly for fast movers like recommendation engines, monthly for stable domains), alert on degradation past a threshold, and require every re-baseline to record the drifted behavior, the prior baseline, and the approver. Never let a headline score stand alone (see: eval graders should turn scores into a baseline decision, not a headline).

## Where it comes from

- [[notes-on-genai-drift-monitoring-why-your-model-s-behavior-changes-even-when-you-don-t-touch-it|GenAI Drift Monitoring: Why Your Model's Behavior Changes Even When You Don't Touch It]]

## What this builds on

- [[eval-graders-should-turn-scores-into-a-baseline-decision-not-a-headline|Eval graders should turn scores into a baseline decision, not a headline]]

## How it relates

- Extends [[eval-graders-should-turn-scores-into-a-baseline-decision-not-a-headline|Eval graders should turn scores into a baseline decision, not a headline]]: Note A builds on Note B’s baseline/decision rule and adds the domain-matched re-baseline cadence and drift mechanism.

## Entities mentioned

- [[Entities/Concept/baseline-trust|Baseline trust]] (Concept)
- [[Entities/Concept/concept-drift|Concept drift]] (Concept)
- [[Entities/Concept/continuous-evaluation|Continuous evaluation]] (Concept)
- [[Entities/Concept/data-drift|Data drift]] (Concept)
- [[Entities/Concept/drift|drift]] (Concept)
- [[Entities/Concept/eval-baseline|Eval baseline]] (Concept)
- [[Entities/Concept/feature-drift|Feature drift]] (Concept)
- [[Entities/Concept/one-time-validation|One-time validation]] (Concept)
- [[Entities/Concept/re-baseline-cadence|Re-baseline cadence]] (Concept)
- [[Entities/Method/champion-challenger-shadow-runs|Champion-challenger shadow runs]] (Method)
- [[Entities/Method/scheduled-re-baseline|Scheduled re-baseline]] (Method)
- [[Entities/Metric/accuracy|accuracy]] (Metric)
