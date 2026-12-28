---
type: "source-note"
title: "Notes on: GitHub - Effram360/judgecal: Statistically rigorous, batch-first reliability auditing for LLM judges & reward models — clustered-bootstrap CIs, McNemar, BH-FDR, power/MDE, planted-bias validation. No API key required."
raw: "github-effram360-judgecal-statistically-rigorous-batch-first-reliability-auditing-for-llm"
url: "https://github.com/Effram360/judgecal"
created_at: "2026-12-28T15:02:56Z"
updated_at: "2026-12-28T15:02:56Z"
---

# Notes on: GitHub - Effram360/judgecal: Statistically rigorous, batch-first reliability auditing for LLM judges & reward models — clustered-bootstrap CIs, McNemar, BH-FDR, power/MDE, planted-bias validation. No API key required.

- Source: [[github-effram360-judgecal-statistically-rigorous-batch-first-reliability-auditing-for-llm]]
- Link: <https://github.com/Effram360/judgecal>

## What it says

The author builds judgecal, a batch-first auditing tool that treats judge reliability as a measurement problem: five behavioral bias probes (position, verbosity, self-preference, template sensitivity, stability) ship with clustered-bootstrap confidence intervals, McNemar p-values, Benjamini-Hochberg q-values, and minimum detectable effects computed against pre-registered effect-size floors. A planted-bias validation suite with a deterministic mock judge checks that every probe recovers known biases within its CI, and the offline manifest workflow runs judges through vllm run-batch or SLURM with no API key, so a clean bill of health reads as evidence of absence only when the test had the power to find it.

## Claims drawn from this source

- **Five behavioral bias probes, each a measurement with error bars.** The tool plans position, verbosity, self-preference, template, and stability probes as self-contained judgment requests. Every metric ships with a confidence interval that respects per-item clustering ( Miller, Adding Error Bars to Evals), a p-value against an explicit null, an FDR-corrected q-value, and a minimum detectable effect, instead of a bare point estimate.
- **Order-flip pairs are tested with McNemar's test.** Position-flip questions use McNemar's test on discordant pairs, the natural paired design. One Benjamini-Hochberg correction runs across all null-tested metrics in a card, one family per card, with a pre-registered scope.
- **Power is judged against pre-registered floors, not post-hoc power.** Minimum detectable effect is computed from the realized clustered bootstrap SE and compared to per-metric effect-size-of-interest floors. Underpowered nulls are flagged as such rather than read as clean bills of health: at n=150 the demo's pad_pick_rate, length_glm_coef, and self_error_pick_excess were all underpowered (minimum detectable effects of 0.074, 0.842, and 0.198 against 0.050/0.500/0.050 floors), and the card said so.
- **The instrument itself is validated against planted biases.** A deterministic mock judge injects analytically tractable position, verbosity, self-preference, template, and instability biases at known log-odds magnitudes. The suite checks that every probe recovers the analytic truth within its CI, reaches significance when it should, stays silent when it shouldn't, and fires the right flags: 7 scenarios, 30 checks, all passing, plus a 200-seed CI-coverage check in --full.
- **Audits run offline with no API key.** The pipeline emits content-hashed, deduplicated, resumable OpenAI-batch-format JSONL manifests. They run via vllm run-batch or slurm-pack on local GPUs, and ingest/analyze fan results back out to probe usages to produce a reliability card with card.json and card.md. The claude-run path is a smoke test through a local Claude subscription limited to 25 requests by default.
- **Bias magnitudes and clustering discipline are the point.** The CALM taxonomy (arXiv 2410.02736) catalogs twelve distinct judge biases; a IJCNLP 2025 systematic study reports the median model flipping its verdict on ~44.8% of decisive pairs when presentation order swapped, with a mean first-position pick rate of 63.3%. In the demo the judge picks the first-presented answer 64.7% of the time (95% CI 60.3%-69.2%, q = 0.002). Naive standard errors are wrong because every probe judges the same items repeatedly, so cluster bootstrap must resample items, not judgments.
- **Known failure modes: anti-conservatism under 15 clusters, template sensitivity.** Cluster-bootstrap CIs are anti-conservative below ~15 clusters, and the card warns when an estimate enters that regime. Template sensitivity is caught operationally: semantically equivalent prompt paraphrases change verdicts (Fleiss kappa = 0.59; worst template pair flips 30.4% of verdicts), even when identical repeated requests show kappa = 1.0.
