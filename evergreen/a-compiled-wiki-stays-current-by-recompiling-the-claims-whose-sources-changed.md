---
type: "evergreen"
title: "A compiled wiki stays current by recompiling the claims whose sources changed"
created_at: "2026-12-10T05:18:31Z"
updated_at: "2026-12-10T05:18:31Z"
inputs: ["notes-on-rag-is-read-only-memory", "compiled-wiki-trades-per-query-retrieval-for-persistent-knowledge"]
provenance_urls: ["https://dev.to/david_aronchick_ea415de50/rag-is-read-only-memory-d80", "https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation"]
refutation_status: "untested"
answers_questions: ["How does a compiled wiki stay current when sources change or get superseded?"]
---

# A compiled wiki stays current by recompiling the claims whose sources changed

Agent synthesis

A compiled wiki stays current by recompiling the claims whose sources changed, not the whole corpus. Raw sources stay immutable inputs and the wiki pages stay derived outputs, so the compilation step reads, synthesizes, and integrates new information into a standing structure rather than re-deriving it on every query. That shape keeps drift visible at write time: contradictions with existing knowledge surface during compilation instead of failing silently at retrieval.

The write-time visibility needs claim-level provenance. According to [[notes-on-rag-is-read-only-memory|the new source]], every proposition should record which source files produced it and their content hashes at compilation time, so the compiler can work out the blast radius of a change and recompile only the pages that cite that source, plus the pages that backlink to them. That record also serves audit: a signed manifest of sources, versions, and content hashes, like a Data Bill of Materials for data, traces a wrong answer back to the source record that caused it. The recompile itself is hybrid, not a full rebuild: high-authority sources recompile event-driven, everything else runs on a schedule, and a continuous check flags anything that drifts past its freshness SLO. Scheduled-only recompilation leaves every page with a staleness window equal to the schedule interval.

The persistence half comes from [[compiled-wiki-trades-per-query-retrieval-for-persistent-knowledge|the sampled compiled-wiki note]]: the wiki moves RAG's per-query work into a one-time ingest and maintenance pass, but it inherits RAG's limits, since a wiki compiled from the same sources is only as reliable as that interpretation. The missing mechanics come from [[notes-on-rag-is-read-only-memory|the new source]]: the provenance trail and the hybrid trigger that let the wiki say which pages to recompile and why. When sources carry stratified authority, the compiler needs explicit rankings so that a page records both the winning claim and the losing one, and auditors can see what was overruled and why.

Keep raw sources immutable and every claim traceable to them. Recompile low-authority sources on a schedule and the high-authority ones event-driven, recompile by claim rather than by corpus, and run a continuous freshness check against a per-page SLO. Fine-tuning locks current facts into the model and cannot update without retraining; pair it with compilation, which carries current facts and the authority graph, and let the wiki hold the freshness burden the weights cannot.

## Where it comes from

- [[notes-on-rag-is-read-only-memory|RAG Is Read-Only Memory]]

## What this builds on

- [[compiled-wiki-trades-per-query-retrieval-for-persistent-knowledge|Compiled wiki trades per-query retrieval for persistent knowledge]]
