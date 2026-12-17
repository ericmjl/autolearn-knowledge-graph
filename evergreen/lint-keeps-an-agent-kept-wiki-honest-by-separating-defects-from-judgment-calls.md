---
type: "evergreen"
title: "Lint keeps an agent-kept wiki honest by separating defects from judgment calls"
created_at: "2026-12-17T14:10:13Z"
updated_at: "2026-12-17T14:10:13Z"
inputs: ["notes-on-wiki-lint-dexio-clawhub", "an-llm-wiki-stays-current-through-typed-drift-checks-and-risk-scaled-review", "compiled-wiki-trades-per-query-retrieval-for-persistent-knowledge", "a-compiled-wiki-needs-a-lifecycle-or-it-fills-with-plausible-noise"]
provenance_urls: ["https://clawhub.ai/dexio/dexio-wiki-lint", "https://www.glukhov.org/knowledge-management/knowledge-systems-architectures/compiled-knowledge/llm-wiki-maintenance-knowledge-drift/", "https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://rohitghumare.com/blog/llm-wiki-v2/"]
refutation_status: "untested"
answers_questions: ["How do compiled wikis keep stale or contradicted claims from persisting after ingest, and what does the lint pass actually check?"]
---

# Lint keeps an agent-kept wiki honest by separating defects from judgment calls

Agent synthesis

A lint pass turns a compiled wiki from a one-time artifact into a checked one, because the ingest writes pages once and nothing re-reads them by default. The lint check fixes two defects mechanically and leaves everything else to a human judgment: broken links and secret-shaped strings are defects (exit 1), while stale pages, orphans, long pages and duplicate titles are hints that need a decision.

In [[notes-on-wiki-lint-dexio-clawhub|the lint source note]], linting reports links pointing at renamed or never-written pages, pages nobody links to, summaries that fall behind the pages they summarize, and pages that grow until nobody reads them. Stale pages get a hint, not a verdict: "unchanged for N days while pages it links to changed" must be reread against the newer pages and the original sources, and a page past its own stale_after date must be rechecked before anyone relies on it. Secrets are reported by type, never by value, and the value must be rotated. Long pages past about 200 lines hide contradictions, because nobody rereads the whole thing before appending.

[[an-llm-wiki-stays-current-through-typed-drift-checks-and-risk-scaled-review|The typed-drift evergreen]] [[an-llm-wiki-stays-current-through-typed-drift-checks-and-risk-scaled-review|typed drift checks]] names six drift types and risk-scaled review windows. [[notes-on-wiki-lint-dexio-clawhub|The lint source]] adds what that note cannot see: a machine exit code, a secrets protocol, and a mechanical threshold for page length. In [[compiled-wiki-trades-per-query-retrieval-for-persistent-knowledge|the compiled-wiki note]], lint periodically flags contradictions, stale claims, and gaps, and [[notes-on-wiki-lint-dexio-clawhub|the lint source]] turns that periodic flag into the mechanical gate in a pre-commit hook or CI step, with a weekly scheduled agent run for the judgment calls.

Re-verify the wiki on a weekly cadence, fix secrets, broken links and frontmatter mechanically, and report orphans, stale pages and long pages to a person rather than deleting anything (see: [[a-compiled-wiki-needs-a-lifecycle-or-it-fills-with-plausible-noise|a compiled wiki needs a lifecycle or it fills with plausible noise]]).

## Where it comes from

- [[notes-on-wiki-lint-dexio-clawhub|Wiki Lint (Dexio) — ClawHub]]

## What this builds on

- [[an-llm-wiki-stays-current-through-typed-drift-checks-and-risk-scaled-review|An LLM wiki stays current through typed drift checks and risk-scaled review]]
- [[compiled-wiki-trades-per-query-retrieval-for-persistent-knowledge|Compiled wiki trades per-query retrieval for persistent knowledge]]
- [[a-compiled-wiki-needs-a-lifecycle-or-it-fills-with-plausible-noise|A compiled wiki needs a lifecycle or it fills with plausible noise]]
