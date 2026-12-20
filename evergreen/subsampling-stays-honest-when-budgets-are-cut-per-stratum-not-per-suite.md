---
type: "evergreen"
title: "Subsampling stays honest when budgets are cut per-stratum, not per-suite"
created_at: "2026-12-20T13:11:34Z"
updated_at: "2026-12-20T13:11:34Z"
inputs: ["notes-on-llm-evaluation-infrastructure-the-complete-guide", "fast-cheap-checks-gate-merges-while-paired-pass-k-runs-nightly-and-pre-release"]
provenance_urls: ["https://blog.prompt20.com/posts/eval-infrastructure/", "https://www.evalsuites.com/guides/production-ai-agent-eval-suite-ci-cd", "https://makeyouragent.ai/blog/stop-flaky-ai-agent-evals-release-gates", "https://www.endorlabs.com/learn/why-evals-are-the-missing-layer-in-integration-testing", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How do you keep the paired pass^k nightly gate honest when the cost ceiling forces subsampling?"]
---

# Subsampling stays honest when budgets are cut per-stratum, not per-suite

Agent synthesis

Subsampling stays honest when the budget is cut per-stratum, not per-suite. The mechanism is stratification with a frozen core: when the cost ceiling forces a smaller suite, the kept items are the ones that discriminate between candidates, sampled across difficulty, user segment, length, and domain, while the hand-curated regression core (100-500 prompts that previously revealed bugs) never gets cut. In [[notes-on-llm-evaluation-infrastructure-the-complete-guide|the eval-infrastructure source]], a serious release gate covers 1000-5000 items across strata at about $0.01 per item with a judge, $30-250 per release with multi-seed re-runs and paired bootstrap confidence intervals, and flags a regression by comparing each stratum against the shipped baseline rather than trusting the mean. Borderline verdicts inside CI noise go to a human, not to a quiet pass.

In [[fast-cheap-checks-gate-merges-while-paired-pass-k-runs-nightly-and-pre-release|the fast-cheap-checks note]], the deterministic tier stays cheap and blocks a merge while the paired pass^k nightly gate spends what the reduced suite buys. The budget side that the nightly gate cannot ignore is quantified in [[notes-on-llm-evaluation-infrastructure-the-complete-guide|the eval-infrastructure source]]: a 128k-token input costs 100x a 1k-token input, agent evals run $0.10-$1.00 per item, and pass@k with k=10+ costs k-times the inference, so budgets get planned per-stratum, not in aggregate. A full eval per PR runs $50-$500, which is why PR runs subsample while release runs keep the full set. Flaky tests get quarantined with N=10 majority-pass evidence before they re-enter the gate. The synthesis is a nightly gate whose reduced suite is planned, not assumed: stratify the sample, hold the regression core, gate per-stratum with confidence intervals, and send borderline verdicts to humans. (see: [[fast-cheap-checks-gate-merges-while-paired-pass-k-runs-nightly-and-pre-release|fast cheap checks gate merges while paired pass^k runs nightly and pre-release]])

Start the nightly job with the regression core at full size, stratify the reduced tail by the segments you actually serve, and never let a cost ceiling silently delete the cases that would catch a real regression.

## Where it comes from

- [[notes-on-llm-evaluation-infrastructure-the-complete-guide|LLM Evaluation Infrastructure: The Complete Guide]]

## What this builds on

- [[fast-cheap-checks-gate-merges-while-paired-pass-k-runs-nightly-and-pre-release|Fast cheap checks gate merges while paired pass^k runs nightly and pre-release]]
