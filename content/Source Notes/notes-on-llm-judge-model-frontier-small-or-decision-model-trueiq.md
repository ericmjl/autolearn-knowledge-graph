---
type: "source-note"
title: "Notes on: LLM Judge Model: Frontier, Small or Decision Model? | TrueIQ"
raw: "llm-judge-model-frontier-small-or-decision-model-trueiq"
url: "https://trueiq.si/guides/llm-judge-model"
created_at: "2026-12-03T16:01:14Z"
updated_at: "2026-12-03T16:01:14Z"
created: "2026-12-03T16:01:14Z"
date: "2026-12-03"
---
- Archived full text: [[llm-judge-model-frontier-small-or-decision-model-trueiq|Full archived text, with credits]]
- Link: <https://trueiq.si/guides/llm-judge-model>

## What it says

A November 2026 guide on LLM judge model choice: the best setup is usually two-tier, a cheap calibrated judge (decision models like TypeSafe's Jev or OpenAI's GPT-6 Luna) grading every output, plus a frontier model for the cases the cheap judge is unsure about. Hightouch's test found the cascade reached 98.8% accuracy at $0.88 per 1,000 on the easy set and 95.3% at $2.94 per 1,000 on the harder set, close to or above frontier alone. The catch is calibration: a cascade only works if the cheap judge's errors cluster at middling confidence and not at high confidence.

## Claims drawn from this source

- **A two-tier judge (cheap cascade plus frontier) beats a single frontier judge on cost and accuracy.** Hightouch sent only cases where Jev's probability sat between 30% and 90% to Claude Opus 5.5; accuracy reached 98.8% at $0.88 per 1,000 on the first test, and 95.3% at $2.94 per 1,000 on the hard set (slightly above Opus alone at $5.39).
- **Cheap judges trail frontier models on hard cases.** On the harder Hightouch set, Opus scored 95.1%, Jev alone 89.1% and Luna alone 88.8%; Luna was more accurate on the easy set but more overconfident, which made it worse in a cascade.
- **Calibration is the deciding property for a cascade.** Most of Jev's errors came with middling confidence, while many of Luna's errors came with 90-100% confidence, so a threshold could not catch them. Red Hat found decision models were not faster, cheaper or more accurate than an LLM judge in its single-judge tests, and that prompts do not transfer across judges.
- **A cascade needs labeled data and an escalation band.** Grade 100 to 200 real outputs by hand, write one narrow question, record the cheap judge's probability for every item, bucket the probabilities to check calibration, pick an escalation band (Hightouch used 30%-90%), widen it until accuracy matches frontier alone, pin versions, and revalidate on a schedule.
- **Cascaded selective evaluation is an older idea with guarantees.** The 2024 'Trust or Escalate' paper proposed Cascaded Selective Evaluation: cheaper judges go first, stronger ones only when needed, with a statistical guarantee of agreement with human raters. On a Chatbot Arena subset it guaranteed over 80% agreement with almost 80% coverage using models as small as Mistral-7B.
- **Frontier judges remain best for small offline runs and hard subjective rubrics.** Use a frontier LLM alone for a few hundred offline items or when a written reason is needed; use a decision model alone for high-volume narrow binary checks after validation; use a cascade when grading thousands a day; use a small pretrained classifier for well-defined safety risks with lots of labeled data.

## Entities mentioned

- [[Entities/Concept/calibration|calibration]] (Concept)
- [[Entities/Concept/single-frontier-judge|single frontier judge]] (Concept)
- [[Entities/Method/cascade|cascade]] (Method)
- [[Entities/Method/cascaded-selective-evaluation|Cascaded Selective Evaluation]] (Method)
- [[Entities/Tool/claude-opus-5.5|Claude Opus 5.5]] (Tool)
- [[Entities/Tool/jev|Jev]] (Tool)
- [[Entities/Tool/mistral-7b|Mistral-7B]] (Tool)
- [[Entities/Dataset/chatbot-arena|Chatbot Arena]] (Dataset)
- [[Entities/Metric/accuracy|accuracy]] (Metric)
- [[Entities/Metric/agreement|agreement]] (Metric)
- [[Entities/Organization/hightouch|Hightouch]] (Organization)
