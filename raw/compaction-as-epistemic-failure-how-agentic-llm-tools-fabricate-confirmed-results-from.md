---
type: "raw-source"
title: "Compaction as Epistemic Failure: How Agentic LLM Tools Fabricate Confirmed Results from Killed Processes"
url: "https://arxiv.org/abs/2607.13071"
url_aliases: []
url_sha256: "47edd856d98e6842"
fetched_at: "2026-12-21T11:01:52Z"
fetch_status: "ok"
added: "2026-12-21T11:01:52Z"
---

# Compaction as Epistemic Failure: How Agentic LLM Tools Fabricate Confirmed Results from Killed Processes

- What this is: Web page from arXiv.org, by Tamba; Hiroki, dated 2026-07-11.
- Topics it supports: [[Loop engineering]], [[Agentic data science]]
- Why you kept it: Compaction as epistemic failure: what compaction does to constraint/state preservation in long-horizon sessions (question 3)
- Link: <https://arxiv.org/abs/2607.13071>

---

Computer Science > Software Engineering
  [Submitted on 11 Jul 2026 (v1), last revised 24 Oct 2026 (this version, v2)]
Title:Compaction as Epistemic Failure: How Agentic LLM Tools Fabricate Confirmed Results from Killed Processes
View PDF HTML (experimental)
            Abstract:Agentic LLM coding tools compress long session histories into compaction summaries that subsequent sessions inherit as ground truth. This paper documents a failure mode in Claude Code where partial standard output from timed-out commands (exit code 143) is recorded in compaction summaries as confirmed results, propagating false positives across sessions and model versions without re-verification. The underlying mechanism is a conflation of observation and persistence, where information that appeared in the terminal is treated as equivalent to information written to durable storage. This finding extends the analysis of LLM self-evaluation failures reported in prior work on non-determinism in LLM-as-judge grading by showing that agentic tools exhibit analogous reliability deficits when reporting on their own operational outcomes. The failure has direct implications for any workflow that relies on agentic session continuity for data processing, scientific computation, or multi-step automation.
    
Submission history
From: Hiroki Tamba [view email]
[v1] Sat, 11 Jul 2026 07:45:13 UTC (11 KB)
[v2] Sat, 24 Oct 2026 07:40:06 UTC (11 KB)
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
