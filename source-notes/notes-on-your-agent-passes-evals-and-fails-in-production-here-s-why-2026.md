---
type: "source-note"
title: "Notes on: Your Agent Passes Evals and Fails in Production. Here's Why. (2026)"
raw: "your-agent-passes-evals-and-fails-in-production-here-s-why-2026"
url: "https://futureagi.com/blog/agent-passes-evals-fails-production-2026/"
created_at: "2026-12-29T22:01:21Z"
updated_at: "2026-12-29T22:01:21Z"
---

# Notes on: Your Agent Passes Evals and Fails in Production. Here's Why. (2026)

- Source: [[your-agent-passes-evals-and-fails-in-production-here-s-why-2026]]
- Link: <https://futureagi.com/blog/agent-passes-evals-fails-production-2026/>

## What it says

Future AGI argues that the offline-pass-prod-fail gap is an architecture problem, not a rubric problem: the eval set is a snapshot while production is a river, and six drift modes age the set (dataset, tool-API, prompt, retrieval-corpus, user-distribution, agent-step compounding). The workflow pairs separately configured CI and production scoring, four-dimensional trace scoring of failing spans, HDBSCAN failure clustering with an engineer-reviewed promote-back loop (cluster, score, promote, re-gate, optimize), and weekly dataset updates, with static sets older than a quarter rarely matching production.

## Claims drawn from this source

- **Six drift modes age every eval set at different timescales.** Dataset and user-distribution drift creep in weeks; tool-API and prompt drift land overnight; retrieval-corpus drift is silent until a re-index; agent-step compounding is structural (8 tool calls at 0.95 per-step = 0.66 session success).
- **Static offline evals cannot catch any of the six drift modes.** They happen after the set was frozen, so a 10,000-example offline set from March still misses May's tool-schema change, June's prompt revision, July's index re-embed, and August's new phrasing.
- **Use a four-dimensional trace score on failing traces.** The Error Feed Judge writes Factual grounding, Privacy and safety, Instruction adherence, and Optimal plan execution, each scored 1 to 5, attached to trace and span identifiers.
- **The promote-back loop is engineer-owned and weekly.** Five steps: cluster failing traces with HDBSCAN, score with the Judge, promote the hardest 3-10 representative traces with route tags and rubric labels, re-gate under the pinned rubric, and optimize prompts on the expanded set. Cadence: weekly on active products, with drift visible in two to three weeks on fast-moving agents.
- **Retrieval drift is bisected by layer.** Split the eval suite by layer: a drop in ContextRelevance with stable groundedness means the retriever moved; a drop in groundedness with stable context relevance means the generator did.
- **Matching rubric names do not guarantee matching scores.** The CI gate and production scoring are configured separately on sampled spans, with rubrics and judges pinned, validated, and independently scored; matching rubric names do not guarantee score parity or deployment safety.
