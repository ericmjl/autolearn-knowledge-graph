---
type: "raw-source"
title: "CARE: Confounder-Aware Aggregation for Reliable LLM Evaluation"
url: "https://arxiv.org/abs/2603.00039"
url_aliases: []
url_sha256: "1fc8b6a7c7306c9e"
fetched_at: "2026-12-27T23:01:59Z"
fetch_status: "ok"
added: "2026-12-27T23:01:59Z"
---

# CARE: Confounder-Aware Aggregation for Reliable LLM Evaluation

- What this is: Web page from arXiv.org, by Zhao; Jitian; Shin; Changho; Huang; Tzu-Heng; GNVV; Satya Sai Srinath Namburi; Sala; Frederic, dated 2026-02-09.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: Correlated judge failure: does coupled consensus hold up when judges share a bias?
- Link: <https://arxiv.org/abs/2603.00039>

---

Computer Science > Machine Learning
  [Submitted on 9 Feb 2026 (v1), last revised 8 Sep 2026 (this version, v2)]
Title:CARE: Confounder-Aware Aggregation for Reliable LLM Evaluation
View PDF HTML (experimental)
            Abstract:LLM-as-a-judge ensembles are the standard paradigm for scalable evaluation, but their aggregation mechanisms suffer from a fundamental flaw: they implicitly assume that judges provide independent estimates of true quality. However, in practice, LLM judges exhibit correlated errors caused by shared latent confounders -- such as verbosity, stylistic preferences, or training artifacts -- causing standard aggregation rules like majority vote or averaging to provide little gain or even amplify systematic mistakes. To address this, we introduce CARE, a confounder-aware aggregation framework that explicitly models LLM judge scores as arising from both a latent true-quality signal and shared confounding factors. Rather than heuristically re-weighting judges, CARE separates quality from confounders without access to ground-truth labels. We provide theoretical guarantees for identifiability and finite-sample recovery under shared confounders, and we quantify the systematic bias incurred when aggregation models omit confounding latent factors. Across 12 public benchmarks spanning continuous scoring, binary classification, and pairwise preference settings, CARE improves aggregation accuracy, reducing error by up to 26.8\%. Code is released in \href{this https URL}{this https URL}.
    
Submission history
From: Changho Shin [view email]
[v1] Mon, 9 Feb 2026 03:17:55 UTC (1,579 KB)
[v2] Tue, 8 Sep 2026 17:54:19 UTC (2,361 KB)
Additional Features
Current browse context:
cs.LG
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
            
              IArxiv Recommender
              (What is IArxiv?)
            
arXivLabs: experimental projects with community collaborators
arXivLabs is a framework that allows collaborators to develop and share new arXiv features directly on our website.
Both individuals and organizations that work with arXivLabs have embraced and accepted our values of openness, community, excellence, and user data privacy. arXiv is committed to these values and only works with partners that adhere to them.
Have an idea for a project that will add value for arXiv's community? Learn more about arXivLabs.
