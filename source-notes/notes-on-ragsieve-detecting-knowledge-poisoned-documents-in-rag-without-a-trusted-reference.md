---
type: "source-note"
title: "Notes on: RAGSieve: Detecting Knowledge-Poisoned Documents in RAG Without a Trusted Reference"
raw: "ragsieve-detecting-knowledge-poisoned-documents-in-rag-without-a-trusted-reference"
url: "https://arxiv.org/html/2608.13010"
created_at: "2026-12-18T16:03:32Z"
updated_at: "2026-12-18T16:03:32Z"
---

# Notes on: RAGSieve: Detecting Knowledge-Poisoned Documents in RAG Without a Trusted Reference

- Source: [[ragsieve-detecting-knowledge-poisoned-documents-in-rag-without-a-trusted-reference]]
- Link: <https://arxiv.org/html/2608.13010>

## What it says

RAGSieve detects poisoned documents in RAG without a trusted reference or poison labels, by comparing each suspect with its own local background. At query time it compares the generation-bound candidates with the lower-ranked tail of the same retrieval; at corpus time it compares each document's strongest semantic relations with the floor of its own neighborhood. It reports strong detection across three QA datasets, three retrievers, and six poisoning constructions, and the two modes compose into a single serial filter.

## Claims drawn from this source

- **RAGSieve is training-free and needs no poison labels or trusted corpus.** RAGSieve constructs a reference matched to each detection scope: query-local contrast for the generation candidates, corpus-local contrast for stored documents, neither needing poison labels, a trusted corpus, or training.
- **RSQ reaches 95.2% AUROC and 82.2% poison detection at a 5% clean-removal budget.** Across three QA datasets, three dense retrievers, and six poisoning constructions, RSQ detects 82.2% of poison at 5% clean-removal budget against 52.5% for the strongest query-time baseline GMTP, with 95.2% macro AUROC versus 81.1%.
- **RSQ removes 73.9% of poison at the QA operating point while discarding only 2.2% of clean documents.** At the operational QA decision point, RSQ removes 73.9% of poison while discarding only 2.2% of clean documents, whereas GMTP removes 69.5% and 22.3%, respectively.
- **RSG reaches 93.3% AUROC and 79.8% budgeted detection, and is strongest on camouflaged injections.** CleanBase obtains 79.4% macro AUROC and 37.6% budgeted detection against RSG's 93.3% and 79.8%; on CamoDocs, CleanBase obtains 37.5% AUROC and 1.4% budgeted detection against RSG's 89.0% and 79.6%.
- **Consensus-based references degrade under coordinated injection.** With five injected documents, RAGSentinel reaches only 20.4% AUROC because the coordinated documents can occupy half its top-10 input and let the repeated poisoned stance influence its consensus reference.
- **Serial RSG plus RSQ lowers attack success from 67.4% to 16.1%.** Joint deployment (RSG excludes flagged documents before retrieval, then RSQ scores the surviving top five) lowers attack success rate to 16.1%, compared with 26.1% for CleanBase plus GMTP, while retaining unpoisoned-retrieval F1 at 41.0% versus 42.1% without filtering.
- **The answer-anchor term is the largest single contributor to RSQ.** Removing the answer-anchor term costs 26.3 points of deployed poison removal and 18.2 points of budgeted detection; surprisal accounts for 17.5 points of deployed removal, and script integrity sharpens the decision boundary rather than the ranking.
- **Knowledge the attacker controls is only partially exposed by corpus-level clique search.** CleanBase's clique search detects 44.6% of PR-B poison but only 1.4% of CamoDocs poison dispersed across benign carriers.
