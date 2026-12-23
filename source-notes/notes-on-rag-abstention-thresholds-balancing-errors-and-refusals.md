---
type: "source-note"
title: "Notes on: RAG Abstention Thresholds: Balancing Errors and Refusals"
raw: "rag-abstention-thresholds-balancing-errors-and-refusals"
url: "https://hokstadconsulting.com/blog/rag-abstention-thresholds-balancing-errors-refusals"
created_at: "2026-12-23T00:02:51Z"
updated_at: "2026-12-23T00:02:51Z"
---

# Notes on: RAG Abstention Thresholds: Balancing Errors and Refusals

- Source: [[rag-abstention-thresholds-balancing-errors-and-refusals]]
- Link: <https://hokstadconsulting.com/blog/rag-abstention-thresholds-balancing-errors-refusals>

## What it says

The author sets RAG abstention thresholds by the cost of a wrong answer, not confidence alone. Retrieval relevance, evidence coverage and model uncertainty run as separate sequential gates, not interchangeable checks, and the chosen thresholds are fitted on labelled questions and tested on a held-out set with a risk-coverage curve, tracking unsupported answers, false refusals, coverage and cost rather than confidence alone.

## Claims drawn from this source

- **Retrieval relevance is a routing check, not a support verdict.** BM25, dense similarity and rerankers all score relevance, not answer support; even a high-scoring passage may leave out a required date, exception or condition, so retrieval scores route a query and never decide abstention by themselves.
- **Evidence coverage tests whether sources support each material claim.** Compound statements are broken into single claims, each assigned one of five statuses (fully supporting, partial, irrelevant, absent or conflicting), and coverage is measured as fully supported material claims over total material claims, with every high-impact claim needing full support.
- **Contradictory evidence must be kept, not averaged away.** The check keeps contradictory evidence rather than picking the source that agrees with the draft, and unresolved conflicts route to retry retrieval or abstention unless a source-authority rule resolves them.
- **Uncertainty is a second gate, never a replacement for support.** A confident answer is not necessarily a supported answer; uncertainty signals decide whether an answer is stable enough to release only after retrieval and evidence checks pass, and a favourable uncertainty score never cancels failed support.
- **Gates run in sequence, all-pass and risk-scored variants included.** A retrieve-evaluate-gate-act pipeline blocks or rewrites a fluent but unsupported response; neither gate type should let a favourable score cancel a hard evidence or safety failure.
- **Thresholds are fitted on labelled data and cost, not confidence.** Expected loss combines P(wrong answer) x C_wrong plus refusal and escalation costs with per-request probabilities over the same population, and thresholds are chosen to minimise expected loss within safety, coverage and reviewer-capacity limits.
- **The policy is locked, held out and revalidated on change.** The index, prompt, model and scoring rules are frozen before splitting, same-source and near-duplicate questions stay in the same split, and the thresholds are recalibrated after material changes to the corpus, model, prompts or request mix, with a 0.8 confidence cut-off explicitly rejected as too coarse.
