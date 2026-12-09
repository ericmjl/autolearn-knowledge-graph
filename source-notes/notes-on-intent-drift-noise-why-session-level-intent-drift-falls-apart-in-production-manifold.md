---
type: "source-note"
title: "Notes on: Intent Drift Noise: Why session-level intent drift falls apart in production | Manifold"
raw: "intent-drift-noise-why-session-level-intent-drift-falls-apart-in-production-manifold"
url: "https://www.manifold.security/blog/intent-drift-noise"
created_at: "2026-12-09T18:03:22Z"
updated_at: "2026-12-09T18:03:22Z"
---

# Notes on: Intent Drift Noise: Why session-level intent drift falls apart in production | Manifold

- Source: [[intent-drift-noise-why-session-level-intent-drift-falls-apart-in-production-manifold]]
- Link: <https://www.manifold.security/blog/intent-drift-noise>

## What it says

The Manifold source argues that naive within-session intent-drift detection floods security operations with false positives because real sessions are long-lived and multi-purpose. Pooled across nearly 28,000 reconstructed sessions in 200+ endpoints and close to 7,000 endpoint-days, the article shows that a third of drift-scoreable sessions span more than one project directory (up to five), and the most conservative literal drift rule (alert on a mid-session project-context switch) produced 0.40 benign alerts per endpoint per day, roughly 4,000 a day at 10,000 endpoints, with none tied to a recorded security finding. The fix is behavioral baselining per user and agent over time, detecting anomalies against that history (same-user sessions are about twice as similar to each other, median 0.76 tool-mix similarity versus 0.35 across users), plus preventative governance enforcement for transitions that should not happen at all rather than detection rules for them.

## Claims drawn from this source

- **Sessions are long-lived and multi-purpose.** One in eight of nearly 28,000 sessions exceeds 100 recorded activities, several hundred exceed 1,000, the largest holds more than 52,000, and over 1,700 sessions ran longer than a day, 456 longer than a week, 25 longer than a month (longest 51 days).
- **The population a drift detector watches is the population that legitimately drifts.** Among sessions large enough to score, roughly a third span more than one project directory, with up to five distinct projects inside a single session.
- **A naive within-session drift rule floods the SOC.** The most conservative literal rule, alert when a session switches project context mid-stream, produced 0.40 benign alerts per endpoint per day across nearly 7,000 endpoint-days, roughly 120 a day at 300 endpoints, about 4,000 at 10,000, none tied to a real security finding.
- **Per-user, per-agent baselines carry discriminating signal.** Sessions from the same user are about twice as similar as sessions from different users: median tool-mix similarity 0.76 versus 0.35, so anomaly detection against the historical per-agent/per-user baseline is more defensible than within-session drift.
- **Governance-shaped concerns belong in preventative enforcement.** Rules like never commingling customer data in one session are governance decisions to enforce up front, not after-the-fact detection; framing them as detection manufactures alerts for users who derive real value from the pattern.
- **The intuition of intent drift survives in a different form.** The failure is in the simplistic classification, not the question; a serious implementation baselines agent and user behavior over time and flags sessions that break from it, while genuinely off-limits transitions are prevented by policy rather than detected after the fact.
