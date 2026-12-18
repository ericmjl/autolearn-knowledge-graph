---
type: "evergreen"
title: "Local contrast closes the gap that provenance signatures leave open"
created_at: "2026-12-18T16:10:33Z"
updated_at: "2026-12-18T16:10:33Z"
inputs: ["notes-on-ragsieve-detecting-knowledge-poisoned-documents-in-rag-without-a-trusted-reference", "provenance-attestation-blocks-forged-retrieval-but-cannot-stop-in-place-insider-edits"]
provenance_urls: ["https://arxiv.org/html/2608.13010", "https://arxiv.org/html/2604.00387v1", "https://arxiv.org/html/2505.11548v1", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["What is the state of the art for detecting in-place document edits in retrieval corpora beyond embedding similarity?"]
---

# Local contrast closes the gap that provenance signatures leave open

Agent synthesis

Provenance attestation records what a document looked like at ingestion; coordinated poison after that point needs a contrast drawn from the document's own neighborhood. [[notes-on-ragsieve-detecting-knowledge-poisoned-documents-in-rag-without-a-trusted-reference|The RAGSieve source]] builds that contrast at two scopes: RSQ contrasts the generation-bound candidates with the lower-ranked tail of the same retrieval, scoring answer-anchor concentration, carrier-payload seams, script integrity, and query alignment; RSG contrasts each document's strongest retained semantic relations with the floor of its own neighborhood, plus a cross-script integrity predicate. Neither mode needs poison labels, a trusted corpus, or training. The numbers show the gap this fills: with five injected documents, a consensus detector reaches 20.4% AUROC, and CamoDocs poison dispersed across benign carriers is detected at 1.4% by clique search while RSG reaches 79.6%. Serial RSG plus RSQ lowers attack success from 67.4% to 16.1% and retains 41.0% unpoisoned-retrieval F1 against 42.1% without filtering. This complements [[provenance-attestation-blocks-forged-retrieval-but-cannot-stop-in-place-insider-edits|the provenance note]]: signatures close the unsigned-ingestion door, while RAGSieve's corpus-time scan covers the in-place edits that keep the signature valid. Keep provenance attestation at ingestion, add a scheduled corpus-time scan, and gate generation on tail-contrast detection.

## Where it comes from

- [[notes-on-ragsieve-detecting-knowledge-poisoned-documents-in-rag-without-a-trusted-reference|RAGSieve: Detecting Knowledge-Poisoned Documents in RAG Without a Trusted Reference]]

## What this builds on

- [[provenance-attestation-blocks-forged-retrieval-but-cannot-stop-in-place-insider-edits|Provenance attestation blocks forged retrieval but cannot stop in-place insider edits]]
