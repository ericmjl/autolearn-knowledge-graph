---
title: "Tencent WorkBuddy Bench: A Multi-Domain Coding-Agent Benchmark with Contamination-Resistant Task Construction"
type: "raw-source"
url: "https://arxiv.org/abs/2607.20911"
author: "Tencent WorkBuddy Bench Team, Cai, Siqi, Chen, Shaopeng, Fei, Xiang, Mao, Yong, Xu, Zihan, Lyu, Zhiheng, Zhijian, Shi, Yuchen, Zhang, Shuwen, Qiu, Chaofan, Linjie, Zhao, Xiaoxi, Wu, Feng, Kai, Zhu, Yubin, Liang, Xiaoyun, Dong, Peijie, Yunhao, Yuanjie, Jiang, Ling, Xianjun, Chu, Zhehang, Sang, Anyuan, Zhen, Nie, Sen, Yuanzhen, Yang, Ning, Zhiqiang, Hande, Qiang, Liu, Yi, Yunsheng, Ke, Sun, Xing"
publication: "arXiv.org"
published: "2026-07-23"
archived: "2026-12-02T10:01:20Z"
created: "2026-12-02T10:01:20Z"
date: "2026-12-02"
---

> [!quote] Original source
> **Author(s):** Tencent WorkBuddy Bench Team, Cai, Siqi, Chen, Shaopeng, Fei, Xiang, Mao, Yong, Xu, Zihan, Lyu, Zhiheng, Zhijian, Shi, Yuchen, Zhang, Shuwen, Qiu, Chaofan, Linjie, Zhao, Xiaoxi, Wu, Feng, Kai, Zhu, Yubin, Liang, Xiaoyun, Dong, Peijie, Yunhao, Yuanjie, Jiang, Ling, Xianjun, Chu, Zhehang, Sang, Anyuan, Zhen, Nie, Sen, Yuanzhen, Yang, Ning, Zhiqiang, Hande, Qiang, Liu, Yi, Yunsheng, Ke, Sun, Xing  
> **Title:** Tencent WorkBuddy Bench: A Multi-Domain Coding-Agent Benchmark with Contamination-Resistant Task Construction  
> **Published in:** arXiv.org  
> **Date:** 2026-07-23  
> **Original:** <https://arxiv.org/abs/2607.20911>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-tencent-workbuddy-bench-a-multi-domain-coding-agent-benchmark-with-contamination|Source note]]
Themes: [[Context, memory and tools]], [[Agent security]]
Why it was archived: What other leakage channels survive a sealed harness beyond git history, and do they inflate coding-agent benchmark scores the same way?

## Archived text

Computer Science > Computation and Language

  [Submitted on 23 Jul 2026]

Title:Tencent WorkBuddy Bench: A Multi-Domain Coding-Agent Benchmark with Contamination-Resistant Task Construction

View PDF HTML (experimental)

            Abstract:We introduce Tencent WorkBuddy Bench, a multi-domain evaluation suite for coding agents; this report documents its construction methodology, scoring protocol, and a cross-model leaderboard. At its core is a unified evaluation framework for constructing and running distribution-informed coding-agent tasks across four work domains - Code, Web, Office, and Security. Rather than adapting public issue text, every task is reverse-engineered from a real commit, pull request, or business scenario and rewritten as a short, colloquial, role-played request, so that a task's prompt is not recoverable by web-searching the underlying issue, pull request, or commit thread. Because the dataset is released openly - task directories, environment images, evaluation harness, tests, and reference solutions - contamination resistance rests on this construction together with dataset versioning rather than on secrecy. The four subsets - repository-level engineering, front-end development, office and business workflows, and red-/blue-team security - probe complementary facets of real work, each with its own verification style. All are packaged in a uniform task-directory format and run, under a uniform and reproducible protocol, on two agent harnesses (CodeBuddy Code and Claude Code); the full open release makes the benchmark reproducible end to end and directly auditable, since any third party can re-run each task and inspect its content. Because each subset uses a different scoring instrument, scores are not comparable across subsets and the suite reports no suite-wide average. We report a cross-model leaderboard across several model families.
    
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
