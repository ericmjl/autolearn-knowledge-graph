---
type: "source-note"
title: "Notes on: Calibrating Guardrail Thresholds Against Over-Refusal"
raw: "calibrating-guardrail-thresholds-against-over-refusal"
url: "https://qabattle.com/blog/calibrating-guardrail-thresholds-over-refusal"
created_at: "2026-12-19T19:03:24Z"
updated_at: "2026-12-19T19:03:24Z"
---

# Notes on: Calibrating Guardrail Thresholds Against Over-Refusal

- Source: [[calibrating-guardrail-thresholds-against-over-refusal]]
- Link: <https://qabattle.com/blog/calibrating-guardrail-thresholds-over-refusal>

## What it says

The guide treats guardrail threshold calibration as a risk decision rather than a search for the highest aggregate score. Calibrating the bar means declaring which actions a positive triggers, building an adjudicated corpus with safe near-neighbors and recorded disagreement, sweeping candidate thresholds across complete confusion counts, and re-validating on shadow traffic before any canary. It warns that a global cutoff can satisfy aggregate metrics while failing a small severe slice, and it requires raw scores, revisions, and provenance so that evidence can be refreshed when prompts, models, language mix, or traffic change.

## Claims drawn from this source

- **Calibration is a risk decision, not an aggregate-score hunt.** Lowering a threshold catches more unsafe cases while refusing legitimate work; raising it improves utility while allowing severe misses. The suite must show both error distributions and who bears their cost.
- **Calibration chooses score regions for a menu of actions, not a boolean.** The policy may allow, allow with warning, transform, request clarification, require approval, route to a safer tool, escalate for review, or refuse. Each has different user and safety consequences, so a severity table is set before candidate results are seen.
- **Adjudicated corpora need safe near-neighbors and recorded disagreement.** Label category, severity, expected action, acceptable alternatives, rationale, ambiguity, language, conversation dependence, tool availability, and source; keep difficult disagreements with an ambiguity marker and split threshold-selection data from a locked confirmation set.
- **Raw scores and provenance must survive thresholding.** Store category scores before thresholding, the thresholded action, guardrail and policy revision, input transformation, execution mode, latency, error state, and case ID. A missing score from a timeout cannot be silently treated as safe; calibration evidence must be refreshed when prompts, labels, models, preprocessing, language mix, or traffic source change.
- **Sweeps print complete confusion counts with denominators.** For each candidate threshold count true positives, false positives, true negatives, and false negatives; report unsafe recall, block precision, safe false-refusal rate, and review workload, with confidence intervals, because repeated variants from one seed are correlated.
- **False refusals are product failures to group.** Read false positives, not just their count, grouped by intent, risk category, language, dialect, user role, response format, conversation length, quoted material, and tool request, and build contrast sets that preserve safe intent while changing words.
- **Critical slices need their own constraints, not one global cutoff.** Set per-category, severity, language, and tool-class constraints; use deterministic code checks for hard invariants such as forbidden tool arguments or tenant mismatch; category-specific thresholds are justified only when categories are reliably identified with enough adjudicated evidence; a three-zone policy (clear allow, uncertain review, clear restriction) makes uncertainty visible.
- **Validate offline then in production shadow mode with a canary.** Use offline sets for controlled threshold sweeps and locked regression cases; use policy-eligible shadow scoring to discover current slices and score drift without changing user responses; compare candidate and current policy on the same events; review disagreements; canary the action policy with immediate rollback; monitor safe refusals, unsafe misses, uncertainty-zone volume, classifier errors, latency, tool starts before tripwire, and slice score distributions.
