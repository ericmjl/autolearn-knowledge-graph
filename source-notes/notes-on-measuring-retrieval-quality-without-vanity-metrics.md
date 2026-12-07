---
type: "source-note"
title: "Notes on: Measuring Retrieval Quality Without Vanity Metrics"
raw: "measuring-retrieval-quality-without-vanity-metrics"
url: "https://berktugberke.com/blogs/measuring-retrieval-quality-without-vanity-metrics"
created_at: "2026-12-07T13:01:57Z"
updated_at: "2026-12-07T13:01:57Z"
---

# Notes on: Measuring Retrieval Quality Without Vanity Metrics

- Source: [[measuring-retrieval-quality-without-vanity-metrics]]
- Link: <https://berktugberke.com/blogs/measuring-retrieval-quality-without-vanity-metrics>

## What it says

Berktug Berke Ates argues that retrieval quality should be measured against product promises with labeled datasets and abstention handling, not against cosine similarity. The piece covers offline recall and abstention gates, slice reporting, and online outcome metrics, plus the discipline of re-checking abstention thresholds as the corpus grows.

## Claims drawn from this source

- **Similarity is not usefulness.** Cosine similarity tells you the index retrieved something nearby in vector space; it does not tell whether the chunk contains the fact needed to finish the user job, whether citations are faithful, or whether the system should have retrieved nothing at all.
- **Evaluation sets must be built to fail.** Label query sets with expected document IDs, required citation spans, or answer properties, including adversarial cases: synonyms, outdated entity names, partial identifiers, multilingual phrasing, typos, and questions whose correct behavior is abstention.
- **Abstention thresholds move as the corpus grows.** Systems that abstained correctly on a small index may over-retrieve after bulk imports; thresholds must be re-evaluated when corpus size grows.
- **Recall and abstention gate releases, similarity does not.** Gate merges on regression against a frozen baseline for high-risk slices first; prefer task-conditioned recall on labeled intents over average similarity when stakeholders want one number.
- **Online metrics must connect to outcomes.** Instrument whether users complete the job after an AI answer: form submission, ticket deflection, checkout continuation, or explicit this-helped tied to the same session, tracked alongside regenerate rate and fallback to search.
- **Retrieval and generation regressions are triaged separately.** Replay harnesses freeze generation and swap retrieval configs, and retrieval traces (doc IDs, ACL filters, reranker drops) make it possible to fix the index instead of the prompt when retrieval missed the doc.
