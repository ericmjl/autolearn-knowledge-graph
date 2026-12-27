---
type: "evergreen"
title: "Self-preference disappears once selection quality and judge severity are controlled"
created_at: "2026-12-27T19:13:32Z"
updated_at: "2026-12-27T19:13:32Z"
inputs: ["notes-on-self-and-other-labels-induce-bidirectional-bias-in-llm-judges-e05107", "blind-panels-hide-names-not-self-preference-bias"]
provenance_urls: ["https://arxiv.org/html/2608.18091", "https://www.startrise.io/blog/llm-judge-bias/", "https://mlflow.org/articles/integrating-evaluation-into-ai-workflows-2026-guide/", "https://arxiv.org/html/2511.21140", "https://aclanthology.org/2026.findings-emnlp.1571/", "https://aws.amazon.com/blogs/machine-learning/detect-hallucinations-for-rag-based-systems/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["What measurement protocol detects self-preference bias in a blind judging panel?"]
---

# Self-preference disappears once selection quality and judge severity are controlled

Agent synthesis

Self-preference disappears once selection quality and judge severity are controlled: raw self-other gaps in blind panels are mostly measurement artifacts, not genuine judge favoritism.

In [[notes-on-self-and-other-labels-induce-bidirectional-bias-in-llm-judges-e05107|the new source note]], Chae et al. used a narrative-selection instrument: ten judges scored constraint sets drawn from a shared pool of 200, stripped of stylistic fingerprint while retaining a recoverable model-specific signature, with a k-NN source classifier reaching 0.507 accuracy against a null mean of 0.095 (p<.001). Raw self-other gaps split both directions (Kimi K2.6, GPT-5.5 and Claude Opus 4.7 rated their own selections higher; Grok 4.3 and Qwen3.6-35B-A3B lower). Once the two low-discrimination judges (Llama 4 Maverick and Mistral Large 3) were excluded, all significant self-preference disappeared, leaving only a small negative Originality effect, and a random-slope refit on all ten judges found no significant effect on any dimension, with between-judge variability at tau = 0.41-0.63.

The authorship label operates independently of content. Under matched quality, self-labels inflated scores over other-labels by 0.29-0.57 across all four dimensions without exception, and the actual-source effect never reached significance (4.92 and 4.91 average under self-labels; 4.50 and 4.48 under other-labels, regardless of who wrote them). Six judges showed the dominant symmetric pattern of inflating self-labels and deflating other-labels; three showed one-sided variants; Llama 4 Maverick deflated under both. In a 90-proposal replication on style-normalized text, the same attribution shift appeared, rising Overall, Novelty and Excitement while decreasing Feasibility, with direction varying by dimension.

Holding the names hidden does not hold the confound fixed. [[blind-panels-hide-names-not-self-preference-bias|The blind-panels note]] argues that blinding hides authorship names while the familiarity signal survives inside the scores, so leniency must be subtracted before reading self-bias. [[notes-on-self-and-other-labels-induce-bidirectional-bias-in-llm-judges-e05107|The new source]] adds the missing layer: even with the names hidden, apparent self-preference is a confound of selection quality and judge severity, not a fact about the judge. Blinding keeps the label out of the prompt; the selection instrument keeps the confound out of the measurement. Run both before trusting a blind panel, and treat the authorship label as a separate channel to measure (see: [[blind-panels-hide-names-not-self-preference-bias|blinding hides names, not self-preference]]).

## Where it comes from

- [[notes-on-self-and-other-labels-induce-bidirectional-bias-in-llm-judges-e05107|Self- and Other-Labels Induce Bidirectional Bias in LLM Judges]]

## What this builds on

- [[blind-panels-hide-names-not-self-preference-bias|Blind panels hide names, not self-preference bias]]
