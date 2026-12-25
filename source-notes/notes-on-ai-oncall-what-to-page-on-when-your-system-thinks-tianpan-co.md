---
type: "source-note"
title: "Notes on: AI Oncall: What to Page On When Your System Thinks - TianPan.co"
raw: "ai-oncall-what-to-page-on-when-your-system-thinks-tianpan-co"
url: "https://tianpan.co/blog/2026/04/17/ai-oncall-alerting-nondeterministic-systems"
created_at: "2026-12-25T05:05:00Z"
updated_at: "2026-12-25T05:05:00Z"
---

# Notes on: AI Oncall: What to Page On When Your System Thinks - TianPan.co

- Source: [[ai-oncall-what-to-page-on-when-your-system-thinks-tianpan-co]]
- Link: <https://tianpan.co/blog/2026/04/17/ai-oncall-alerting-nondeterministic-systems>

## What it says

The source argues that AI oncall is a distinct discipline: infrastructure being green does not mean the system is working. It enumerates alerting signals for nondeterministic systems (quality judging, token-spend ratios, refusal rate in both directions, session step counts), the false-positive and threshold-tuning discipline behind each, and the enforcement layer that must act without a human at 2 AM.

## Claims drawn from this source

- **Green infrastructure hides catastrophic failure.** A market-research pipeline spent eleven days with green dashboards while four LangChain agents looped indefinitely; by the time anyone checked the bill, the projected $127 weekly cost had become $47,000. Traditional monitoring detects crashes, latency spikes, and error rates; AI systems can hit all infrastructure SLOs while producing wrong outputs, looping, or wasting thousands. The absence of errors is not evidence of correctness.
- **Quality alerting needs LLM-as-judge on sampled traffic.** Run an LLM-as-judge to score a random sample of live responses on factual accuracy, task completion, format adherence, and absence of harmful content. Alert when scores shift more than two standard deviations from baseline, or when more than 5% of sampled responses fall below a defined quality threshold. Teams report six or more months of threshold tuning, and multi-metric alerting combining quality, engagement proxies, and session length reduces false positives by roughly 40% versus any single signal.
- **Alert on token-spend ratios, not absolute cost.** The GetOnStack incident is the canonical example: context accumulation grew token usage from 5,000 to 80,000+ tokens per session step, a 16x ratio with the absolute cost still unusual-looking only after the fact. If a system averages 1,000 tokens per request and a session consumes 45,000, that is the alert regardless of whether the bill looks alarming yet.
- **Alerts without enforcement fail at 2 AM.** The critical lesson from the $47K incident is that alerts require humans to respond. A hard token cap enforced at the infrastructure layer stops runaway costs automatically. Alert at 70% of session budget; kill at 100%, and the kill must require no human intervention at 2 AM. Hard conversation turn limits that hand off to humans gracefully, and circuit breakers that open when tool-call failure rates spike, serve the same enforcement role.
- **Refusal rate is a leading indicator in both directions.** Track the fraction of requests where the model declines to respond or heavily hedges as a metric with alert thresholds in both directions. A refusal-rate spike can mean a provider safety-tuning update, a prompt-injection campaign, or a prompt change that made requests look policy-violating. A refusal-rate drop is often more dangerous: it signals the model is becoming more permissive, trending toward the kind of sycophancy that triggered the GPT-4o rollback. Segment refusal rates by request category, since a category-specific spike points to category-specific behavior that needs a different response.
- **Session step count exposes loops before cost or errors.** Agents that loop, tool calls that recurse unexpectedly, and conversations that grow without bound all show up as unusually high step counts before they show up in cost or error alerts. A session on step 47 of a task that should take 8 steps is almost certainly in trouble.
- **AI incidents break traditional incident-response assumptions.** Non-determinism makes reproduction unreliable; root cause is ambiguous by design (a provider update, distribution drift, prompt injection, or user phrasing shifts can all produce the same degraded outcome); quality regression can happen without any deployment on the team's side; incidents accrue silently at scale. The staged approach: contain in the first hour (fallback model, feature flag, output filtering, temperature reduction), fan out and strengthen in the first 24 hours (golden eval dataset, log automation), then fix at the source and build regression tests from every failure mode.
