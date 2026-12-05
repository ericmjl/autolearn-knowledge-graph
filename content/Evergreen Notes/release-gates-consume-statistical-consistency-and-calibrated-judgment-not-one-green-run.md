---
type: "evergreen"
title: "Release gates consume statistical consistency and calibrated judgment, not one green run"
created_at: "2026-12-05T22:05:32Z"
updated_at: "2026-12-05T22:05:32Z"
inputs: ["notes-on-how-to-evaluate-an-ai-agent-before-production", "fresh-state-bound-receipts-gate-release-not-green-tests"]
provenance_urls: ["https://pimento.cloud/en/blog/ai-agent-evaluation-before-production", "https://arxiv.org/html/2607.14890v1", "https://makeyouragent.ai/blog/stop-flaky-ai-agent-evals-release-gates", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["What does an honest pass/fail/inconclusive verdict cost in practice for release gates?"]
created: "2026-12-05T22:05:32Z"
date: "2026-12-05"
---
Agent synthesis

Release gates consume statistical consistency and calibrated judgment, not one green run. A gate built on a single pass conflates a real regression with sampling noise; the fix is paired trials and fresh state-bound receipts on the exact tree (see: fresh state-bound receipts gate release, not green tests) and an evaluation process layered on the same gate: quality gates on a fixed regression set, pass^k estimation, and a calibrated judge. The mechanics come from the Pimento source. Evaluation runs at four levels, single tool call, trajectory, end state, and security; the trajectory is graded against rules, not one golden path, because tau-bench shows a correct result reached by a wrong path still breaks the policy. Four gates run on every change, precision, hallucination, tool-call correctness, and security, with thresholds written before the test and a regression set that only grows. Because agents are non-deterministic, every case runs several times and pass^k is estimated as C(c,k)/C(n,k): pass@k rises with k, pass^k falls, and three attempts at 75% success succeed together only about 42% of the time. Temperature 0 does not fix this, since batch size changes the result. The judge must be calibrated with Cohen's kappa against human labels rather than raw agreement, since a pass-always judge at 5% error rates 95% agreement while catching nothing, and it must keep an unknown option and route to a human.

The receipt side and the evaluation side meet in one control. The fresh state-bound receipt proves the verdict was produced for the code being merged; pass^k proves the score is trustworthy enough to act on; the calibrated judge proves the grading is not a formal exercise that happens to agree with the generator. A gate that consumes neither half is a dashboard, not a control. The synthesis is that the honest verdict costs one pass per case for the receipt, several trials per case for pass^k, a human-calibrated judge with a control sample of judge-pass cases, and a set of write and outbound actions approved by a person, with inconclusive reported as inconclusive rather than converted into a pass. Production failures must feed back into the regression set, because the gate only learns from the failures it keeps. Run every change through the fixed set, estimate pass^k, calibrate the judge, and treat an inconclusive verdict as a request for more evidence, not as a pass.

## Where it comes from

- [[notes-on-how-to-evaluate-an-ai-agent-before-production|How to evaluate an AI agent before production]]

## What this builds on

- [[fresh-state-bound-receipts-gate-release-not-green-tests|Fresh state-bound receipts gate release, not green tests]]

## Entities mentioned

- [[Entities/Concept/calibrated-judgment|calibrated judgment]] (Concept)
- [[Entities/Concept/fresh-state-bound-receipts|Fresh state-bound receipts]] (Concept)
- [[Entities/Concept/green-tests|green tests]] (Concept)
- [[Entities/Concept/judge|judge]] (Concept)
- [[Entities/Concept/release-gate|Release gate]] (Concept)
- [[Entities/Concept/single-pass|single pass]] (Concept)
- [[Entities/Concept/statistical-consistency|statistical consistency]] (Concept)
- [[Entities/Method/paired-trials|paired trials]] (Method)
- [[Entities/Dataset/tau-bench|tau-bench]] (Dataset)
- [[Entities/Metric/cohen-s-kappa|Cohen's kappa]] (Metric)
- [[Entities/Metric/pass-k|pass@k]] (Metric)
