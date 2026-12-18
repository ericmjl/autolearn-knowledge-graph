---
type: "evergreen"
title: "Stratified search plus proposer-hidden selection tasks keep harness evolution honest"
created_at: "2026-11-22T22:02:33Z"
updated_at: "2026-12-18T22:15:24Z"
inputs: ["notes-on-starharness-evolving-harnesses-with-stratified-search-for-enterprise-environments", "harness-evolution-pays-off-only-with-a-dense-held-out-oracle", "notes-on-starharness-evolving-harnesses-with-stratified-search-for-enterprise-environments-73e504"]
provenance_urls: ["https://arxiv.org/html/2608.24804v1", "https://arxiv.org/html/2607.12227v4", "https://lilianweng.github.io/posts/2026-07-04-harness/", "https://addyo.substack.com/p/agentic-verification", "https://hamel.dev/blog/posts/evals/", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://arxiv.org/html/2607.08124v3", "https://www.alphaxiv.org/abs/2608.24804"]
refutation_status: "untested"
answers_questions: ["How do harness-evolution systems choose the held-in selection set and the held-out verifier, and does the split hold when the eval tasks overlap in distribution?", "Does harness evolution generalize across model families or stay within one backbone's competence range?"]
links: [{"to": "harness-evolution-pays-off-only-with-a-dense-held-out-oracle", "rel": "extends", "why": "A builds on B’s held-out-oracle/post-selection framing by adding a concrete stratified proposer-hidden selection mechanism."}]
---

# Stratified search plus proposer-hidden selection tasks keep harness evolution honest

Agent synthesis

Harness evolution stays trustworthy only when the tasks that steer the search stay hidden from the proposer, and the same accepted patches buy turns and cost down, not just score. The mechanism is the two-gate split from [[notes-on-starharness-evolving-harnesses-with-stratified-search-for-enterprise-environments-73e504|the new StarHarness source]]: the proposer sees a search set of full traces, the selection set reveals only aggregate scores, and the holdout stays sealed.

Accepted patches cluster into three learned specializations, interface repair, environment-convention encoding, and search compression, and they show up in the cost line. ITBench SRE moved from a 40.0% baseline to 75.0%, and EnterpriseOps-Gym cut cost per task by 53%, as fewer interaction turns and tool calls replaced the search path. The gains persist on tasks excluded from evolution and transfer without re-evolution across GPT and Qwen families, which answers the transfer question directly: the harness captures environment principles, not model-specific quirks.

The stratified split in [[notes-on-starharness-evolving-harnesses-with-stratified-search-for-enterprise-environments|the earlier StarHarness source]] is what keeps the lift honest rather than leakage, and the verdict still stays outside the driver, the discipline [[harness-evolution-pays-off-only-with-a-dense-held-out-oracle|the oracle note]] formalizes. Budget the split before the first patch, audit rendered requests, score on turns-per-task and cost per task as well as accuracy, and never put holdout outcomes in the loop.

## Where it comes from

- [[notes-on-starharness-evolving-harnesses-with-stratified-search-for-enterprise-environments|StarHarness: Evolving Harnesses with Stratified Search for Enterprise Environments]]
- [[notes-on-starharness-evolving-harnesses-with-stratified-search-for-enterprise-environments-73e504|StarHarness: Evolving Harnesses with Stratified Search for Enterprise Environments]]

## What this builds on

- [[harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]]

## How it relates

- Extends [[harness-evolution-pays-off-only-with-a-dense-held-out-oracle|Harness evolution adapts on dense execution traces, gated by held-out oracles]]: A builds on B’s held-out-oracle/post-selection framing by adding a concrete stratified proposer-hidden selection mechanism.
