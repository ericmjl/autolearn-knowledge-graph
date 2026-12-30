---
type: "raw-source"
title: "MASPrism: Lightweight Failure Attribution for Multi-Agent Systems Using Prefill-Stage Signals"
url: "https://arxiv.org/abs/2605.07509"
url_aliases: []
url_sha256: "32e9242f88c56139"
fetched_at: "2026-12-30T02:01:17Z"
fetch_status: "ok"
added: "2026-12-30T02:01:17Z"
---

# MASPrism: Lightweight Failure Attribution for Multi-Agent Systems Using Prefill-Stage Signals

- What this is: Web page from arXiv.org, by Liu; Yang; Feng; Hongjiang; Pu; Junsong; Chen; Zhuangbin, dated 2026-05-08.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: What would close the early-phase failure-attribution gap beyond step-level traces and position priors?
- Link: <https://arxiv.org/abs/2605.07509>

---

Computer Science > Software Engineering
  [Submitted on 8 May 2026 (v1), last revised 14 May 2026 (this version, v2)]
Title:MASPrism: Lightweight Failure Attribution for Multi-Agent Systems Using Prefill-Stage Signals
View PDF HTML (experimental)
            Abstract:Failure attribution in LLM-based multi-agent systems aims to identify the steps that contribute to a failed execution. This task remains difficult because a single execution can contain many agent actions and tool calls, failure evidence can appear many steps after the original mistake, and existing methods often rely on costly agent workflows, replay, or training on synthetic failure logs. To address these challenges, we propose MASPrism, a lightweight framework that performs failure attribution using prefill-stage signals from a small language model (SLM). MASPrism first extracts token-level negative log-likelihood and attention weights during a prefill pass to identify symptom-like steps and earlier candidate sources, without decoding. It then reconstructs a focused diagnostic prompt and performs a second prefill pass to rank failure-source candidates. Using Qwen3-0.6B as the SLM, MASPrism achieves the best performance on three of the four evaluated subsets across Who&When and TRAIL, improving Top-1 accuracy on Who&When-HC by 33.41% over the best baseline. On TRAIL, MASPrism outperforms strong proprietary LLMs, including Gemini-2.5-Pro, with up to 89.50% relative improvement. MASPrism processes each trace in 2.66 seconds on average, achieving a 6.69$\times$ speedup over the single-pass prompting baseline, with zero output tokens. These results show that MASPrism provides an effective and practical framework for failure attribution in long multi-agent execution logs.
    
Submission history
From: Yang Liu [view email]
[v1] Fri, 8 May 2026 09:40:53 UTC (257 KB)
[v2] Thu, 14 May 2026 05:20:24 UTC (257 KB)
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
