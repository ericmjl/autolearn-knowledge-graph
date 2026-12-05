---
type: "source-note"
title: "Notes on: Semantic Chameleon: Corpus-Dependent Poisoning Attacks and Defenses in RAG Systems"
raw: "semantic-chameleon-corpus-dependent-poisoning-attacks-and-defenses-in-rag-systems"
url: "https://arxiv.org/html/2603.18034v1"
created_at: "2026-12-02T18:01:42Z"
updated_at: "2026-12-02T18:01:42Z"
created: "2026-12-02T18:01:42Z"
date: "2026-12-02"
---
- Archived full text: [[semantic-chameleon-corpus-dependent-poisoning-attacks-and-defenses-in-rag-systems|Full archived text, with credits]]
- Link: <https://arxiv.org/html/2603.18034v1>

## What it says

The paper evaluates gradient-guided dual-document (sleeper-trigger) poisoning attacks against RAG systems and finds that retrieval architecture is a first-line defense: a simple BM25 + vector hybrid retriever cut gradient-only attack success from 38.0% to 0% across all 50 attacks on Security Stack Exchange, while joint sparse + dense optimization partially circumvented hybrid retrieval (20-44% success). Attack success varies dramatically by model (46.7% GPT-5.3 to 93.3% Llama 4) and by corpus (technical corpora absorb attack vocabulary enabling stealth but complicating detection; general corpora expose attacks via vocabulary anomaly). QPD behavioral monitoring is the most robust detection signal (3.7x corpus gap vs 13-62x for static methods), and the paper recommends hybrid retrieval at alpha <= 0.5, supplemented by QPD monitoring and model-level safety evaluation.

## Claims drawn from this source

- **Hybrid BM25 + vector retrieval neutralizes gradient-guided poisoning.** All 50 gradient-optimized attacks against hybrid retrieval (alpha = 0.3-0.7) achieved 0% co-retrieval, down from 38.0% on pure vector retrieval; even at alpha = 0.7 (70% vector, 30% BM25) the BM25 component neutralized all attacks.
- **Adaptive keyword injection cannot circumvent hybrid retrieval.** All 25 keyword injection configurations (1%, 3%, 5%, 10%, 15% density x strategy) achieved 0% co-retrieval; keyword injection destroys stealth and produces a strong QPD signal.
- **Joint sparse + dense optimization partially circumvents hybrid retrieval.** Jointly optimizing for both vector similarity and BM25 keyword overlap achieves 100% co-retrieval but only 20-44% overall success because benign-query retrieval rises to 0.39-0.54, breaking the stealth requirement.
- **Model-level safety training varies dramatically in resilience.** Attack success ranges from 46.7% (GPT-5.3) to 93.3% (Llama 4) across five models; Claude Sonnet 4.6 shows only 6.7% safety violations and 5.7% payload leakage, while even GPT-5.3 succumbs to 47% of attacks.
- **Corpus composition drives attack and detection dynamics.** Security Stack Exchange (technical) enables 66.7% stealth but only 11.1% overall success (low co-retrieval), while FEVER Wikipedia (general) achieves 100% co-retrieval but 0% stealth and perfect detection; detection difficulty varies 13-62x between corpora.
- **QPD behavioral monitoring is the most robust detection signal.** Query pattern differential (sensitive vs benign query retrieval asymmetry) shows the smallest corpus gap (3.7x) vs 13-62x for static methods; at 0.01% FPR it generates under 10 alerts/day on both corpora.
- **Attacks do not transfer across corpora.** Naive attacks optimized for general security corpora achieved 0% retrieval on a 156,777-document network security vendor corpus, while adaptive attacks using the target embedding model achieved 100% retrieval with #1-2 ranking.

## Entities mentioned

- [[Entities/Concept/static-methods|static methods]] (Concept)
- [[Entities/Method/gradient-guided-dual-document-poisoning-attacks|gradient-guided dual-document (sleeper-trigger) poisoning attacks]] (Method)
- [[Entities/Method/naive-attacks|Naive attacks]] (Method)
- [[Entities/Method/pure-vector-retrieval|pure vector retrieval]] (Method)
- [[Entities/Method/query-pattern-differential|Query pattern differential]] (Method)
- [[Entities/Tool/gpt-5.3|GPT-5.3]] (Tool)
- [[Entities/Dataset/fever-wikipedia|FEVER Wikipedia]] (Dataset)
- [[Entities/Dataset/network-security-vendor-corpus|network security vendor corpus]] (Dataset)
- [[Entities/Dataset/security-stack-exchange|Security Stack Exchange]] (Dataset)
- [[Entities/Metric/attack-success|attack success]] (Metric)
- [[Entities/Paper/semantic-chameleon|Semantic Chameleon]] (Paper)
