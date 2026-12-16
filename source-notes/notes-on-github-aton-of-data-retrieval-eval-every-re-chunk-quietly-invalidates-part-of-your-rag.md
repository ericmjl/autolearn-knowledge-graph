---
type: "source-note"
title: "Notes on: GitHub - aton-of-data/retrieval-eval: Every re-chunk quietly invalidates part of your RAG test suite. retrieval-eval tells you which labels are still true, and repairs the ones it can."
raw: "github-aton-of-data-retrieval-eval-every-re-chunk-quietly-invalidates-part-of-your-rag"
url: "https://github.com/aton-of-data/retrieval-eval"
created_at: "2026-12-16T07:02:15Z"
updated_at: "2026-12-16T07:02:15Z"
---

# Notes on: GitHub - aton-of-data/retrieval-eval: Every re-chunk quietly invalidates part of your RAG test suite. retrieval-eval tells you which labels are still true, and repairs the ones it can.

- Source: [[github-aton-of-data-retrieval-eval-every-re-chunk-quietly-invalidates-part-of-your-rag]]
- Link: <https://github.com/aton-of-data/retrieval-eval>

## What it says

retrieval-eval is a standalone, dependency-free evaluation library and CLI (TypeScript and Python, parity by spec) that judges retrieval quality and, more importantly, detects when a golden set has decayed because the corpus or chunking changed underneath it. Labels are stored as chunk IDs, and chunk IDs are an artifact of the chunker, so a re-chunk moves the IDs while the labels stay where they were; the tool derives each chunk's identity from content (sha256 of doc_uri, doc_revision, ordinal, normalized text, chunker fingerprint) instead of position. The drift command classifies every label VALID, RE_ANCHORABLE, MERGED, SPLIT or ORPHANED, with only RE_ANCHORABLE and MERGED auto-repairable via --fix; SPLIT and ORPHANED go to a human because guessing would fabricate ground truth. The example: 312 judgments labeled against recursive/512 now sit against recursive/384, with 188 VALID, 47 RE_ANCHORABLE, 24 MERGED, 34 SPLIT and 19 ORPHANED, 40% invalid, 71 recoverable automatically and 53 needing a human. The tool exits non-zero on decay, refuses averages hiding broken strata (worst-stratum gating), speaks TREC qrels, and flags unsound judgment sets (synthetic labels, mixed fingerprints, thin strata, no positives).

## Claims drawn from this source

- **Labels stored as chunk IDs are artifacts of the chunker and silently decay on re-chunk.** Every re-chunk quietly invalidates part of a RAG test suite; chunk IDs move while labels stay where they were, and nothing errors while metrics keep computing against ground truth that is partly no longer there.
- **Chunk identity must be derived from content, not position.** chunk_id = c1: + sha256(doc_uri, doc_revision, ordinal, normalize(text), chunker_fingerprint)[0..16], 128 bits written as 32 lowercase hex characters, so a label points at text a human read rather than where it used to sit.
- **Drift classifies labels as VALID, RE_ANCHORABLE, MERGED, SPLIT or ORPHANED.** In the worked example, 312 judgments labeled against recursive/512 against recursive/384 yield 188 VALID, 47 RE_ANCHORABLE, 24 MERGED, 34 SPLIT and 19 ORPHANED, so 40% of the judgment set no longer matches the live corpus.
- **Only RE_ANCHORABLE and MERGED labels are auto-repaired; SPLIT and ORPHANED go to a human.** --fix re-anchors the two recoverable classes in place; in the example 71 labels are fixed and 53 still need a human, because guessing at SPLIT or ORPHANED text would fabricate ground truth.
- **Drift exits non-zero on decay and is meant to run in CI before scoring.** A re-chunk cannot ship with a stale suite behind it; drift exits non-zero on decay, exit 0 on pass, exit 1 on a failed gate or decay, exit 2 on bad invocation. In code, an invalid_ratio above 0.1 raises an error that says the golden set has decayed.
- **Metrics are deterministic, carry cutoffs in their names, and resist averages.** precision@k, recall@k, ndcg@k, mrr@k, map@k and hit_rate@k run with no model call, no API key and no per-run cost in milliseconds, and worst-stratum gating refuses to let an overall average hide a broken query class.
- **The judgment format is a strict superset of TREC qrels and can flag unsound sets.** Conversion to and from qrels works with trec_eval, ir_measures, pytrec_eval, BEIR and ir_datasets; warnings fire for all-synthetic labels, mixed corpus fingerprints, thin strata and no positives, and judged metrics carry a confidence interval and an INDETERMINATE verdict rather than a bare mean.
