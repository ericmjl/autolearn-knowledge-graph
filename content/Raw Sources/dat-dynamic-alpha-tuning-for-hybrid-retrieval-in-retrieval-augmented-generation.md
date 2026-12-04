---
title: "DAT: Dynamic Alpha Tuning for Hybrid Retrieval in Retrieval-Augmented Generation"
type: "raw-source"
url: "https://arxiv.org/abs/2503.23013"
author: "Hsu, Hsin-Ling, Wang, Jerry, Tzeng, Jengnan"
publication: "arXiv.org"
published: "2025-03-29"
archived: "2026-12-04T13:01:29Z"
created: "2026-12-04T13:01:29Z"
date: "2026-12-04"
---

> [!quote] Original source
> **Author(s):** Hsu, Hsin-Ling, Wang, Jerry, Tzeng, Jengnan  
> **Title:** DAT: Dynamic Alpha Tuning for Hybrid Retrieval in Retrieval-Augmented Generation  
> **Published in:** arXiv.org  
> **Date:** 2025-03-29  
> **Original:** <https://arxiv.org/abs/2503.23013>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-dat-dynamic-alpha-tuning-for-hybrid-retrieval-in-retrieval-augmented-generation|Source note]]
Themes: [[Retrieval and agentic data science]]
Why it was archived: How to choose hybrid retrieval alpha per corpus: dynamic per-query alpha tuning with LLM scoring

## Archived text

Computer Science > Information Retrieval

  [Submitted on 29 Mar 2025 (v1), last revised 3 Nov 2026 (this version, v2)]

Title:DAT: Dynamic Alpha Tuning for Hybrid Retrieval in Retrieval-Augmented Generation

View PDF HTML (experimental)

            Abstract:Hybrid retrieval techniques in Retrieval-Augmented Generation (RAG) systems enhance information retrieval by combining dense and sparse (e.g., BM25-based) retrieval methods. However, existing approaches struggle with adaptability, as fixed weighting schemes fail to adjust to different queries. To address this, we propose DAT (Dynamic Alpha Tuning), a novel hybrid retrieval framework that dynamically balances dense retrieval and BM25 for each query. DAT leverages a large language model (LLM) to evaluate the effectiveness of the top-1 results from both retrieval methods, assigning an effectiveness score to each. It then calibrates the optimal weighting factor through effectiveness score normalization, ensuring a more adaptive and query-aware weighting between the two approaches. Empirical results show that DAT consistently significantly outperforms fixed-weighting hybrid retrieval methods across various evaluation metrics. Even on smaller models, DAT delivers strong performance, highlighting its efficiency and adaptability.
    
Submission history

From: Hsin-Ling Hsu [view email]

[v1] Sat, 29 Mar 2025 08:35:01 UTC (235 KB)

[v2] Tue, 3 Nov 2026 07:29:40 UTC (244 KB)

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
