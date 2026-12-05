---
title: "LlamaFirewall: An open source guardrail system for building secure AI agents"
type: "raw-source"
url: "https://arxiv.org/abs/2505.03574"
author: "Chennabasappa, Sahana, Nikolaidis, Cyrus, Song, Daniel, Molnar, David, Ding, Stephanie, Wan, Shengye, Whitman, Spencer, Deason, Lauren, Doucette, Nicholas, Montilla, Abraham, Gampa, Alekhya, De Paola, Beto, Gabi, Dominik, Crnkovich, James, Testud, Jean-Christophe, He, Kat, Chaturvedi, Rashnil, Zhou, Wu, Saxe, Joshua"
publication: "arXiv.org"
published: "2025-05-06"
archived: "2026-12-05T20:01:46Z"
created: "2026-12-05T20:01:46Z"
date: "2026-12-05"
---

> [!quote] Original source
> **Author(s):** Chennabasappa, Sahana, Nikolaidis, Cyrus, Song, Daniel, Molnar, David, Ding, Stephanie, Wan, Shengye, Whitman, Spencer, Deason, Lauren, Doucette, Nicholas, Montilla, Abraham, Gampa, Alekhya, De Paola, Beto, Gabi, Dominik, Crnkovich, James, Testud, Jean-Christophe, He, Kat, Chaturvedi, Rashnil, Zhou, Wu, Saxe, Joshua  
> **Title:** LlamaFirewall: An open source guardrail system for building secure AI agents  
> **Published in:** arXiv.org  
> **Date:** 2025-05-06  
> **Original:** <https://arxiv.org/abs/2505.03574>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-llamafirewall-an-open-source-guardrail-system-for-building-secure-ai-agents|Source note]]
Themes: [[Agent security]]
Why it was archived: On what triggers should per-agent guardrail calibration re-run, and how do teams detect that a guardrail bar has drifted as agent behavior, traffic, or threat models change?

## Archived text

Computer Science > Cryptography and Security

  [Submitted on 6 May 2025]

Title:LlamaFirewall: An open source guardrail system for building secure AI agents

View PDF HTML (experimental)

            Abstract:Large language models (LLMs) have evolved from simple chatbots into autonomous agents capable of performing complex tasks such as editing production code, orchestrating workflows, and taking higher-stakes actions based on untrusted inputs like webpages and emails. These capabilities introduce new security risks that existing security measures, such as model fine-tuning or chatbot-focused guardrails, do not fully address. Given the higher stakes and the absence of deterministic solutions to mitigate these risks, there is a critical need for a real-time guardrail monitor to serve as a final layer of defense, and support system level, use case specific safety policy definition and enforcement. We introduce LlamaFirewall, an open-source security focused guardrail framework designed to serve as a final layer of defense against security risks associated with AI Agents. Our framework mitigates risks such as prompt injection, agent misalignment, and insecure code risks through three powerful guardrails: PromptGuard 2, a universal jailbreak detector that demonstrates clear state of the art performance; Agent Alignment Checks, a chain-of-thought auditor that inspects agent reasoning for prompt injection and goal misalignment, which, while still experimental, shows stronger efficacy at preventing indirect injections in general scenarios than previously proposed approaches; and CodeShield, an online static analysis engine that is both fast and extensible, aimed at preventing the generation of insecure or dangerous code by coding agents. Additionally, we include easy-to-use customizable scanners that make it possible for any developer who can write a regular expression or an LLM prompt to quickly update an agent's security guardrails.
    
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
