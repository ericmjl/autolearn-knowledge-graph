---
type: "source-note"
title: "Notes on: Hallucination Detection: NLI, Self-Consistency"
raw: "hallucination-detection-nli-self-consistency"
url: "https://mbrenndoerfer.com/writing/hallucination-detection"
created_at: "2026-12-13T06:07:09Z"
updated_at: "2026-12-13T06:07:09Z"
---

# Notes on: Hallucination Detection: NLI, Self-Consistency

- Source: [[hallucination-detection-nli-self-consistency]]
- Link: <https://mbrenndoerfer.com/writing/hallucination-detection>

## What it says

The Brenndoerfer source maps four families of hallucination detection and their failure modes: entailment-based scoring with SummaC-style sentence-max aggregation, knowledge base verification with FActScore-style retrieval hybrid, self-consistency checks via SelfCheckGPT's independent sampling, and learned detectors (FactCC, MiniCheck, TRUE) plus LLM-as-judge. Its through-line is the reference problem: every method needs some ground truth or trusted reference, and when none exists, automated detection is insufficient and human review remains necessary. It quantifies uncertainty-driven detection as 11x generation cost at k=10 samples and ~50 to 100x cost for FActScore against entailment-only scoring, and records that FActScore values of 0.3 to 0.6 on biographical text mean 40 to 70 percent of factual claims go unverified.

## Claims drawn from this source

- **Entailment detection frames hallucination as NLI.** The premise is the source document or retrieved context, the hypothesis is a generated claim, and the model outputs entailment, neutral, and contradiction probabilities (score is the entailment probability).
- **SummaC scores sentence-max then averages.** Each generated sentence is scored against each source sentence and takes the max entailment score, then the document score is the mean of row scores, avoiding context-dilution and letting a claim be supported by one specific section.
- **Knowledge base verification checks open-domain claims.** Atomic claims are extracted as subject-predicate-object triples, entities linked to canonical identifiers, and verified against structured databases like Wikidata; FActScore instead retrieves Wikipedia passages and scores each atomic fact with NLI, covering claims without structured KB entries.
- **Knowledge base verification has coverage and temporal gaps.** Wikidata holds roughly 100 million triples and tracks the world as of last update, so claims about niche entities, recent events, or specialized domains often return no match; treating unverifiable claims as hallucinations inflates the false positive rate.
- **Self-consistency checks need no external reference.** SelfCheckGPT samples n independent passages and scores how often each claim is contradicted across samples (NLI, BERTScore, or n-gram overlap); at k=10 samples this is an 11x increase in generation cost, and it cannot detect confidently encoded systematic false beliefs, which sample consistently.
- **Learned detectors beat generic NLI for in-distribution errors.** FactCC trains a BERT classifier on synthetic perturbations (entity swap, pronoun swap, number perturbation, noise injection); MiniCheck fine-tunes a small model competitive with GPT-4 at roughly two orders of magnitude lower inference cost; TRUE trains one model across summarization, dialogue, QA, and fact verification for generalization.
- **Zero-reference detection is nearly impossible.** When no reference exists and the model generates novel content, detection becomes nearly impossible without full external verification; for truly open-domain generation, automated detection is insufficient and human review remains necessary for high-stakes content.
- **Production systems pair cheap checks with expensive audits.** A common engineering solution runs lightweight detection (n-gram consistency or a small NLI model) at inference time for every response and reserves expensive methods (FActScore, full KB verification) for periodic audits and offline quality measurement.
