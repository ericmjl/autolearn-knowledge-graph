---
title: "Capable language models can outgrow the benefits of collaboration – MIT Media Lab"
type: "raw-source"
url: "https://www.media.mit.edu/publications/capable-language-models-can-outgrow-the-benefits-of-collaboration/"
author: "Hae Won Park"
publication: "MIT Media Lab"
published: "2026-07-24"
archived: "2026-11-29T01:01:16Z"
created: "2026-11-29T01:01:16Z"
date: "2026-11-29"
---

> [!quote] Original source
> **Author(s):** Hae Won Park  
> **Title:** Capable language models can outgrow the benefits of collaboration – MIT Media Lab  
> **Published in:** MIT Media Lab  
> **Date:** 2026-07-24  
> **Original:** <https://www.media.mit.edu/publications/capable-language-models-can-outgrow-the-benefits-of-collaboration/>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-capable-language-models-can-outgrow-the-benefits-of-collaboration-mit-media-lab|Source note]]
Themes: [[Agent design patterns]]
Why it was archived: measurable decision boundary for single vs multi-agent

## Archived text

Capable language models can outgrow the benefits of collaboration

Kim, Y., Gu, K., Park, C., Park, C., Schmidgall, S., Heydari, A. A., Yan, Y., Zhang, Z., Zhuang, Y., Liu, Y., Malhotra, M., Liang, P. P., Park, H. W., Yang, Y., Xu, X., Du, Y., Patel, S., Althoff, T., McDuff, D., & Liu, X. (2026). Capable language models can outgrow the benefits of collaboration. Nature Machine Intelligence, 8, 1157–1172. https://doi.org/10.1038/s42256-026-01268-y

Abstract

Agents, language model-based systems that can reason, plan and act with tools to accomplish tasks, are widely deployed, yet it remains unclear when multi-agent coordination outperforms a strong single agent. Here we conduct a controlled experiment that holds task prompts, tools and compute budgets constant while varying only coordination structure and model capability. Across 260 configurations spanning six benchmarks, five architectures and three LLM families, we derive a predictive model using empirical coordination metrics. Across benchmarks, single-agent baseline performance emerges as the most robust predictor of whether coordination improves or decreases performance. In particular, we identify an empirical capability-saturation threshold beyond which additional agents are unlikely to improve performance. This threshold correctly predicts the effect of multi-agent coordination on performance in 94% of validation configurations on SWE-bench Verified and Terminal-Bench. We therefore interpret this threshold as a practical selection rule rather than a universal scaling principle. A second effect, baseline-scaled error amplification, survives cluster-robust inference (Probust = 0.030) and supports the failure-mode taxonomy. The fitted model achieves cross-validated R2 = 0.373 (0.413 with a task-grounded capability metric) and selects the best architecture in 87% of held-out configurations. These results provide a quantitative framework for within-domain architecture selection and for estimating when multi-agent coordination is likely to improve performance or add overhead.
