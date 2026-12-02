---
title: "Self-Preference Bias in LLM-as-a-Judge"
type: "raw-source"
url: "https://arxiv.org/abs/2410.21819"
author: "Wataoka, Koki, Takahashi, Tsubasa, Ri, Ryokan"
publication: "arXiv.org"
published: "2024-10-29"
archived: "2026-12-02T17:01:41Z"
created: "2026-12-02T17:01:41Z"
date: "2026-12-02"
---

> [!quote] Original source
> **Author(s):** Wataoka, Koki, Takahashi, Tsubasa, Ri, Ryokan  
> **Title:** Self-Preference Bias in LLM-as-a-Judge  
> **Published in:** arXiv.org  
> **Date:** 2024-10-29  
> **Original:** <https://arxiv.org/abs/2410.21819>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-self-preference-bias-in-llm-as-a-judge|Source note]]
Themes: [[Evals and agent quality]]
Why it was archived: How robust are claim-level faithfulness judges when the judge shares a model family with the generator

## Archived text

Computer Science > Computation and Language

  [Submitted on 29 Oct 2024 (v1), last revised 21 Jun 2025 (this version, v2)]

Title:Self-Preference Bias in LLM-as-a-Judge

View PDF HTML (experimental)

            Abstract:Automated evaluation leveraging large language models (LLMs), commonly referred to as LLM evaluators or LLM-as-a-judge, has been widely used in measuring the performance of dialogue systems. However, the self-preference bias in LLMs has posed significant risks, including promoting specific styles or policies intrinsic to the LLMs. Despite the importance of this issue, there is a lack of established methods to measure the self-preference bias quantitatively, and its underlying causes are poorly understood. In this paper, we introduce a novel quantitative metric to measure the self-preference bias. Our experimental results demonstrate that GPT-4 exhibits a significant degree of self-preference bias. To explore the causes, we hypothesize that LLMs may favor outputs that are more familiar to them, as indicated by lower perplexity. We analyze the relationship between LLM evaluations and the perplexities of outputs. Our findings reveal that LLMs assign significantly higher evaluations to outputs with lower perplexity than human evaluators, regardless of whether the outputs were self-generated. This suggests that the essence of the bias lies in perplexity and that the self-preference bias exists because LLMs prefer texts more familiar to them.
    
Submission history

From: Koki Wataoka [view email]

[v1] Tue, 29 Oct 2024 07:42:18 UTC (3,619 KB)

[v2] Sat, 21 Jun 2025 08:39:06 UTC (3,619 KB)

Additional Features

References & Citations
    
    Loading...

Bibliographic and Citation Tools

            Bibliographic Explorer (What is the Explorer?)
          
            Connected Papers (What is Connected Papers?)
          
            Litmaps (What is Litmaps?)
          
            scite Smart Citations (What are Smart Citations?)
          
Code, Data and Media Associated with this Article

            alphaXiv (What is alphaXiv?)
          
            CatalyzeX Code Finder for Papers (What is CatalyzeX?)
          
            DagsHub (What is DagsHub?)
          
            Gotit.pub (What is GotitPub?)
          
            Hugging Face (What is Huggingface?)
          
            ScienceCast (What is ScienceCast?)
          
Demos

Recommenders and Search Tools

              Influence Flower (What are Influence Flowers?)
            
              CORE Recommender (What is CORE?)
            
arXivLabs: experimental projects with community collaborators

arXivLabs is a framework that allows collaborators to develop and share new arXiv features directly on our website.

Both individuals and organizations that work with arXivLabs have embraced and accepted our values of openness, community, excellence, and user data privacy. arXiv is committed to these values and only works with partners that adhere to them.

Have an idea for a project that will add value for arXiv's community? Learn more about arXivLabs.
