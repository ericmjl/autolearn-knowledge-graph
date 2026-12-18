---
type: "source-note"
title: "Notes on: StarHarness: Evolving Harnesses with Stratified Search for Enterprise Environments"
raw: "starharness-evolving-harnesses-with-stratified-search-for-enterprise-environments-73e504"
url: "https://www.alphaxiv.org/abs/2608.24804"
created_at: "2026-12-18T22:02:20Z"
updated_at: "2026-12-18T22:02:20Z"
---

# Notes on: StarHarness: Evolving Harnesses with Stratified Search for Enterprise Environments

- Source: [[starharness-evolving-harnesses-with-stratified-search-for-enterprise-environments-73e504]]
- Link: <https://www.alphaxiv.org/abs/2608.24804>

## What it says

StarHarness evolves the external scaffold around a frozen LLM rather than the model itself, partitioning tasks into proposer-visible search, aggregate-score-only selection, and sealed holdout sets. Across ITBench SRE, EnterpriseOps-Gym ITSM, and AutomationBench Finance, it improves full-benchmark performance by 20-35 points over the default harness after 4-12 accepted changes per environment, and the evolved harness transfers without re-evolution to other models, including cross-family Qwen and GPT models.

## Claims drawn from this source

- **Evolution target is the scaffold, not the weights.** The harness includes prompt definitions, tool interfaces, argument preprocessing logic, and agent-loop configurations; the model remains static while an outer-loop proposer writes git-diff patches to the harness.
- **Three-set partitioning with stratified sampling.** Tasks split into a search set fully visible to the proposer, a selection set with contents and traces hidden (aggregate scores only), and a holdout set sealed until final evaluation; stratified sampling groups tasks by baseline failure modes (wrong_tool, context_loss), initial scores, and verifier pass rates.
- **20-35 point gains after 4-12 accepted changes.** On ITBench SRE the evolved Stirrup harness reaches 75.0% task score vs a 40.0% baseline, with comparable gains on EnterpriseOps-Gym and AutomationBench.
- **Gains persist on excluded and cross-family models.** Harnesses evolved on one model (e.g. GPT-5.4) improve Qwen3.6-27B and GPT-5.5 with comparable gains, and the gains persist on tasks excluded from evolution.
- **Three learned specializations.** Accepted patches cluster into interface repair (structured row-level operations instead of raw cell edits), environment-convention encoding (e.g. a field updated whenever another changes), and search compression (deterministic ranking of candidate root causes before the model sees evidence).
- **Efficiency gains.** Repairing interfaces and encoding conventions reduced interaction turns and tool calls; in EnterpriseOps-Gym, cost per task dropped 53%.
