---
type: "source-note"
title: "Notes on: A Mechanistic Study of Automated Failure Attribution in LLM-based Agentic Systems"
raw: "a-mechanistic-study-of-automated-failure-attribution-in-llm-based-agentic-systems"
url: "https://www.alphaxiv.org/abs/2610.28811"
created_at: "2026-12-28T03:02:31Z"
updated_at: "2026-12-28T03:02:31Z"
---

# Notes on: A Mechanistic Study of Automated Failure Attribution in LLM-based Agentic Systems

- Source: [[a-mechanistic-study-of-automated-failure-attribution-in-llm-based-agentic-systems]]
- Link: <https://www.alphaxiv.org/abs/2610.28811>

## What it says

The authors of a 2026 mechanistic study ask whether weak behavioral failure attribution in LLM agent systems reflects a genuine capability gap or a know-but-won't-say gap. They train linear probes on frozen-model activations at each step's final token, find that probes beat prompting baselines on step accuracy, then graft the decodable signal into output via locator and writer attention heads. Evaluate across Who&When's short (Algo, nine steps) and long (Craft, 29 steps) subsets with seven open-weight models; grafting beats direct-prompting baselines on step accuracy but probes remain stronger in many settings, and the paper does not establish the locator-to-writer route is solely responsible.

## Claims drawn from this source

- **Models encode failing-step information they fail to express.** A linear probe trained on frozen-model activations at each step's final token scores whether a step caused the failure; probes beat prompting baselines on step accuracy across the evaluated models, which the authors read as a knows-but-won't-say gap.
- **GRAFTING turns encoded signal into better behavior.** Locator heads vote for the failing step; the vote maps to a step-index token; a scaled direction is added to the selected writer heads' value vectors at the final token, flowing through the usual output projection. Test-time grafting needs no ground-truth label for the current transcript.
- **Step accuracy and agent accuracy measure different things.** Step accuracy is the share of predictions that name the exact failing step; agent accuracy only requires naming the responsible agent, so the two numbers do not necessarily move together despite one agent acting several times.
- **The Who&When benchmark has two subsets.** Algo, automatically generated, averages nine steps; Craft, human-crafted, averages 29 steps. The findings are about two subsets of one benchmark, not agent systems in general.
- **Grafting beats prompting, probes stay stronger.** On Qwen 2.5 0.5B Algo, the best prompting baseline (All-at-Once) reaches 23.81% step accuracy versus 36.51% for the linear probe and 38.10% for grafting; across settings probing remains stronger than grafting, and the authors frame the result as decodable information converted into behavior, not grafting matching the probe.
- **The locator-to-writer route remains a hypothesis.** The paper reports no controls that remove or replace locator or writer heads, so it does not establish the route is solely responsible for the gains; evidence comes from Who&When alone.
