---
type: "source-note"
title: "Notes on: Let Models Speak Ciphers: Multiagent Debate through Embeddings"
raw: "let-models-speak-ciphers-multiagent-debate-through-embeddings"
url: "https://arxiv.org/html/2310.06272"
created_at: "2026-12-30T09:02:08Z"
updated_at: "2026-12-30T09:02:08Z"
---

# Notes on: Let Models Speak Ciphers: Multiagent Debate through Embeddings

- Source: [[let-models-speak-ciphers-multiagent-debate-through-embeddings]]
- Link: <https://arxiv.org/html/2310.06272>

## What it says

CIPHER replaces natural-language sampling in multiagent debate with a weighted average of token embeddings over the whole vocabulary, so each agent passes its full belief distribution to the next round instead of one confident token. Without any weight changes, it beats natural-language debate by 0.5-5.0% across five reasoning tasks, and it is the raw embedding of the next-token distribution that carries the signal, not the sampled word.

## Claims drawn from this source

- **One confident token discards the belief distribution.** Token sampling compresses the model's belief over the whole vocabulary into a single token, and the most confident token can be wrong; the paper shows a reasoning example where the model picks the wrong token while discarding information in the correct one.
- **CIPHER beats natural-language debate by 0.5-5.0%.** Across five datasets (GSM8K, Arithmetic, MMLU Formal Logic, High School Math, Professional Psychology) and multiple open-source LLMs (LLaMA-65B, LLaMA2-70B, Falcon-40B-Instruct, MPT-30B, WizardMath-70B), CIPHER outperforms the Du et al. natural-language baseline by 0.5-5.0% with no weight modification.
- **Smaller open-source models benefit from debate through CIPHER.** Debate proves beneficial for LLaMA-65B against LLaMA2-70B on Arithmetic, improving LLaMA-65B from 35% to 62.5%, and giving Mistral-scale gains across models on GSM8K.
- **Positional bias is small at similar temperatures, large at dissimilar.** Swapping the order of prior-round responses fed into subsequent rounds changes outcomes negligibly when the two debaters operate at similar temperatures, but produces a significant difference when the debaters are dissimilar.
- **Diverse debaters beat homogeneous ones, both for NLD and CIPHER.** For NLD, optimal performance is often achieved with all temperatures below 1, while CIPHER benefits most when paired with a low-temperature debater and a high-temperature one, and its aggregate answer comes from the lower-temperature debater.
- **CIPHER is deterministic, with zero sampling variance.** Baselines display high variance (0.5-3.0% across datasets) due to token sampling, while CIPHER's deterministic embedding generation ensures consistent outputs.
- **Partial CIPHER recovers most of the gain.** Invoking CIPHER only at positions where the model is uncertain (entropy or max probability above a threshold) tracks full CIPHER closely, while reversed variants that invoke CIPHER at low-uncertainty positions collapse.
- **Majority voting fails open-ended questions in debate.** When divergence in final responses occurs, majority voting may not be suitable for open-ended questions where multiple answers are correct, such as summarization and the game of 24; CIPHER selects the lower-temperature debater's response as the final answer, running inference on only one model in the final round.
