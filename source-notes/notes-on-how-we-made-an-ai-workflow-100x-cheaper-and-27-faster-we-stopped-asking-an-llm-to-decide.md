---
type: "source-note"
title: "Notes on: How we made an AI workflow 100x cheaper and 27% faster: we stopped asking an LLM to decide"
raw: "how-we-made-an-ai-workflow-100x-cheaper-and-27-faster-we-stopped-asking-an-llm-to-decide"
url: "https://dev.to/anis_meziani_52aab42304a8/how-we-made-an-ai-workflow-100x-cheaper-and-27-faster-we-stopped-asking-an-llm-to-decide-k7i"
created_at: "2026-12-27T15:02:50Z"
updated_at: "2026-12-27T15:02:50Z"
---

# Notes on: How we made an AI workflow 100x cheaper and 27% faster: we stopped asking an LLM to decide

- Source: [[how-we-made-an-ai-workflow-100x-cheaper-and-27-faster-we-stopped-asking-an-llm-to-decide]]
- Link: <https://dev.to/anis_meziani_52aab42304a8/how-we-made-an-ai-workflow-100x-cheaper-and-27-faster-we-stopped-asking-an-llm-to-decide-k7i>

## What it says

An industrial manufacturer automated a supplier-email conformity check with an ApowerB workflow that replaced LLM generation loops with a closed-set decision model (Jev, TypeSafe AI) for the two decisions in the flow: email qualification and line-by-line conformity. The swap cut the whole workflow ~27% in machine time and ~100x in cost, accuracy rose from about 90% to about 95%, and the uncertain band becomes an explicit routed path to humans rather than a forced answer. Monitoring is built around three signals: cost per decision, the share of documents going uncertain, and cost per completed document. The author team is honest about the threshold problem: the share of uncertain documents is the first one to move when something drifts, but how to set and re-derive the threshold is still an open question.

## Claims drawn from this source

- **Closed-set decisions should not use a generation loop.** Email qualification and line-by-line conformity both pick an answer from a closed list; the LLM generation loop cost money, was slow, parsed answers outside the list, and produced no usable confidence, so the workflow moved to a decision model that returns a probability per option in one pass.
- **A three-way verdict replaces a boolean.** In the yes/no tool, p >= 0.7 is yes, p <= 0.3 is no, and everything between is uncertain by design; the band is where a human looks. Below min_confidence (0.7 default) the node takes an uncertain route instead of choosing a best guess.
- **The uncertain route is wired before going live.** If a workflow has no uncertain route, the run fails with classifier_uncertain and names the best guess and confidence; the run never silently routes a doubtful document to the closest label.
- **Decisions are traced with best guess kept for the reviewer.** The classifier node writes the route, label, confidence, best guess when it hesitated, and usage into the run's trace; the best guess is kept for the reviewer and never presented as a decision.
- **Monitoring tracks cost per decision, uncertain share, and cost per completed document.** Three signals: every model call's usage in the trace, the share of documents going to uncertain (the number that drives human workload, and the first one to move when something drifts), and model cost plus human-finished documents divided by documents that went through.
- **When the uncertain share creeps up, look at confidence scores first.** A wave of documents sitting just below the threshold points to a description to rewrite or a threshold to revisit, not necessarily a model to change.
- **Calibration error is real: 0.107 out-of-distribution.** An independent study found Jev's calibration error at 0.107 on out-of-distribution support tickets; the 0.7 threshold is a starting point, not a truth.
- **Descriptions are the new prompt.** Jev decides from route descriptions, not names; a vague description gives a vague decision, so descriptions are reviewed and versioned like prompts, and a route without a description is rejected at validation time (uncertain is a reserved route name).
- **The workflow is not a free lunch: it only works on closed questions.** The moment the answer has to be written, extracted, or explained, the team goes back to the LLM: the LLM writes, the decision model decides; the Decision Agent template never classifies or scores items with an LLM when a Jev tool can do it.
- **Thresholds, drift, and downstream routing after uncertain remain open.** The author team lists as unsolved: how to set the threshold (per workflow, per route, or learned from human corrections), what should come after uncertain (straight to a human vs first to a stronger LLM), how to detect drift, and long-input handling.
