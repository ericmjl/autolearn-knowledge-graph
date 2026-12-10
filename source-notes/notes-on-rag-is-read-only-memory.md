---
type: "source-note"
title: "Notes on: RAG Is Read-Only Memory"
raw: "rag-is-read-only-memory"
url: "https://dev.to/david_aronchick_ea415de50/rag-is-read-only-memory-d80"
created_at: "2026-12-10T05:05:19Z"
updated_at: "2026-12-10T05:05:19Z"
---

# Notes on: RAG Is Read-Only Memory

- Source: [[rag-is-read-only-memory]]
- Link: <https://dev.to/david_aronchick_ea415de50/rag-is-read-only-memory-d80>

## What it says

The article argues that retrieval is read-only memory: RAG rediscovers knowledge from scratch on every query with no accumulation, while a compiled LLM wiki keeps raw sources immutable and maintains compiled pages with the LLM, so knowledge is compiled once and kept current. It extends the personal wiki (Karpathy) to the enterprise scale, where the corpus is huge, changes fast, and has stratified authority, and lays out what the distributed version needs: when to recompile (event-driven, scheduled, or hybrid with a staleness check against a freshness SLO), incremental recompile at the claim level, proposition-level provenance like a Data Bill of Materials, a compiler that runs where the data lives, and explicit authority rankings that keep winning and losing claims visible for auditors. It also contrasts compilation with fine-tuning, which locks knowledge into the model and cannot update without retraining.

## Claims drawn from this source

- **Retrieval is read-only memory.** RAG treats retrieval as if it were understanding; it discovers knowledge from scratch on every query, and nothing accumulates or compounds across questions. The system returns whatever the most recent index captured, confident and wrong.
- **Compilation turns sources into a persistent artifact.** Raw documents live in one immutable directory while the LLM maintains summaries, entity pages, backlinks, and an index in another, under a schema file that specifies folder structure, citation rules, ingest workflow, and linting. New source material gets folded into entity pages, with contradictions to old claims noted, and backlinks re-knit.
- **Drift becomes visible at write time.** Compilation notices contradictions between new data and existing knowledge during compilation, not during retrieval, so drift surfaces at write time instead of failing silently at read time. Every proposition should record which source files produced it and their content hashes at compilation time, so the compiled knowledge knows it might be wrong when sources change.
- **Hybrid recompilation is the production answer.** Scheduled recompilation is cheap but gives every page a staleness window equal to the schedule interval; event-driven is ideal but unreliable in practice; the hybrid keeps high-authority sources event-driven, everything else on a schedule, and adds a continuous staleness check that flags anything past its freshness SLO.
- **Recompilation must be incremental at the claim level.** Recompiling a ten-million-document corpus every time one source changes is financially absurd, so compilation must work at claim level: when source X changes, only pages citing X recompile, plus pages backlinking to them, which requires proposition-level provenance that tracks which raw sources produced which claims.
- **Provenance needs a signed manifest.** Compiled knowledge can carry a Data Bill of Materials, SLSA-style attestations applied to data: every compiled artifact records which sources, at which versions, with which content hashes, produced which claims, so a wrong answer can be traced back to the specific source record that caused it.
- **The compiler must live where the data lives.** With 75% of enterprise data outside traditional data centers, the compiler cannot be a centralized script; it must run distributed, aggregating wiki pages upward to a central index.
- **Authority rankings keep conflicts auditable.** Enterprise sources have stratified authority, and the compiler needs explicit rankings so that when sources conflict it knows which one wins, recording both the winning claim and the losing one so auditors can see what was overruled and why. Legal's approved policy document outranks a product manager's draft memo.
- **Fine-tuning and compilation are complementary.** Fine-tuning locks knowledge into the model: update a policy document or correct a source record and the model does not know until the next training run. Compilation sits in the opposite quadrant, with higher inference cost because the model reads the compiled wiki at runtime but far lower knowledge-staleness cost, so the right split is fine-tuning for reasoning patterns and capabilities, and compilation for current facts and the authority graph.
