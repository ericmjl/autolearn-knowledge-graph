---
type: "evergreen"
title: "Per-workload baselines and unit-of-work ratios separate runaway loops from busy days"
created_at: "2026-12-29T15:05:11Z"
updated_at: "2026-12-29T15:05:11Z"
inputs: ["notes-on-ai-cost-anomaly-detection-that-catches-real-problems", "spend-ratios-and-multi-metric-alerting-not-absolute-cost-expose-runaway-agents"]
provenance_urls: ["https://projectcozy.me/blog/ai-cost-anomaly-detection", "https://tianpan.co/blog/2026/04/17/ai-oncall-alerting-nondeterministic-systems", "https://runcycles.io/blog/ai-agent-silent-failures-why-200-ok-is-the-most-dangerous-response", "https://dev.to/opsveritas/your-agent-returned-200-and-did-nothing-detecting-silent-failures-with-token-counts-1nc2", "https://stackoverflow.blog/2026/10/08/a-green-exit-code-is-not-evidence-that-the-work-happened/", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/", "https://dev.to/oolongtea2026/the-blind-spot-problem-when-your-agent-reports-success-but-processes-nothing-55co"]
refutation_status: "untested"
answers_questions: ["Can spend-ratio alerting be tuned automatically from historical traces instead of six or more months of manual threshold tuning?"]
---

# Per-workload baselines and unit-of-work ratios separate runaway loops from busy days

Agent synthesis

Per-workload rolling baselines and unit-of-work ratios separate a runaway loop from a busy day. Total spend cannot tell a loop apart from growth, because both look like more tokens per hour. The fix lives in how the baseline is built and what the alert measures, not in a better dashboard.

In [[notes-on-ai-cost-anomaly-detection-that-catches-real-problems|the ProjectCOZY source]], each anomaly has a distinct shape across four primitives (input tokens, output tokens, cached input, request count): a runaway loop shows rising request count with roughly flat cost per request and rising input per request; a caching regression leaves counts and output flat while uncached input jumps; context bloat shows flat counts with input per request stepping up once and staying there; a reasoning-model switch raises output several-fold with input unchanged. Baselines go per tagged workload, not per account, because an account-level series sums a nightly batch, an interactive assistant, a CI bot, and ad hoc developer runs whose variances drown any one of them. A nightly job with near-constant volume can carry a 50 percent deviation band; an interactive workload needs a wider one. The comparison window is the median of the same hour on the same weekday over the past four weeks, not the raw mean, so a single prior incident cannot inflate the baseline. A ratio of three means the same thing on a quiet Sunday and a busy Tuesday, and it is scale-free.

Cost per unit of work is the discriminator between growth and defect. If tokens per hour triple and cost per run holds steady, the system did three times the work and that is a capacity question. If tokens triple while runs per hour stay flat, each run got three times more expensive, and that is almost always a defect. A further tell arrives from the turn tail: a healthy workload finishes most runs in a handful of turns, while a looping one piles runs up at the configured ceiling, so the share of runs hitting the turn ceiling trips an alert before token numbers move. In [[spend-ratios-and-multi-metric-alerting-not-absolute-cost-expose-runaway-agents|the spend-ratios note]], the alert fires on the ratio of actual to expected tokens rather than on the bill, and the hard cap lives below the application layer. The ProjectCOZY mechanics supply the missing pieces of that recipe: where the denominator comes from (per-workload rolling median, four weeks), why the workload tag matters, and how to read the ratio so a noisy interactive workload does not page you over two dollars.

On automatic tuning: the baseline mechanics are fully mechanical (log the four primitives per workload per hour, compute the rolling median, alert when the hour exceeds three times that median plus an absolute floor), but threshold calibration is not. The source says to tune from the false positives actually observed over the first month rather than guessing up front, and to treat slow drift with a monthly human comparison of cost per unit of work against the figure from three months ago. Rate-of-change detection is blind to anything that grows smoothly, so a sprint-by-sprint prompt increase never trips the ratio; only a human review catches it. Page only when a woken human can act in ten minutes (disable the workload, roll back the deploy, revert the prompt); digest the rest daily. Build the per-workload baseline and the unit metric first, alert on the ratio with an absolute floor, and review the slow drift monthly. (see: [[spend-ratios-and-multi-metric-alerting-not-absolute-cost-expose-runaway-agents|alert on deviation from expected consumption and never on the bill]])

## Where it comes from

- [[notes-on-ai-cost-anomaly-detection-that-catches-real-problems|AI Cost Anomaly Detection That Catches Real Problems]]

## What this builds on

- [[spend-ratios-and-multi-metric-alerting-not-absolute-cost-expose-runaway-agents|Spend ratios and multi-metric alerting, not absolute cost, expose runaway agents]]
