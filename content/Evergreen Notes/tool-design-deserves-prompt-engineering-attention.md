---
type: "evergreen"
title: "Tool design deserves prompt-engineering attention"
created_at: "2026-11-21T03:02:24Z"
updated_at: "2026-11-21T03:02:24Z"
inputs: ["notes-on-building-effective-agents-anthropic", "notes-on-codeagent-enhancing-code-generation-with-tool-integrated-agent-systems-for-real"]
provenance_urls: ["https://blog.anthropic.com/building-effective-agents", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
created: "2026-11-21T03:02:24Z"
date: "2026-11-21"
---
Agent synthesis

Tool definitions need the same prompt-engineering attention as prompts, and tool-integrated agents need optimized tool-use strategies. In "Building effective agents (Anthropic)", tool design is treated as a first-class concern: tool definitions should be easy for the model to write, documented like docstrings, tested, and poka-yoke'd (for example, by requiring absolute filepaths), and the post stresses careful tool and agent-computer interface (ACI) design alongside transparency and simplicity. In "CodeAgent: Enhancing Code Generation with Tool-Integrated Agent Systems for Real-World Repo-level Coding Challenges", the same theme appears operationally: the framework integrates five programming tools for information retrieval, code symbol navigation, and code testing, and implements four agent strategies to optimize how those tools are used. The evidence shows that this optimization pays off. Anthropic's post argues that agents should gain ground truth from tool results or code execution each step, use stopping conditions, and be tested extensively in sandboxed environments, since agentic systems trade latency and cost for performance. CodeAgent reports that its tool-integrated design improves LLM performance by 18.1% to 250% on CodeAgentBench, where nine leading LLMs otherwise degrade on repo-level tasks, and it also outperforms commercial products such as GitHub Copilot. Together, the two sources show that tool design is not a peripheral implementation detail: the quality of tool definitions and the strategy for using them jointly determine whether an agentic system performs well, which neither source states alone.

## Where it comes from

- [[notes-on-building-effective-agents-anthropic|Building effective agents (Anthropic)]]
- [[notes-on-codeagent-enhancing-code-generation-with-tool-integrated-agent-systems-for-real|CodeAgent: Enhancing Code Generation with Tool-Integrated Agent Systems for Real-World Repo-level Coding Challenges]]

## What this builds on

- None yet.

## Referenced by

- Extended by [[tool-definitions-are-a-three-layer-problem-discovery-execution-and-invocation|Tool definitions are a three-layer problem: discovery, execution, and invocation]]: Note A explicitly builds on Note B's qualitative rule by adding a quantitative three-layer stack and measured token/accuracy effects.
- Extended by [[tool-evaluation-must-measure-more-than-accuracy|Tool evaluation must measure more than accuracy]]: Note A builds on Note B's claim about tool definitions and joint use strategies, adding a new evaluation condition: measure runtime, call counts, tokens, errors, and verifier-checked outcomes beyond accuracy.

## Entities mentioned

- [[Entities/Concept/agent-computer-interface|agent-computer interface (ACI)]] (Concept)
- [[Entities/Concept/poka-yoke|poka-yoke]] (Concept)
- [[Entities/Concept/tool-definitions|Tool definitions]] (Concept)
- [[Entities/Method/prompt-engineering|prompt-engineering]] (Method)
- [[Entities/Tool/github-copilot|GitHub Copilot]] (Tool)
- [[Entities/Dataset/codeagentbench|CodeAgentBench]] (Dataset)
- [[Entities/Paper/building-effective-agents|Building effective agents]] (Paper)
- [[Entities/Paper/codeagent|CodeAgent]] (Paper)
- [[Entities/Organization/anthropic|Anthropic]] (Organization)
