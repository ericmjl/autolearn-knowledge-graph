---
type: "raw-source"
title: "GPT-Red: Automated Red Teaming via Self-Play at Scale"
url: "https://arxiv.org/abs/2607.26115"
url_aliases: []
url_sha256: "afcc70f7716d2f63"
fetched_at: "2026-12-16T00:02:18Z"
fetch_status: "ok"
added: "2026-12-16T00:02:18Z"
---

# GPT-Red: Automated Red Teaming via Self-Play at Scale

- What this is: Web page from arXiv.org, by Wallace; Eric; Choquette-Choo; Christopher A; Kandpal; Nikhil; Toyer; Sam; Hunn; Dylan; Lin; Stephanie; Wen; Yuxin; Qi; Xiangyu; Wolff; Wang; Zizhao; Nasr; Milad; Zhu; Sicheng; Guo; Chuan; Uribe; Juan Felipe Cerón; Kaiwen; Low; Aiden; Xiao; Chen, dated 2026-07-28.
- Topics it supports: [[Agent security]]
- Why you kept it: How can a production stack periodically refresh its adversarial attack set for monitoring without manual elicitation?
- Link: <https://arxiv.org/abs/2607.26115>

---

Computer Science > Cryptography and Security
  [Submitted on 28 Jul 2026]
Title:GPT-Red: Automated Red Teaming via Self-Play at Scale
View PDF HTML (experimental)
            Abstract:We introduce \textbf{GPT-Red}, an automated red-teaming agent that is trained to discover novel prompt injection attacks against frontier LLMs. The goal of this model is to evaluate and improve the robustness of our production systems. To this end, we use it to adversarially train GPT-5.6, our most robust model to prompt injections to date. To create GPT-Red, we design a scalable self-play algorithm where the model is tasked with attacking a diverse population of simultaneously-trained defender agents. We train the model on realistic red-teaming environments using compute on the same scale as some of our largest RL post-training runs, making it the single-largest LLM safety training run ever documented. GPT-Red excels at red-teaming: it reliably breaks our past models up to GPT-5.5, it finds more successful attacks than human red-teamers, and it generalizes to held-out environments, defender models, and harnesses. In the future, we expect that as we improve the robustness of each new GPT model, it will in turn will provide better learning signal for \textit{even stronger} red-teamer agents, thus unlocking a self-improvement flywheel.
    
Submission history
From: Christopher A. Choquette-Choo [view email]
[v1] Tue, 28 Jul 2026 16:03:39 UTC (5,979 KB)
Additional Features
Current browse context:
cs.CR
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
