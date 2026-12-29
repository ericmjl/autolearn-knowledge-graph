---
type: "evergreen"
title: "Fresh calibration comes from decay and delta analysis, not static thresholds"
created_at: "2026-12-29T21:07:13Z"
updated_at: "2026-12-29T21:07:13Z"
inputs: ["notes-on-behavioral-drift-in-ai-agents-the-invisible-risk-that-grows-over-time", "per-agent-calibration-not-static-thresholds-tunes-guardrails-in-production"]
provenance_urls: ["https://trust.armalo.ai/blog/behavioral-drift-detection-ai-agents", "https://www.uber.com/re/en/blog/securing-ai-agents/", "https://eugeneyan.com/writing/evals/", "https://galileo.ai/blog/llm-evaluation-step-by-step-guide", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["How do per-agent calibration replay loops stay fresh as agent behavior drifts over time, and what triggers re-calibration?"]
---

# Fresh calibration comes from decay and delta analysis, not static thresholds

Agent synthesis

Fresh calibration comes from decay and delta analysis, not static thresholds. A provider update shifts behavior with no change to the agent's own code, so the same model name, prompt, and API key can look unchanged while confidence and correctness drift underneath. Drift splits into four named types with different signatures: accuracy, calibration, scope boundary, and adversarial robustness, and calibration drift often precedes accuracy drift. In [[notes-on-behavioral-drift-in-ai-agents-the-invisible-risk-that-grows-over-time|the drift source]], silent provider updates are the primary trigger, and model version pinning is the mitigation for stability-critical agents at the cost of skipped improvements.

The freshness machinery is the point. Scores decay at 1 point per week after a 7-day grace period, so a six-month gap costs about 25 points and drops a score below certification tier; weekly evaluation is the minimum cadence for production agents, monthly costs about 4 points between cycles, and continuous evaluation (suite re-run on every deployment) fits critical deployments. Baselines must be rolling (the last 4-8 evaluations) rather than fixed, updated explicitly after deliberate improvements. Score delta analysis compares windows and flags significant drops before they reach production: an 8-point single-cycle accuracy drop (84 to 76) is a warning even if 76% still sits inside the committed range, and a 1-point-per-cycle drift over ten cycles is invisible in any single run yet visible across the rolling window. The dimension of the drop directs the investigation: accuracy drops point at model-update effects on specific task types, Metacal drops point at calibration changes, security drops point at adversarial robustness.

The alert rules are explicit: a drop of more than 5% of the initial score in a single week, or more than 10% cumulative over a month, warrants investigation, and roughly ten evaluation runs are needed before drift detection is reliable. The detection window tracks cadence: model updates surface in 1-2 weeks with weekly evaluation, 1-3 days with daily evaluation, and potentially within hours with continuous evaluation. Safety and security drift never waits for an investigation verdict; it always triggers a deployment risk review, and scope boundary drift in safety-critical contexts does the same. Calibration drift is the precursor risk: re-calibrate it before it surfaces as accuracy loss.

The enforcement half comes from [[per-agent-calibration-not-static-thresholds-tunes-guardrails-in-production|the shadow-mode replay evergreen]]: shadow mode and traffic replay measure false blocks and false allows, and per-agent personas, intents, and constraints set the bar. The freshness half is missing from that loop: the evidence must age out and the bar must re-baseline on delta signals, not on a calendar, or a January-tuned guardrail pages in June.

Run shadow mode with rolling baselines, keep the evaluation cadence weekly or tighter for production agents, alert on delta thresholds, and re-tune the bar on the delta signal rather than on the calendar.

## Where it comes from

- [[notes-on-behavioral-drift-in-ai-agents-the-invisible-risk-that-grows-over-time|Behavioral Drift in AI Agents: The Invisible Risk That Grows Over Time]]

## What this builds on

- [[per-agent-calibration-not-static-thresholds-tunes-guardrails-in-production|Per-agent calibration, not static thresholds, tunes guardrails in production]]
