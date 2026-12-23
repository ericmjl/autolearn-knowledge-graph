---
type: "evergreen"
title: "Sequential support gates keep agreeing sources from shipping unsupported answers"
created_at: "2026-12-23T00:12:19Z"
updated_at: "2026-12-23T00:12:19Z"
inputs: ["notes-on-rag-abstention-thresholds-balancing-errors-and-refusals", "uncertainty-evidence-fusion-turns-source-disagreement-into-an-abstain-signal"]
provenance_urls: ["https://hokstadconsulting.com/blog/rag-abstention-thresholds-balancing-errors-refusals", "https://arxiv.org/html/2607.10491", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://arxiv.org/abs/2005.11401"]
refutation_status: "untested"
answers_questions: ["How does an evidence-fusion abstention mechanism behave when retrieved sources all agree but are jointly wrong, e.g. biased toward the same corpus?"]
---

# Sequential support gates keep agreeing sources from shipping unsupported answers

Agent synthesis

Agreement among retrieved sources is not a support verdict. Sequential support gates, not a confidence score, keep a confident answer from shipping when the evidence does not support it.

In [[notes-on-rag-abstention-thresholds-balancing-errors-and-refusals|the abstention source]], retrieval relevance routes the query and nothing more. Evidence coverage checks every material claim: compound statements break into single claims, each scored one of five statuses (fully supporting, partial, irrelevant, absent or conflicting), and coverage counts fully supported material claims over total material claims. Every high-impact claim needs full support, and supported background facts cannot offset an unsupported legal, financial or safety claim. Contradictions are kept rather than resolved by picking the source that agrees with the draft, and unresolved conflicts route to retry retrieval or abstention. Model uncertainty runs last as a second gate for borderline cases, and a confident answer never cancels a failed support check.

In [[uncertainty-evidence-fusion-turns-source-disagreement-into-an-abstain-signal|the fusion note]], unresolved disagreement becomes global epistemic uncertainty and routes to abstention. Agreement is the blind spot that signal cannot see. When every retrieved source agrees, the fusion channel can look clean while every claim rests on the same wrong corpus, and the only gate that catches this failure is coverage. In [[notes-on-rag-abstention-thresholds-balancing-errors-and-refusals|the abstention source]], the thresholds are fitted on labelled questions and tested on a risk-coverage curve, where coverage is the share answered and selective risk is the error rate among answers, and the policy is locked, frozen and revalidated after material changes to the corpus, model, prompts or request mix.

The synthesis is a failure-mode split. Disagreement is an evidence-fusion signal. Agreement is a support-failure signal. Build the pipeline so agreement passes through a coverage gate before release, and let abstention fire on failed coverage rather than on visible disagreement alone.

## Where it comes from

- [[notes-on-rag-abstention-thresholds-balancing-errors-and-refusals|RAG Abstention Thresholds: Balancing Errors and Refusals]]

## What this builds on

- [[uncertainty-evidence-fusion-turns-source-disagreement-into-an-abstain-signal|Uncertainty-evidence fusion turns source disagreement into an abstain signal]]
