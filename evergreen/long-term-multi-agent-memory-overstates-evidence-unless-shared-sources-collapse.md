---
type: "evergreen"
title: "Long-term multi-agent memory overstates evidence unless shared sources collapse"
created_at: "2026-12-18T17:11:20Z"
updated_at: "2026-12-18T17:11:20Z"
inputs: ["notes-on-beyond-memory-majority-latent-source-reasoning-for-multi-agent-memory-arbitration", "independent-evidence-not-agent-count-sets-the-multi-agent-ceiling"]
provenance_urls: ["https://arxiv.org/html/2608.19701", "https://huggingface.co/papers/2606.02646", "https://www.splunk.com/en_us/blog/artificial-intelligence/multi-agent-system-failures.html", "https://blog.langchain.dev/langgraph-multi-agent-workflows/", "https://en.wikipedia.org/wiki/Multi-agent_system"]
refutation_status: "untested"
answers_questions: ["Does the (c, beta) effective-evidence law fitted on small pilots (N <= 5) still predict the N = 30 ceiling in long-horizon multi-agent workflows where agents accumulate context over many turns?"]
---

# Long-term multi-agent memory overstates evidence unless shared sources collapse

Agent synthesis

In a long-term multi-agent system, the number of retrieved memories is not the number of independent evidence sources, and a false majority forms when correlated entries are counted as independent votes. In [[notes-on-beyond-memory-majority-latent-source-reasoning-for-multi-agent-memory-arbitration|the CAMA source]], retrieved memories are mapped onto query-conditioned latent evidence slots, a neuro-symbolic assignment module blends provenance priors with a set encoder into soft assignments, and a Hill diversity measure (alpha = 2) over slot presence turns the entries into an effective evidence number N_eff. Arbitration aggregates hypothesis support per slot with a reliability weight, so a source with many descendants does not gain extra influence; a learned recovery policy then traces provenance parents or issues alternative queries under a budget to recover evidence the initial retrieval missed. On MemoryAgentBench, LongMemEval, and LoCoMo with DeepSeek-V4-Flash and Qwen3.6-27B, CAMA beats Vanilla RAG, majority voting, Mem0, HippoRAG, MAD, and MADAM-RAG, improving Correct Minority Recovery and lowering Replication Sensitivity.

The same collapse happens at the agent level. [[independent-evidence-not-agent-count-sets-the-multi-agent-ceiling|The independent-evidence note]] reports that 30 debating agents produce no answer diversity beyond one agent on MMLU-Hard, and that a pilot with N at most 5 fits the pair (c, beta) that predicts the N = 30 ceiling. Agents and memories both accumulate correlated outputs: a roster's agreement correlates because agents share a prior, and a memory stack's support correlates because entries share a source. Counting outputs overstates evidence in both cases; the effective factor count is the instrument in both cases.

This adds a bridge neither note builds alone: the small-pilot (c, beta) fit is the agent-level analogue of N_eff, and the two share one diagnostic, namely whether adding more outputs buys more independent evidence. A pilot that fits the ceiling for a task family needs the same effective-evidence check as a memory stack before its prediction holds; when memories accumulate across many turns, similarity retrieval over-selects correlated entries, so the evidence that would resolve a false majority is exactly what the initial slice lacks. Track N_eff alongside headline accuracy, gate the arbitration on it, and stop adding outputs, agents or memories, when N_eff flattens rather than when the stack is full.

## Where it comes from

- [[notes-on-beyond-memory-majority-latent-source-reasoning-for-multi-agent-memory-arbitration|Beyond Memory Majority: Latent-Source Reasoning for Multi-Agent Memory Arbitration]]

## What this builds on

- [[independent-evidence-not-agent-count-sets-the-multi-agent-ceiling|Independent evidence, not agent count, sets the multi-agent ceiling]]
