---
type: "evergreen"
title: "Shadow-to-gold promotion and deletion discipline catch eval rot between calendars"
created_at: "2027-01-02T18:08:23Z"
updated_at: "2027-01-02T18:08:23Z"
inputs: ["notes-on-eval-set-rot-why-your-score-trends-up-while-users-trend-down-tianpan-co", "four-rot-modes-hide-underneath-the-green"]
provenance_urls: ["https://tianpan.co/blog/2026/05/01/eval-set-rot-six-months-after-launch", "https://tianpan.co/blog/2026-07-05-the-golden-dataset-that-rots", "https://www.kunalganglani.com/blog/ai-engineering-evals-gates", "https://tianpan.co/blog/2026/04/28/gold-eval-drift-shadow-eval-distribution-shift", "https://stackoverflow.blog/2026/10/07/evals-as-a-deployment-gate-and-how-to-know-when-they-drift/", "https://www.langchain.com/blog/agent-evaluation-readiness-checklist", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://tianpan.co/blog/2026/07/05/the-golden-dataset-that-rots"]
refutation_status: "untested"
answers_questions: ["How do teams detect that an eval set has silently rotted between the weekly intake and the quarterly re-balance, and what does the green score hide?"]
---

# Shadow-to-gold promotion and deletion discipline catch eval rot between calendars

Agent synthesis

The eval set that survives rot is a measurement instrument with a written sampling policy, a promotion gate that requires multi-cycle persistence, and a retirement rule for cases with no matching production trace.

In [[notes-on-eval-set-rot-why-your-score-trends-up-while-users-trend-down-tianpan-co|the rot source]], the shadow set is rebuilt fresh each cycle from a stratified sample of recent production traffic and grades against the gold set, and the gap between them, not the aggregate pass rate, signals that the gold set has gone stale. Failure hides in the aggregate in two ways: calibration drift, where the set still passes but answers a question the team no longer cares about, and easy-case accumulation, where bug reports skew the mix toward cases with clear expected outputs.

Promotion is the gate. A case category must appear at meaningful weight across multiple sampling cycles before it earns a place in the gold set; otherwise the set inherits whatever was loud last month. Cases that no longer match any production trace in two cycles are retired, and the aggregate is reported beside per-cohort slices so a small high-value segment cannot hide a regression behind a healthy average. Direct drift measures cut the wait: intent-category KL divergence between production traces and eval cases, embedding-space coverage of the production cloud by eval cases, and per-cohort pass rate weighted by traffic share.

In [[four-rot-modes-hide-underneath-the-green|the four-rot-modes note]], the four failure shapes are coverage gaps, stale labels, distribution skew, and overfitting to the frozen set, and intake routes on throughput signals such as fallback and tool error rates. The promotion rule and the retirement discipline turn those rot modes into intake and retirement decisions instead of complaint-channel discovery. A 2025 LLMOps survey reported that models left unchanged for six months saw error rates jump roughly 35% on new data, so degradation is gradual, invisible in the aggregate, and compounds with the gap between the written policy and the live distribution.

Pick a refresh cadence (quarterly is a defensible default), build a shadow set, track the disagreement, retire cases the production trace no longer matches, and treat the eval set as production-grade software with an SLO, a release process, and a deprecation policy.

## Where it comes from

- [[notes-on-eval-set-rot-why-your-score-trends-up-while-users-trend-down-tianpan-co|Eval Set Rot: Why Your Score Trends Up While Users Trend Down - TianPan.co]]

## What this builds on

- [[four-rot-modes-hide-underneath-the-green|Four rot modes hide underneath the green]]
