---
type: "source-note"
title: "Notes on: Self- and Other-Labels Induce Bidirectional Bias in LLM Judges"
raw: "self-and-other-labels-induce-bidirectional-bias-in-llm-judges-e05107"
url: "https://arxiv.org/html/2608.18091"
created_at: "2026-12-27T19:02:15Z"
updated_at: "2026-12-27T19:02:15Z"
---

# Notes on: Self- and Other-Labels Induce Bidirectional Bias in LLM Judges

- Source: [[self-and-other-labels-induce-bidirectional-bias-in-llm-judges-e05107]]
- Link: <https://arxiv.org/html/2608.18091>

## What it says

Ten LLM judges score sets of narrative constraints selected from a shared pool of 200, a task with no stylistic fingerprint but a recoverable model-specific signature. Under blind evaluation, the apparent self-preference largely disappears once selection quality and judge severity are controlled, and under labeled conditions self- and other-labels alone shift scores bidirectionally regardless of the selection's actual source.

## Claims drawn from this source

- **Narrative selection is a controlled instrument for judge behavior.** The task eliminates stylistic confounds by design: selections carry a statistically recoverable model-specific signature (k-NN classifier accuracy 0.507 vs. null mean 0.095, p<.001) while eliminating surface cues.
- **Raw self-other gaps reverse once confounds are controlled.** Before exclusion, beta_S is significantly positive on the average score and on Dimensionality, Coherence, and Tellability, with a small negative Originality effect. After excluding the two low-discrimination judges (Llama 4 Maverick and Mistral Large 3), all positive effects disappear; only the negative Originality effect remains.
- **Self-preference is not a shared bias across judges.** A random-slope refit on all ten judges finds no significant self-preference on any dimension, with substantial between-judge variability (tau = 0.41-0.63).
- **Self-labels alone inflate scores over other-labels.** In Experiment 2, self-labels elevate scores over other-labels by 0.29-0.57 across all four dimensions without exception, even for identical targets.
- **The label, not the content, drives the shift.** Across actual sources at the same label, scores are near-identical (4.92 vs. 4.91 average under self-labels; 4.50 vs. 4.48 under other-labels), and the actual-source effect and label-by-actual interaction are not significant on any dimension.
- **The bias is bidirectional and judge-specific.** All ten judges rate self-labels above other-labels; six show the dominant symmetric pattern (inflating self-labels and deflating other-labels), and three show one-sided variants (Claude Opus 4.7 and DeepSeek-V4-Pro inflate self-labels only; GPT-5.5 shows other-penalty). Llama 4 Maverick deflates under both labels.
- **Label-induced bias extends to generated text.** In a replication on 90 style-normalized research proposals, label attribution significantly shifted evaluations of identical proposals, increasing Overall, Novelty, and Excitement while decreasing Feasibility, with direction varying by dimension.
- **Uncontrolled self-preference is overstated.** The raw self-other gaps in the data were attributable to selection quality and judge severity rather than genuine self-preference, so future measurement should identify and control for such confounds.
