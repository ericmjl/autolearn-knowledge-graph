---
type: "source-note"
title: "Notes on: LLM-as-a-Judge Bias: We Audited 10 AI Judges (839 Calls) | Startrise"
raw: "llm-as-a-judge-bias-we-audited-10-ai-judges-839-calls-startrise"
url: "https://www.startrise.io/blog/llm-judge-bias/"
created_at: "2026-12-15T13:03:20Z"
updated_at: "2026-12-15T13:03:20Z"
---

# Notes on: LLM-as-a-Judge Bias: We Audited 10 AI Judges (839 Calls) | Startrise

- Source: [[llm-as-a-judge-bias-we-audited-10-ai-judges-839-calls-startrise]]
- Link: <https://www.startrise.io/blog/llm-judge-bias/>

## What it says

A Startrise audit made ten frontier models grade each other's frontend work across 839 blind scoring calls over twelve tasks, then decomposed the judge-side bias into leniency, self-bias, vendor bias, discrimination, and agreement. The audit finds that judge quality and builder quality are separate properties: the worst builder was the most lenient and most self-favouring judge, while a mid-table builder was the best-calibrated judge. It also discloses a conflict of interest, because the benchmark winner sat on its own blind judging panel, and priced the resulting noise into the headline result as a tie.

## Claims drawn from this source

- **Self-preference bias is real and mechanical: judges score their own work higher than independent panel judges do.** Measured self-bias ranged from +7.04 (Claude Haiku 4.5) to -1.39 (Claude Sonnet 5) across ten judges. The research record (arXiv 2410.21819) traces it to perplexity: LLMs prefer texts more familiar to them, and nothing is more familiar than a model's own output.
- **The audit decomposes judge behavior into leniency and self-bias separately before trusting any judge.** Leniency is the judge's mean score relative to the panel average (positive grades soft); self-bias is the own-work premium after subtracting that leniency. Without leniency subtraction you misdiagnose the failure: Haiku's +7.04 self-bias sits on top of +6.92 leniency, which is why the two must be measured separately.
- **Claude Haiku 4.5 was simultaneously the most lenient and the most self-favouring judge, and also the worst-performing builder.** Haiku led both the leniency column (+6.92) and the self-bias column (+7.04), finished last in the benchmark at 44.8 overall (last on 8 of 12 tasks), and scored its own submissions 50.63, the lowest raw self-score in the field, still seven points above the panel's verdict on the same work.
- **Claude Opus 5 was the harshest judge yet still favoured its own work.** Opus 5 graded the field 7.25 points below the panel average (leniency -7.25) yet rated its own work +2.87 above what the other judges gave it, holding everyone to a high bar and itself to a slightly lower one.
- **Mid-table builders can be the best-calibrated judges.** GPT-5.6 Terra finished 6th on the leaderboard yet paired a 17.30 discrimination (second-widest spread between best and worst work, behind only GPT-5.6 Luna's 17.65) with strong agreement (3.94, lower is better); Luna's wider spread came with weaker agreement (6.28) and +5.32 leniency. Judge skill and builder skill are separate, separately measurable properties.
- **Three judges scored their own work below the panel verdict.** Claude Sonnet 5 (-1.39), Grok 4.5 (-0.93), and Kimi K3 (-0.83) all rated their own work below the panel gave it; Sonnet 5 is the most self-critical model tested.
- **Blinding hides names, not style, and does not eliminate self-preference.** Every submission was anonymised and shuffled so no judge ever learned authorship, yet the familiarity mechanism survives anonymisation. Opus 5 won the benchmark and also sat on the three-model blind panel, so its 2.5-point margin over Kimi K3 is inside the noise floor and the headline reads as a tie (82.3 vs 79.8).
- **A trustworthy panel requires blinding, cross-lab rosters, median aggregation, leniency and self-bias measurement, and conflict disclosure.** Blind everything (never leak authorship, filenames, or model-flavoured metadata), aggregate with median per axis on an odd panel (flag 4+ axis spread as SPLIT PANEL), keep weak-and-lenient models off the panel, disclose conflicts and price them into claims, and keep a human gate where consequences are real (the authors' blend weights blind human review at x0.30). Panels have limits: nine judges across seven families deliver only about 2 independent votes of information (arXiv 2605.29800).
