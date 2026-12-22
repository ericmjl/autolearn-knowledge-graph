---
type: "raw-source"
title: "RAG Safety: Exploring Knowledge Poisoning Attacks to Retrieval-Augmented Generation"
url: "https://arxiv.org/abs/2507.08862"
url_aliases: []
url_sha256: "a52d09d126c919ab"
fetched_at: "2026-12-22T08:02:22Z"
fetch_status: "ok"
added: "2026-12-22T08:02:22Z"
---

# RAG Safety: Exploring Knowledge Poisoning Attacks to Retrieval-Augmented Generation

- What this is: Web page from arXiv.org, by Zhao; Tianzhe; Chen; Jiaoyan; Ru; Yanchi; Zhu; Haiping; Hu; Nan; Liu; Jun; Lin; Qika, dated 2025-07-09.
- Topics it supports: [[Retrieval]]
- Why you kept it: Detecting RAG knowledge-poisoning attacks before generation
- Link: <https://arxiv.org/abs/2507.08862>

---

Computer Science > Cryptography and Security
  [Submitted on 9 Jul 2025]
Title:RAG Safety: Exploring Knowledge Poisoning Attacks to Retrieval-Augmented Generation
View PDF HTML (experimental)
            Abstract:Retrieval-Augmented Generation (RAG) enhances large language models (LLMs) by retrieving external data to mitigate hallucinations and outdated knowledge issues. Benefiting from the strong ability in facilitating diverse data sources and supporting faithful reasoning, knowledge graphs (KGs) have been increasingly adopted in RAG systems, giving rise to KG-based RAG (KG-RAG) methods. Though RAG systems are widely applied in various applications, recent studies have also revealed its vulnerabilities to data poisoning attacks, where malicious information injected into external knowledge sources can mislead the system into producing incorrect or harmful responses. However, these studies focus exclusively on RAG systems using unstructured textual data sources, leaving the security risks of KG-RAG largely unexplored, despite the fact that KGs present unique vulnerabilities due to their structured and editable nature. In this work, we conduct the first systematic investigation of the security issue of KG-RAG methods through data poisoning attacks. To this end, we introduce a practical, stealthy attack setting that aligns with real-world implementation. We propose an attack strategy that first identifies adversarial target answers and then inserts perturbation triples to complete misleading inference chains in the KG, increasing the likelihood that KG-RAG methods retrieve and rely on these perturbations during generation. Through extensive experiments on two benchmarks and four recent KG-RAG methods, our attack strategy demonstrates strong effectiveness in degrading KG-RAG performance, even with minimal KG perturbations. In-depth analyses are also conducted to understand the safety threats within the internal stages of KG-RAG systems and to explore the robustness of LLMs against adversarial knowledge.
    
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
