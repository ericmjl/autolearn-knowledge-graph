---
type: "evergreen"
title: "Position bias in debate appears only when debaters differ in temperature"
created_at: "2026-12-30T09:06:01Z"
updated_at: "2026-12-30T09:06:01Z"
inputs: ["notes-on-let-models-speak-ciphers-multiagent-debate-through-embeddings", "multi-agent-debate-separates-ambiguity-from-misinformation-in-rag"]
provenance_urls: ["https://arxiv.org/html/2310.06272", "https://www.alphaxiv.org/abs/2504.13079", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://arxiv.org/abs/2005.11401"]
refutation_status: "untested"
answers_questions: ["Does the RAMDocs gap shrink when the aggregator keeps positions shuffled or does position bias reappear across rounds of debate?"]
---

# Position bias in debate appears only when debaters differ in temperature

Agent synthesis

Feed order in multi-round debate is a second-order lever, not a first-order fix. In [[notes-on-let-models-speak-ciphers-multiagent-debate-through-embeddings|the CIPHER source]], swapping the order in which prior-round responses are fed into later rounds changes the outcome negligibly when both debaters run at similar temperatures, but produces a significant difference when the debaters are dissimilar, and both natural-language debate and the embedding protocol debate better when the panel is more diverse. The panel's temperature spread, not the order of aggregation, decides whether position bias returns.

The mechanism underneath is information retention. A sampled token keeps the whole vocabulary behind one confident token, so the correct token's probability mass can sit in a discarded tail; the weighted average of all tokens' embeddings keeps that mass, and the ablation shows the gains concentrate at high-uncertainty positions. A low-temperature debater complements a high-temperature one, with the low one keeping the final answer interpretable and the high one spreading mass across less-confident tokens. Majority voting is not the aggregator for open-ended questions with multiple correct answers. Alongside this, LLaMA-65B rose from 35% to 62.5% on the Arithmetic dataset when paired in debate with a 70B model.

The same adjudication sits inside [[multi-agent-debate-separates-ambiguity-from-misinformation-in-rag|the RAG debate note]], where the aggregator collates valid answers for ambiguous queries and discards misinformation. In that setting the shuffle strips position bias, but the CIPHER result says the bias only returns when the panel differs in temperature or capability, so the order of aggregation stays a second-order lever on a first-order property. Treat temperature spread as a diagnostic variable, run one feed-order swap as a cheap check, and tie the final answer to the agent whose distribution is interpretable, not to a majority vote.

## Where it comes from

- [[notes-on-let-models-speak-ciphers-multiagent-debate-through-embeddings|Let Models Speak Ciphers: Multiagent Debate through Embeddings]]

## What this builds on

- [[multi-agent-debate-separates-ambiguity-from-misinformation-in-rag|Multi-agent debate separates ambiguity from misinformation in RAG]]
