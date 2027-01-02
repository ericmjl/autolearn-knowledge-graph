---
type: "source-note"
title: "Notes on: Eval Set Rot: Why Your Score Trends Up While Users Trend Down - TianPan.co"
raw: "eval-set-rot-why-your-score-trends-up-while-users-trend-down-tianpan-co"
url: "https://tianpan.co/blog/2026/05/01/eval-set-rot-six-months-after-launch"
created_at: "2027-01-02T18:03:12Z"
updated_at: "2027-01-02T18:03:12Z"
---

# Notes on: Eval Set Rot: Why Your Score Trends Up While Users Trend Down - TianPan.co

- Source: [[eval-set-rot-why-your-score-trends-up-while-users-trend-down-tianpan-co]]
- Link: <https://tianpan.co/blog/2026/05/01/eval-set-rot-six-months-after-launch>

## What it says

The article argues that a passing golden eval set can rot quietly underneath: the set is answering a question built around the traffic distribution of launch week, while production traffic has shifted and the team's pass rate rises because the set gets easier, not because the model improves. It argues for a versioned sampling policy, a shadow set built fresh each cycle, and direct drift measurement (KL divergence over intent categories, embedding-space coverage, per-cohort pass-rate vs traffic share) instead of waiting for customer complaints.

## Claims drawn from this source

- **An eval set is an increasingly unprincipled sample as it grows.** An eval case enters the set because someone decided it was important; over months, the policy shifts from the original research interviews to bug reports and loudest complainant, and the pass rate stops being a defensible relationship to the live distribution.
- **Aggregate pass rate masks two distinct failure modes.** Calibration drift (the set answering a question the team no longer cares about) and easy-case accumulation (bug reports skew toward cases with clear expected outputs while hard cases get added slowly) demand different fixes: resampling versus deletion discipline and per-cohort weighting.
- **A shadow set runs in parallel with the gold set.** The gold set is curated, hand-labeled, and refreshed quarterly for regression detection; the shadow set is rebuilt fresh each cycle from a stratified sample of recent production traffic, is not trusted to gate releases, and exists to detect distribution shift.
- **Gold-shadow disagreement is the signal for refresh.** When the gold and shadow sets agree, the gold set is still a faithful proxy for production; when they disagree beyond a threshold, the gold set has gone stale and is due for refresh, replacing a fixed calendar cadence.
- **Shadow-to-gold promotion requires multi-cycle persistence.** The promotion rule requires a shadow case category to have been present at meaningful weight across multiple sampling cycles before it earns a place in the gold set, otherwise the gold set inherits whatever was loud last month.
- **Direct drift measurements catch rot before complaints arrive.** The practical implementations are intent-category KL divergence between production traces and eval cases, embedding-space coverage (how much of the production embedding cloud is within a radius of any eval case), and per-cohort pass-rate weighted by traffic share.
- **Deprecated cases must be retired on a two-cycle rule.** If no production trace has matched a case's pattern in two refresh cycles, the case is a candidate for retirement; a 2,000-case set where 600 cases describe a feature deprecated last year drags the score around for no reason.
- **Degradation is gradual and compounds with the gap between policy and live distribution.** A 2025 LLMOps survey noted that models left unchanged for six months saw error rates jump roughly 35% on new data; the shape of the degradation is gradual, invisible in the aggregate, and the same as the gap between the eval policy and the live distribution.
