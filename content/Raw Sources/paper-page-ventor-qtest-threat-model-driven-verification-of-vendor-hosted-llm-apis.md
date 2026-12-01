---
title: "Paper page - Ventor-QTest: Threat-Model-Driven Verification of Vendor-Hosted LLM APIs"
type: "raw-source"
url: "https://huggingface.co/papers/2608.16391"
author: "Xiangfan Wu"
publication: "Huggingface"
published: "2026-08-18"
archived: "2026-12-01T04:01:07Z"
created: "2026-12-01T04:01:07Z"
date: "2026-12-01"
---

> [!quote] Original source
> **Author(s):** Xiangfan Wu  
> **Title:** Paper page - Ventor-QTest: Threat-Model-Driven Verification of Vendor-Hosted LLM APIs  
> **Published in:** Huggingface  
> **Date:** 2026-08-18  
> **Original:** <https://huggingface.co/papers/2608.16391>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-paper-page-ventor-qtest-threat-model-driven-verification-of-vendor-hosted-llm-apis|Source note]]
Themes: [[Evals and agent quality]]
Why it was archived: How does a black-box backend audit extend to multi-provider routing where the served model varies per request?

## Archived text

Ventor-QTest: Threat-Model-Driven Verification of Vendor-Hosted LLM APIs

Abstract

Ventor-QTest audits hosted open-weight model APIs via repeated and long-sequence black-box probes, measuring average and extreme fidelity loss to detect degradation in long-horizon agentic performance.

As large language models become increasingly widespread, third-party providers that deploy open-weight models have become an important part of the ecosystem. Auditing the quality of their inference APIs is therefore an open problem. We formalize hosted model routing as a stochastic process and propose \textbf{Ventor-QTest}, a composite black-box audit that requires no probability information from the target API. Its repeated-request component sends each frozen constrained context to the target multiple times, reconstructs a categorical output distribution from the returned text counts, and reports average fidelity loss (AFL) as a null-bias-corrected, within-window mean coarsened-KL statistic. Its long-sequence component uses independent runs to report extreme fidelity loss (EFL) through the empirical upper tail of a run-level reference-centered-surprisal statistic. Across three logprob-capable route conditions, AFL shows strong linear descriptive agreement with a logprob-derived coarsened-KL comparator. Across seven route snapshots, 20-run sequence probes reveal route-specific EFL variation. AFL and EFL have little detectable route-level association with GPQA-Diamond accuracy. In contrast, pronounced EFL coincides with a decline in Terminal-Bench pass rate as task exposure increases. This pattern may arise because correctness in long-horizon tasks is more sensitive to extreme fidelity loss. These results motivate reporting AFL and EFL jointly, particularly when auditing long-horizon agentic tasks. The open-source implementation is available at https://github.com/Tencent/AI-Infra-Guard/tree/main/services/api_checker/ventor_qtest.

Community

As large language models become increasingly widespread, third-party providers that deploy open-weight models have become an important part of the ecosystem. Auditing the quality of their inference APIs is therefore an open problem. We formalize hosted model routing as a stochastic process and propose Ventor-QTest, a composite black-box audit that requires no probability information from the target API. Its repeated-request component sends each frozen constrained context to the target multiple times, reconstructs a categorical output distribution from the returned text counts, and reports average fidelity loss(AFL) as a null-bias-corrected, within-window mean coarsened-KL statistic. Its long-sequence component uses independent runs to report extreme fidelity loss (EFL) through the empirical upper tail of a run-level reference-centered-surprisal statistic. Across three logprob-capable route conditions, AFL shows strong linear descriptive agreement with a logprob-derived coarsened-KL comparator. Across seven route snapshots, 20-run sequence probes reveal route-specific EFL variation. AFL and EFL have little detectable route-level association with GPQA-Diamond accuracy. In contrast, pronounced EFL coincides with a decline in Terminal-Bench pass rate as task exposure increases. This pattern may arise because correctness in long-horizon tasks is more sensitive to extreme fidelity loss. These results motivate reporting AFL and EFL jointly, particularly when auditing long-horizon agentic tasks. The open-source implementation is available at \url{https://github.com/Tencent/AI-Infra-Guard/tree/main/services/api_checker/ventor_qtest}.

This is an automated message from the Librarian Bot. I found the following papers similar to this paper.

The following papers were recommended by the Semantic Scholar API

Please give a thumbs up to this comment if you found it helpful!

If you want recommendations for any Paper on Hugging Face checkout this Space

 You can directly ask Librarian Bot for paper recommendations by tagging it in a comment: @librarian-bot recommend

Get this paper in your agent:

hf papers read 2608.16391 Don't have the latest CLI?

curl -LsSf https://hf.co/cli/install.sh | bash Models citing this paper 0

No model linking this paper

Datasets citing this paper 0

No dataset linking this paper

Spaces citing this paper 0

No Space linking this paper

Collections including this paper 0

No Collection including this paper
