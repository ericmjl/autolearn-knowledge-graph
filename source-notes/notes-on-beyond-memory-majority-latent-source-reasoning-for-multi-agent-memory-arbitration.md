---
type: "source-note"
title: "Notes on: Beyond Memory Majority: Latent-Source Reasoning for Multi-Agent Memory Arbitration"
raw: "beyond-memory-majority-latent-source-reasoning-for-multi-agent-memory-arbitration"
url: "https://arxiv.org/html/2608.19701"
created_at: "2026-12-18T17:03:11Z"
updated_at: "2026-12-18T17:03:11Z"
---

# Notes on: Beyond Memory Majority: Latent-Source Reasoning for Multi-Agent Memory Arbitration

- Source: [[beyond-memory-majority-latent-source-reasoning-for-multi-agent-memory-arbitration]]
- Link: <https://arxiv.org/html/2608.19701>

## What it says

The authors identify Memory Correlation Bias in long-term multi-agent systems, where memories written by different agents often trace back to the same upstream source or shared bias, so treating retrieved memories as independent evidence counts one factor many times and creates a false majority. Their CAMA framework maps retrieved memories onto query-conditioned latent evidence slots with a neuro-symbolic assignment module that blends provenance priors with a set encoder, then estimates the effective number of independent evidence sources with a Hill diversity measure rather than raw entry count. Arbitration aggregates hypothesis support per evidence factor with a reliability weight, and a sequential recovery policy expands retrieval with alternative queries or traces provenance parents to recover missing independent evidence under a budget before stopping. Experiments on MemoryAgentBench, LongMemEval, and LoCoMo with DeepSeek-V4-Flash and Qwen3.6-27B show CAMA beats Vanilla RAG, majority voting, Mem0, HippoRAG, MAD, and MADAM-RAG, with larger gains on correlation-aware metrics (CMR, RS, IEG, ERR) than on plain accuracy.

## Claims drawn from this source

- **Memory Correlation Bias is a distinct failure mode of long-term multi-agent memory systems.** Memories written by different agents may originate from the same upstream source or inherit shared biases, causing a single evidential factor to be represented by multiple entries and repeatedly counted; once a false majority determines the outcome, the error is written back into shared memory and amplifies.
- **Redundancy is query-specific and cannot be captured by static attributes.** Memories from the same source may provide complementary evidence for one query while reinforcing the same factor for another, so dependency cannot be modeled by agent identity, semantic similarity, or provenance alone.
- **CAMA decouples memories through query-conditioned latent evidence slots.** A set-based self-attention encoder jointly models the query, memory interactions, and provenance structure into soft memory-to-slot assignments, with provenance injected as a symbolic prior rather than a hard dependency label.
- **Effective independent evidence is estimated with a Hill diversity measure over slot presence, not raw memory counts.** Slot presence uses the strongest assignment per slot, normalized into a relative mass, and the Hill measure with alpha = 2 turns it into the effective evidence number N_eff.
- **Arbitration aggregates support per evidence factor with a reliability weight.** Candidate-conditioned scoring gives per-memory support, aggregated within slots and weighted by a learned reliability factor, so a source with more memory descendants does not gain extra influence.
- **A learned recovery policy actively expands the retrieval space or traces provenance parents.** The policy selects Expand (reformulated queries to retrieve complementary evidence), Trace (following recorded derivation edges), or Stop, guided by N_eff >= tau_N and low posterior entropy, with terminal reward minus memory-access costs.
- **CAMA outperforms retrieval baselines and multi-agent aggregation methods with fewer LLM calls.** Across three benchmarks and two backbones, CAMA beats Vanilla RAG, Majority Voting, Mem0, HippoRAG, MAD, and MADAM-RAG, with ablations showing evidence decoupling and recovery each independently matter, and better accuracy gain per token than multi-agent approaches.
