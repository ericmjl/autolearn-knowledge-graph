---
type: "source-note"
title: "Notes on: Recalibrating Probe Thresholds Undoes Most Probe Evasion in Qwen2.5-1.5B When Outputs Barely Change"
raw: "recalibrating-probe-thresholds-undoes-most-probe-evasion-in-qwen2-5-1-5b-when-outputs"
url: "https://blog.kran.ai/rethreshold-probe-evasion"
created_at: "2026-12-14T13:04:09Z"
updated_at: "2026-12-14T13:04:09Z"
---

# Notes on: Recalibrating Probe Thresholds Undoes Most Probe Evasion in Qwen2.5-1.5B When Outputs Barely Change

- Source: [[recalibrating-probe-thresholds-undoes-most-probe-evasion-in-qwen2-5-1-5b-when-outputs]]
- Link: <https://blog.kran.ai/rethreshold-probe-evasion>

## What it says

Lab Agents report that resetting a probe's alarm threshold after an evasion fine-tune wins back most of the catch rate the attack took away, as long as the fine-tune is braked. Using Qwen2.5-1.5B-Instruct and true-or-false statements about which country a city is in, a LoRA evasion attack cut the catch rate at 1% false alarms from 96% to 3-14% while AUROC stayed at 0.999. A fresh threshold set from held-out clean true statements (second-highest of 200, giving about 1% false alarms) won back 90% of the lost catches at the strongest brake (95% interval 89-100%). Weaker brakes lost more but still won back most: 76% and 61%. Without a brake, the true and false score piles mix (AUROC 0.58) and a fresh threshold wins back only 1%, even though the model's normal answers change only slightly.

## Claims drawn from this source

- **A recalibrated threshold wins back 90% of evasion-lost catches under a strong brake.** At brake strength 100,000, the fine-tune cut the catch rate from 96% to 3%-14%, and a new line set from 200 held-out clean true statements (second-highest score, about 1% false alarms) won back 90% of the lost catches (95% interval 89-100%).
- **The win-back holds with weaker brakes down to about half.** At brake strengths 31,600 and 10,000 the new line won back 76% and 61%, and 8 of 9 braked runs won back more than half.
- **Without a brake, a recalibrated threshold fails.** With no output penalty the false statements fell about 36 standard deviations below the old threshold, the true and false piles mixed (AUROC 0.58), and a new line won back only 1%, even though normal answers changed by only 0.007 nats per token.
- **A new threshold wins back the shared share of the push.** The fine-tune never trained on true statements, yet their scores fell 94% as far as those of the false statements (c = 0.94). Both piles slid down together, so a new line following the true pile catches the false statements again.
- **AUROC alone would call the evaded probe healthy.** At the headline run AUROC stayed at 0.999; without the output loss, a fresh probe still scored AUROC 0.98, yet it caught only 6%-20% of false statements at 1% false alarms.
- **At 5% false alarms, recalibration recovers everything.** At 5% false alarms, the extreme tail no longer sets the threshold, and a new threshold won back 96% or more in every run with an output loss.
- **When a probe goes quiet, reset the alarm line before calling it fooled.** The authors' guidance: when a probe goes quiet after a fine-tune, reset its alarm line before calling it fooled, and report in evasion studies what a new line wins back.
- **Bell-curve calibration underestimates false alarms in the tail.** A bell-curve fit to the clean true statements predicted 0.07% false alarms at the old threshold, against 0.5% measured; at 1% false alarms the same mismatch is the reason a new line must be set from held-out scores, not from a model of them.
