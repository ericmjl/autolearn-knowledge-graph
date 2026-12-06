---
type: "source-note"
title: "Notes on: Detection Is Not Early Warning: Evaluating Token-Level Alarms on Language Model Failures"
raw: "detection-is-not-early-warning-evaluating-token-level-alarms-on-language-model-failures"
url: "https://hub.valency.io/works/W_uja6fz5f_v1"
created_at: "2026-12-06T02:04:47Z"
updated_at: "2026-12-06T02:04:47Z"
created: "2026-12-06T02:04:47Z"
date: "2026-12-06"
---
- Archived full text: [[detection-is-not-early-warning-evaluating-token-level-alarms-on-language-model-failures|Full archived text, with credits]]
- Link: <https://hub.valency.io/works/W_uja6fz5f_v1>

## What it says

This paper asks how a monitor that reads the model during generation should be evaluated, with repetitive degeneration as the case study. Many failures begin at a specific token, the onset, and a monitor can classify the finished response, detect the failure once it is under way, or warn before it begins; only the early-warning tier leaves time to stop, steer, or resample. Response-level metrics like AUROC and best accuracy saturate on this failure, because they score a response by its highest token score wherever it lies. The paper proposes PREWARN, a protocol that fixes each monitor's threshold on validation data at an error rate the deployment will use, then scores its alarms relative to the annotated onset across all three tasks. Frozen linear probes on activations warn before the onset on most loops of two open models, Apertus and Llama, while on Mistral they fire mostly after the onset. Low-rank adapters more than double warning coverage, mostly with flags long before the onset, but only slightly raise the early-warning rate, and no untrained baseline warns much more often than random alarms.

## Claims drawn from this source

- **Failures begin at an onset token; only early warning leaves time to intervene.** Many failures of language models begin at a specific token, the onset. A monitor that classifies the finished response, detects the failure once under way, or warns before it begins are three tasks, and only the warning tier leaves time to stop, steer or resample the generation.
- **Response-level metrics saturate on repetitive degeneration.** Only a few percent of responses degenerate, so a monitor that never alarms is highly accurate, and since every degenerate response runs to the token limit, a rule that only checks length reaches almost perfect AUROC, though it fires only once the budget is spent and can never warn.
- **AUROC ranking can select a probe that warns materially less.** Probes that AUROC ranks as equal warn very differently under PREWARN: selecting by validation AUROC at layer 15 picks a probe whose test warning coverage is 3.4x lower than the adapted probe, and warning coverage ranks 27 probes with test agreement of Kendall's tau 0.94 while AUROC only reaches tau 0.33.
- **PREWARN calibrates at the deployment error budget and scores against the onset.** PREWARN fixes the threshold on validation data at a chosen error rate (for degeneration, the false-alarm budget), runs the monitor, and scores alarms relative to the annotated onset: response classification, failure detection, and early warning, with the warning window set to 256 tokens before the onset.
- **Frozen probes warn before the onset on Apertus and Llama, not on Mistral.** On APERTUS and LLAMA the early-warning rate of both frozen and adapted probes is above one half, with median first alarms 137 to 232 tokens before the onset, and they flag a larger share of the warning window than of tokens before it, by 1.4 to 3 times. On MISTRAL the early-warning rate stays below one half and the median first alarm comes after the onset, so the probes work as detectors there, not warnings.
- **Low-rank adapters more than double warning coverage but barely raise the early-warning rate.** Adaptation more than doubles warning coverage and raises post-onset coverage on every model, but barely raises the early-warning rate, because the rate counts a response once at its first alarm. Most of the added flags fall long before the onset.
- **No untrained baseline warns much more often than random alarms.** Text repetition rules, entropy, and confidence baselines detect the loop but cannot warn of it; on every model the probes have the highest early-warning rate and the earliest median first alarm, and on APERTUS and LLAMA they are the only scorers with an early-warning rate above one half.
- **On held-out sources, frozen probes degrade; adapted probes degrade less.** On the sources held out entirely from training, the frozen probes of LLAMA and MISTRAL drop to early-warning rates of 0.20 and 0.12 and their median first alarm comes after the onset, while the adapted probes degrade less and warn before almost all of the 24 degenerate held-out responses of APERTUS.

## Entities mentioned

- [[Entities/Concept/degeneration|degeneration]] (Concept)
- [[Entities/Concept/onset|onset]] (Concept)
- [[Entities/Concept/warning-tier|warning tier]] (Concept)
- [[Entities/Method/frozen-linear-probes|frozen linear probes]] (Method)
- [[Entities/Method/low-rank-adapters|low-rank adapters]] (Method)
- [[Entities/Method/prewarn|PREWARN]] (Method)
- [[Entities/Tool/apertus|Apertus]] (Tool)
- [[Entities/Tool/llama|Llama]] (Tool)
- [[Entities/Tool/mistral|Mistral]] (Tool)
- [[Entities/Metric/auroc|AUROC]] (Metric)
- [[Entities/Metric/early-warning-rate|early-warning rate]] (Metric)
- [[Entities/Metric/kendall-s-tau|Kendall's tau]] (Metric)
