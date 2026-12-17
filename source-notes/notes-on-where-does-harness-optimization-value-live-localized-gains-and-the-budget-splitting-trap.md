---
type: "source-note"
title: "Notes on: Where Does Harness-Optimization Value Live? Localized Gains and the Budget-Splitting Trap in Self-Evolving LLM Agents"
raw: "where-does-harness-optimization-value-live-localized-gains-and-the-budget-splitting-trap"
url: "https://arxiv.org/html/2609.02889"
created_at: "2026-12-17T15:03:59Z"
updated_at: "2026-12-17T15:03:59Z"
---

# Notes on: Where Does Harness-Optimization Value Live? Localized Gains and the Budget-Splitting Trap in Self-Evolving LLM Agents

- Source: [[where-does-harness-optimization-value-live-localized-gains-and-the-budget-splitting-trap]]
- Link: <https://arxiv.org/html/2609.02889>

## What it says

The authors decompose an agent harness into four named slots and evolve them with coordinate ascent under an iso-budget, paired with a leave-one-in/leave-one-out credit-assignment protocol, to answer where harness-optimization value lives. On ALFWorld with a frozen 7B backbone, the structured method ties both baselines (0.657 vs 0.642 for stock and flat-string evolution, McNemar p=0.617 and p=0.480, ns), but the loi map shows the entire gain lives in the reflection/control slot (+0.119, p=0.0046) while role, strategy and format stay null. The structured method ties because it is strongly sub-additive: the full gain is +0.015 against a sum of loi gains of +0.164, because splitting 64 rollouts four ways leaves 16 per slot, at or below the optimizer's accept-and-rescore floor, so every slot froze empty. Concentrating the budget on the control slot recovers the gain (0.761 at half the budget, 0.724 at full). The phenomenon is task-contingent: WebShop stays null even with a concentrated control budget, because its purchasing task shows no recurrent, verbalizable control failure mode. The value that survives is environment-grounded self-correction, not reward exploitation.

## Claims drawn from this source

- **Harness-optimization value localizes to one slot.** On ALFWorld with a frozen 7B backbone, evolving only the reflection/control slot lifts held-out success by +0.119 (p=0.0046; 22 vs 6 discordant) while role (+0.030), strategy (+0.007) and format (+0.007) are individually null (ns).
- **The structured method ties both baselines.** HarnessEvo-full reaches 0.657 held-out success versus 0.642 for stock and 0.642 for flat-string evolution on ALFWorld; McNemar p=0.617 and p=0.480, both non-significant.
- **Uniform budget-splitting falls below the optimizer's accept-and-rescore floor.** An accept-bearing iteration costs about 2x minibatch plus full-validation rescore, about 16 rollouts at B64, so splitting 64 rollouts across four slots leaves 16 per slot; at 16/slot all four slots froze at the empty seed and the harness was byte-identical to stock.
- **The structured method is strongly sub-additive.** The full-harness gain is only +0.015 over stock, while the sum of the four loi gains is +0.164, roughly an order of magnitude larger.
- **Concentrating the budget on the control slot recovers the gain.** A control-only loi at half the split's budget (32 rollouts) reaches 0.761, +0.119 over stock, p=0.0046; an all-to-control run at the full budget reaches 0.724, +0.082, borderline (p=0.0725).
- **The phenomenon is task-contingent, not budget starvation.** On WebShop, every slot froze empty and a targeted all-to-control run stayed null (0.535 vs 0.518 stock, p=0.36, ns), because dense attribute-match reward does not exhibit recurrent, verbalizable control failures.
- **Control-rule gains concentrate in premature-stop and closed-receptacle task types.** At B=32, look_at_obj_in_light gains +0.444 and clean_then_place +0.226, while cool_then_place (-0.048) and pick_two_obj_and_place (-0.059) slightly hurt.
- **The surviving value is environment-grounded self-correction, not reward exploitation.** The control rule fixes real recurrent control errors (repeated dead-end actions, closed receptacles, premature stopping) that generalize across held-out task types, and the optimizer abstains rather than fill any slot when no general rule exists.
