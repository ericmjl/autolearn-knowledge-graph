---
type: "evergreen"
title: "Per-turn conformal error budgets turn stopping into a coverage-guaranteed rule"
created_at: "2026-12-14T18:10:42Z"
updated_at: "2026-12-14T18:10:42Z"
inputs: ["notes-on-adaptive-stopping-for-multi-turn-llm-reasoning", "answer-stability-plus-a-calibrated-margin-stops-wasteful-retrieval-loops", "adaptive-interleaved-retrieval-beats-static-cot-on-context-dependent-discrimination"]
provenance_urls: ["https://arxiv.org/html/2604.01413", "https://arxiv.org/html/2606.13814", "https://arxiv.org/html/2503.03586", "https://arxiv.org/abs/2210.03629", "https://arxiv.org/abs/2005.11401"]
refutation_status: "untested"
answers_questions: ["In the JitVul study, what makes adaptive retrieval beat static CoT on tasks with a stopping signal weaker than the evidence — is there a known general rule for choosing when to interleave versus dump context?"]
---

# Per-turn conformal error budgets turn stopping into a coverage-guaranteed rule

Agent synthesis

Per-turn conformal error budgets turn adaptive stopping into a rule with a coverage guarantee. Adaptive interleaved retrieval works because the model fetches context on demand, yet when to stop stays a heuristic. [[answer-stability-plus-a-calibrated-margin-stops-wasteful-retrieval-loops|The answer-stability evergreen]] proposes a snapshot guard: the current round answer must equal the previous round's answer, and the calibrated logit margin at the answer-commitment token must clear 0.25. [[notes-on-adaptive-stopping-for-multi-turn-llm-reasoning|The MiCP source]] adds a formal threshold on top: the overall 1-alpha error budget is split across turns, turn-specific thresholds are calibrated on a held-out split, low-relevance passages are filtered at every turn, and a "Can't Answer" label is returned when no sampled answer is reliable enough within the budget. The margin guard tells you the loop converged; the conformal budget tells you the prediction still contains the right answer.

The mechanism is that stopping is a sequential decision under one finite budget, not a per-turn guess. Naive per-turn conformal calibration gives no coverage guarantee across possible stopping times and grows combinatorially: three candidate answers over five turns is 3^5 trajectories. MiCP decomposes the budget alpha_t so early turns answer easy questions cheaply, later turns reserve budget for harder questions, and unanswerable questions are not prematurely stopped: they fall through to "Can't Answer". The optimistic relevance score, the maximum over turns per gold passage, calibrates retrieval filtering so the threshold is not inflated by unretrievable passages. On five single-hop and multi-hop QA benchmarks with Gemma-2-9B-IT, Qwen3.5-9B, and GPT-4o-mini, MiCP holds coverage at or above 1-alpha while cutting turns, retrieval cost, and prediction set size, with grid search over the per-turn allocation choosing the stopping policy.

Together with [[adaptive-interleaved-retrieval-beats-static-cot-on-context-dependent-discrimination|the sampled JitVul evergreen]], the pieces point one way: interleaving beats context dumping when discrimination is the point, and the stopping rule is what makes that advantage measurable rather than lucky. Given weak, overconfident models, prefer the coverage-preserving budget over a bare margin guard; strong models still gain when the stopping threshold stays locked rather than re-tuned per cell. Gate the answer on a calibrated per-turn budget, re-fetch only when the budget allows, and abstain rather than guess when coverage cannot be reached.

## Where it comes from

- [[notes-on-adaptive-stopping-for-multi-turn-llm-reasoning|Adaptive Stopping for Multi-Turn LLM Reasoning]]

## What this builds on

- [[answer-stability-plus-a-calibrated-margin-stops-wasteful-retrieval-loops|Answer stability plus a calibrated margin stops wasteful retrieval loops]]
- [[adaptive-interleaved-retrieval-beats-static-cot-on-context-dependent-discrimination|Adaptive interleaved retrieval beats static CoT on context-dependent discrimination]]
