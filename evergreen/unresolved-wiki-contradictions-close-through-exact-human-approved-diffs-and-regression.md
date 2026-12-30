---
type: "evergreen"
title: "Unresolved wiki contradictions close through exact human-approved diffs and regression lint"
created_at: "2026-12-30T15:08:21Z"
updated_at: "2026-12-30T15:08:21Z"
inputs: ["notes-on-github-cameraphp-interactive-contradiction-resolution-lab-a-deterministic-laboratory-for", "an-llm-wiki-stays-current-through-typed-drift-checks-and-risk-scaled-review", "lint-keeps-an-agent-kept-wiki-honest-by-separating-defects-from-judgment-calls"]
provenance_urls: ["https://github.com/cameraphp/interactive-contradiction-resolution-lab", "https://www.glukhov.org/knowledge-management/knowledge-systems-architectures/compiled-knowledge/llm-wiki-maintenance-knowledge-drift/", "https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://clawhub.ai/dexio/dexio-wiki-lint", "https://rohitghumare.com/blog/llm-wiki-v2/"]
refutation_status: "untested"
answers_questions: ["When a structural or semantic drift check finds an unresolved contradiction between wiki pages, what does the wiki do with the page afterwards and for how long?"]
---

# Unresolved wiki contradictions close through exact human-approved diffs and regression lint

Agent synthesis

An unresolved contradiction does not die with [[notes-on-github-cameraphp-interactive-contradiction-resolution-lab-a-deterministic-laboratory-for|the lint report]]. It closes through an exact diff that a human approves, an apply step that re-derives the diff byte-identically, and a regression lint that catches anything new.

In [[notes-on-github-cameraphp-interactive-contradiction-resolution-lab-a-deterministic-laboratory-for|the contradiction-resolution source]], the detector compares claims that share a subject and a predicate, or an explicit ordering rule such as a service not entering production before retirement. Each finding is classified HIGH, MEDIUM or LOW, and the reviewer gets a proposal carrying a rationale, a risk warning, an exact diff and a diff hash. Security, compliance, authorization, identity, safety, production_status or business_critical predicates force HIGH, so Mira's reviewer authorization and the Atlas lifecycle route to human review rather than auto-apply.

In [[notes-on-github-cameraphp-interactive-contradiction-resolution-lab-a-deterministic-laboratory-for|the contradiction-resolution source]], resolutions never delete a claim. They change status metadata, add time scoping with as_of, or append an open question, so the history stays inspectable. The approval event binds the proposal hash to the diff hash, and apply refuses any proposal whose diff no longer matches the live page. HIGH findings additionally require an explicit confirm, and a stale approval is rejected when the affected page or claim changed after the proposal was created.

According to [[an-llm-wiki-stays-current-through-typed-drift-checks-and-risk-scaled-review|the typed-drift evergreen]], drift arrives as six typed categories with risk-scaled review windows. According to [[lint-keeps-an-agent-kept-wiki-honest-by-separating-defects-from-judgment-calls|the lint evergreen]], broken links and secrets are mechanical defects while stale pages, orphans and long pages are hints that need a person. The human gate in the contradiction lab makes that split concrete: the reviewer quotes at least 12 hex characters of the diff hash and gives a reason, and after one MEDIUM fix applies, the lint still reports 5 remaining contradictions (HIGH 2, MEDIUM 1, LOW 2), so an unresolved finding persists as a typed open entry instead of vanishing when the page looks clean.

The audit log is hash-chained rather than a mutable status field. Each event records the timestamp, operation, actor, contradiction id, proposal id, source claim ids, old and new content hashes, proposal and diff hashes, result, reason and the previous event hash. Truncation of the chain is detectable only if the head hash is kept somewhere else. The lab runs without authentication or authorization, so the actor name is a label, not an identity, and source text that reads like an instruction is treated as inert data that produces zero claims.

Wire the contradiction queue into the weekly review: detect typed findings, propose exact diffs, require a human to approve the diff hash, apply only after byte-identical re-derivation, and re-lint to catch regressions, with the audit chain and the head hash stored off the wiki itself. (see: [[an-llm-wiki-stays-current-through-typed-drift-checks-and-risk-scaled-review|typed drift checks keep an LLM wiki current]])

## Where it comes from

- [[notes-on-github-cameraphp-interactive-contradiction-resolution-lab-a-deterministic-laboratory-for|GitHub - cameraphp/interactive-contradiction-resolution-lab: A deterministic laboratory for detecting, classifying, and resolving contradictions in LLM-maintained knowledge bases, with human approval gates, auditable diffs, hash-chained logs, prompt-injection tests, and regression linting.]]

## What this builds on

- [[an-llm-wiki-stays-current-through-typed-drift-checks-and-risk-scaled-review|An LLM wiki stays current through typed drift checks and risk-scaled review]]
- [[lint-keeps-an-agent-kept-wiki-honest-by-separating-defects-from-judgment-calls|Lint keeps an agent-kept wiki honest by separating defects from judgment calls]]
