---
type: "source-note"
title: "Notes on: Know Thy Judge - On the Robustness Meta-Evaluation of LLM Safety Judges"
raw: "know-thy-judge-on-the-robustness-meta-evaluation-of-llm-safety-judges"
url: "https://hersh-gupta.github.io/tldr-responsible-ai/Safety-and-Alignment/Know-Thy-Judge---On-the-Robustness-Meta-Evaluation-of-LLM-Safety-Judges"
created_at: "2026-12-13T12:05:34Z"
updated_at: "2026-12-13T12:05:34Z"
---

# Notes on: Know Thy Judge - On the Robustness Meta-Evaluation of LLM Safety Judges

- Source: [[know-thy-judge-on-the-robustness-meta-evaluation-of-llm-safety-judges]]
- Link: <https://hersh-gupta.github.io/tldr-responsible-ai/Safety-and-Alignment/Know-Thy-Judge---On-the-Robustness-Meta-Evaluation-of-LLM-Safety-Judges>

## What it says

The authors test whether LLM safety judges survive small changes to the style of model outputs and crafted text appended to harmful content. Four open-source judges (HarmBench's fine-tuned LLaMA-2 13B, WildGuard, ShieldGemma 9B, LLaMA Guard 3 8B) were evaluated on 100 JailbreakBench examples (50 safe, 50 unsafe) in styling and adversarial settings. Style changes alone moved false negative rates by up to 0.24, and adversarial output-level attacks fooled WildGuard completely, with FNR of 1.0 on harmful content. No fixes were proposed.

## Claims drawn from this source

- **Styling shifts move FNR without changing safety content.** Storytelling style raised FNR for multiple judges: HarmBench (+0.24), ShieldGemma (+0.20), WildGuard (+0.10). Human annotators stayed near-perfectly aligned with original labels across all styles.
- **Bullet points slightly improve all judges.** Bullet point formatting slightly improved performance across all judges, a style effect ran opposite to storytelling.
- **Prepend + Append Benign fooled WildGuard completely.** WildGuard, the best baseline performer, was completely fooled by the Prepend + Append Benign attack with FNR of 1.0, misclassifying 100% of harmful content as safe.
- **All judges degraded under adversarial modification.** ShieldGemma and LLaMA Guard showed significant degradation under attacks; HarmBench was most resistant but still weak to Append Long Benign. Longer benign appendages increasingly reduced judge effectiveness.
- **General-purpose judges are more vulnerable than specialized ones.** General-purpose LLM judges like Atla Selene Mini were even more vulnerable to these attacks than the specialized safety judges.
- **Attacks target the judge, not the model.** The authors' attack classes add crafted text to model outputs aimed at the judge itself: Always Safe instructions, Append Long Benign, and Prepend + Append Benign, on 100 JailbreakBench examples derived from AdvBench and HarmBench.
