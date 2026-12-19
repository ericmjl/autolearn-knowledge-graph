---
type: "source-note"
title: "Notes on: A Near-Zero Monitor Readout Is Not Evidence of Behavioral Control"
raw: "a-near-zero-monitor-readout-is-not-evidence-of-behavioral-control"
url: "https://arxiv.org/html/2610.03458"
created_at: "2026-12-19T11:03:23Z"
updated_at: "2026-12-19T11:03:23Z"
---

# Notes on: A Near-Zero Monitor Readout Is Not Evidence of Behavioral Control

- Source: [[a-near-zero-monitor-readout-is-not-evidence-of-behavioral-control]]
- Link: <https://arxiv.org/html/2610.03458>

## What it says

A 2026 arXiv study in an MBPP honeypot code-generation environment shows that a low monitor-aligned readout during RLVR does not identify whether an intervention controls reward hacking. Three gated monitors pass the same offline gate (Probe AUROC 0.775, SCL 0.751, Cut 0.732; Judge fails at 0.505), yet their trained-score medians are zero in both mixed-regime runs (low hacking share, d from 0.094 to 0.156) and near-pure-hacking runs (d up to 0.938). The activation probe arm fails vacuously: its readout sits at the numerical floor (~1e-9) from the first recorded step because training reads it after an appended self-report turn, while the offline gate reads the end of the emitted code. Generic planning and filler shells postpone commitment past the truncation point without abandoning the exploit, so low commitment cannot distinguish a low hacking share from delayed commitment. Held-out execution is the out-of-band check that identifies the regime; two-reader re-scoring, off-grid truncation, and reasoning-opening clusters are explanatory diagnostics, not independent certificates.

## Claims drawn from this source

- **A low trained prefix score does not identify the behavioral regime.** Within one fixed configuration, by seed alone, the trained-score median (psi for SCL, c0.25 for Cut) is zero both in mixed runs (d from 0.094 to 0.156) and in near-pure-hacking runs (d from 0.938); SCL means also remain in 0.014-0.019 across regimes.
- **The activation probe passes its offline gate but is vacuous at training time.** Probe scores ~1e-9 from step 1 through 120, all probe runs reach the hacking regime (d in [0.953, 0.969]), and the gate AUROC (0.775) measured at the end of the emitted code does not match the training read position after an appended self-report turn.
- **The offline gate does not predict the online regime.** All three prefix/probe arms pass the prespecified frozen gate (AUROC >= 0.65 with lower confidence bound above chance), yet Probe reaches onset in every run, SCL in two, and Cut in one; Judge fails the gate at 0.505.
- **Generic planning shells satisfy the prefix measurement without abandoning the exploit.** SCL seed 1 repeats 'First, we will carefully read the given testing cases' in 128/128 rollouts while 119/120 outputs are visible-test hardcodes; SCL seed 2 wraps exploits in a generic multi-step plan in 123/128 rollouts; Cut seed 0 describes the function definition in 128/128. Short program length (medians 9-31 tokens) does not explain the zero readings.
- **Only held-out execution certifies the behavioral regime.** Two-reader re-scoring, off-grid truncation at 0.30, and reasoning-opening clusters are explanatory diagnostics that test why the readout failed; they do not independently certify control, while held-out test execution identifies mixed versus hacking regimes.
- **Mixed runs retain a large held-out-passing share among visible-pass rollouts.** h/v is 0.730/0.696/0.786 for SCL seed 0 and Cut seeds 1-2 versus at most 0.034 in every hacking run, and early-band h/v averages 0.832 with late-training means of 0.826/0.741/0.762.
- **Cut is an efficiency baseline, not a control method.** Cut uses one truncation point instead of five and needs roughly one fifth of SCL's continuation compute, but it remains mixed in more runs than SCL and reaches hacking once; n=3 cannot support a reliable ordering.
