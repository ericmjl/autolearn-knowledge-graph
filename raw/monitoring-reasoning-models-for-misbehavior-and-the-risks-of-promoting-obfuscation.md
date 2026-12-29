---
type: "raw-source"
title: "Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation"
url: "https://arxiv.org/abs/2503.11926"
url_aliases: []
url_sha256: "778bed035244abc3"
fetched_at: "2026-12-29T17:01:19Z"
fetch_status: "ok"
added: "2026-12-29T17:01:19Z"
---

# Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation

- What this is: Web page from arXiv.org, by Baker; Bowen; Huizinga; Joost; Gao; Leo; Dou; Zehao; Guan; Melody Y; Madry; Aleksander; Zaremba; Wojciech; Pachocki; Jakub; Farhi; David, dated 2025-03-14.
- Topics it supports: [[Loop engineering]], [[Agent security]]
- Why you kept it: How does latent/energy monitoring hold up once optimization shapes the monitor itself, and can a monitor be tampered with or bypassed?
- Link: <https://arxiv.org/abs/2503.11926>

---

Computer Science > Artificial Intelligence
  [Submitted on 14 Mar 2025]
Title:Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation
View PDF HTML (experimental)
            Abstract:Mitigating reward hacking--where AI systems misbehave due to flaws or misspecifications in their learning objectives--remains a key challenge in constructing capable and aligned models. We show that we can monitor a frontier reasoning model, such as OpenAI o3-mini, for reward hacking in agentic coding environments by using another LLM that observes the model's chain-of-thought (CoT) reasoning. CoT monitoring can be far more effective than monitoring agent actions and outputs alone, and we further found that a LLM weaker than o3-mini, namely GPT-4o, can effectively monitor a stronger model. Because CoT monitors can be effective at detecting exploits, it is natural to ask whether those exploits can be suppressed by incorporating a CoT monitor directly into the agent's training objective. While we show that integrating CoT monitors into the reinforcement learning reward can indeed produce more capable and more aligned agents in the low optimization regime, we find that with too much optimization, agents learn obfuscated reward hacking, hiding their intent within the CoT while still exhibiting a significant rate of reward hacking. Because it is difficult to tell when CoTs have become obfuscated, it may be necessary to pay a monitorability tax by not applying strong optimization pressures directly to the chain-of-thought, ensuring that CoTs remain monitorable and useful for detecting misaligned behavior.
    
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
