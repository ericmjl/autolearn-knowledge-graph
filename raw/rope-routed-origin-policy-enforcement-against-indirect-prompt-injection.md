---
type: "raw-source"
title: "ROPE: Routed Origin Policy Enforcement against Indirect Prompt Injection"
url: "http://arxiv.org/abs/2608.27496"
url_aliases: []
url_sha256: "ea8628469366636b"
fetched_at: "2026-12-17T07:01:40Z"
fetch_status: "ok"
added: "2026-12-17T07:01:40Z"
---

# ROPE: Routed Origin Policy Enforcement against Indirect Prompt Injection

- What this is: Web page from arXiv.org, by Ma; Xinhang; Xiao; Chaowei; Yeoh; William; Zhang; Ning; Vorobeychik; Yevgeniy, dated 2026-08-27.
- Topics it supports: [[Agent security]]
- Why you kept it: How runtime policy enforcement layers for prompt injection are tested and audited in production, and whether Rego-style runtime policy covers cross-agent tool chains
- Link: <http://arxiv.org/abs/2608.27496>

---

Computer Science > Cryptography and Security
  [Submitted on 27 Aug 2026 (v1), last revised 19 Nov 2026 (this version, v2)]
Title:ROPE: Routed Origin Policy Enforcement against Indirect Prompt Injection
View PDF HTML (experimental)
            Abstract:Tool-using LLM agents execute consequential operations on behalf of users. Because the LLM driving an agent processes trusted user instructions and untrusted content in the same context, agents are vulnerable to indirect prompt injection attacks that induce unintended actions by mixing malicious instructions into benign data. Defenses based on prompting or content detection are easily evaded by paraphrasing attacks, while system-level defenses that constrain tool calls using inferred user intent, or restrict which sources can supply values to sensitive tools, greatly compromise utility. We present ROPE (Routed Origin Policy Enforcement), a defense that greatly improves the utility-security tradeoff by leveraging system roots of trust to create and enforce per-task policies on sensitive tool parameters. Our key insight is that authentication and integrity protection provide a basis for identifying the source of content independently of instructions embedded in it. Before a task unfolds, an LLM router reads only trusted task input to set a provenance rule for each sensitive tool parameter, accounting for the nature of the task and the values and sources the user specified. As the agent works, an origin labeler records where each piece of content came from, using the user's request, platform metadata, and protected record fields as trust anchors. Before any sensitive tool executes, a deterministic verifier requires each of its origin-guarded values to match a value in a source its rule accepts. We show that ROPE provably guarantees parameter value provenance to sensitive tool calls and is immune to paraphrasing attacks. Against eleven defenses on AgentDojo and AgentDyn under static, adaptive, and long-horizon attacks, ROPE exhibits near-perfect security while compromising far less utility than the best baseline defenses. Code and data are available at this https URL.
    
Submission history
From: Xinhang Ma [view email]
[v1] Thu, 27 Aug 2026 01:22:14 UTC (1,249 KB)
[v2] Thu, 19 Nov 2026 17:52:15 UTC (465 KB)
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
