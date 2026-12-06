---
type: "raw-source"
title: "Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks"
url: "https://arxiv.org/abs/2005.11401"
url_aliases: []
url_sha256: "0393f6b2872630e5"
fetched_at: "2026-11-21T03:02:23Z"
added: "2026-07-12T12:02:52Z"
fetch_status: "ok"
seed_files: ["rag-lewis-2020-arxiv.json"]
---

# Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks

- What this is: arXiv abstract page (2020-05-22). Only the abstract was captured.
- Topics it supports: [[Retrieval and agentic data science]]
- Why you kept it: One of the original seed sources this graph started from in July 2026 (kept in the 2026-11-20 rebuild).
- Link: <https://arxiv.org/abs/2005.11401>

---

Computer Science > Computation and Language
  [Submitted on 22 May 2020 (v1), last revised 12 Apr 2021 (this version, v4)]
Title:Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks
View PDF HTML (experimental)
            Abstract:Large pre-trained language models have been shown to store factual knowledge in their parameters, and achieve state-of-the-art results when fine-tuned on downstream NLP tasks. However, their ability to access and precisely manipulate knowledge is still limited, and hence on knowledge-intensive tasks, their performance lags behind task-specific architectures. Additionally, providing provenance for their decisions and updating their world knowledge remain open research problems. Pre-trained models with a differentiable access mechanism to explicit non-parametric memory can overcome this issue, but have so far been only investigated for extractive downstream tasks. We explore a general-purpose fine-tuning recipe for retrieval-augmented generation (RAG) -- models which combine pre-trained parametric and non-parametric memory for language generation. We introduce RAG models where the parametric memory is a pre-trained seq2seq model and the non-parametric memory is a dense vector index of Wikipedia, accessed with a pre-trained neural retriever. We compare two RAG formulations, one which conditions on the same retrieved passages across the whole generated sequence, the other can use different passages per token. We fine-tune and evaluate our models on a wide range of knowledge-intensive NLP tasks and set the state-of-the-art on three open domain QA tasks, outperforming parametric seq2seq models and task-specific retrieve-and-extract architectures. For language generation tasks, we find that RAG models generate more specific, diverse and factual language than a state-of-the-art parametric-only seq2seq baseline.
    
Submission history
From: Patrick Lewis [view email]
[v1] Fri, 22 May 2020 21:34:34 UTC (698 KB)
[v2] Mon, 7 Dec 2020 16:23:06 UTC (767 KB)
[v3] Mon, 29 Mar 2021 10:12:16 UTC (767 KB)
[v4] Mon, 12 Apr 2021 15:42:18 UTC (767 KB)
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
