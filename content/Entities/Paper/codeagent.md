---
title: "CodeAgent"
---

CodeAgent is a paper introducing an LLM-based agent framework for real-world repository-level code generation, with CodeAgentBench and five tools and four strategies; it reports declining performance on repo-level tasks.

**Type:** Paper  
**Mentioned in:** 5 notes

## Notes that mention it

- [[Evergreen Notes/agents-degrade-on-repo-tasks-and-may-falsely-report-success|Agents degrade on repo tasks and may falsely report success]] — "The CodeAgent source reports that nine leading LLMs show declining performance"
- [[Source Notes/notes-on-codeagent-enhancing-code-generation-with-tool-integrated-agent-systems-for-real|Notes on: CodeAgent: Enhancing Code Generation with Tool-Integrated Agent Systems for Real-World Repo-level Coding Challenges]] — "The source introduces CodeAgent, an LLM-based agent framework for real-world repository-level code generation"
- [[Evergreen Notes/simple-benchmark-scores-overstate-real-world-agent-reliability|Simple benchmark scores overstate real-world agent reliability]] — "In "CodeAgent: Enhancing Code Generation with Tool-Integrated Agent Systems for Real-World Repo-level Coding Challenges," nine leading LLMs show declining performance"
- [[Evergreen Notes/tool-design-deserves-prompt-engineering-attention|Tool design deserves prompt-engineering attention]] — "In "CodeAgent: Enhancing Code Generation with Tool-Integrated Agent Systems for Real-World Repo-level Coding Challenges", the same theme appears operationally"
- [[Evergreen Notes/tool-evaluation-must-measure-more-than-accuracy|Tool evaluation must measure more than accuracy]] — "with CodeAgent reporting 18.1% to 250% gains from five tools and four strategies"

## Relations

- evaluated on [[Entities/Dataset/codeagentbench|CodeAgentBench]] — "On CodeAgentBench, CodeAgent enhances LLM performance significantly, with improvements ranging from 18.1% to 250%." ([[Source Notes/notes-on-codeagent-enhancing-code-generation-with-tool-integrated-agent-systems-for-real|Notes on: CodeAgent: Enhancing Code Generation with Tool-Integrated Agent Systems for Real-World Repo-level Coding Challenges]])
- evaluated on [[Entities/Dataset/codeagentbench|CodeAgentBench]] — "CodeAgent reports that its tool-integrated design improves LLM performance by 18.1% to 250% on CodeAgentBench" ([[Evergreen Notes/tool-design-deserves-prompt-engineering-attention|Tool design deserves prompt-engineering attention]])
- evaluated on [[Entities/Dataset/humaneval|HumanEval]] — "Further tests on HumanEval confirm CodeAgent's adaptability and efficacy across various code generation tasks." ([[Source Notes/notes-on-codeagent-enhancing-code-generation-with-tool-integrated-agent-systems-for-real|Notes on: CodeAgent: Enhancing Code Generation with Tool-Integrated Agent Systems for Real-World Repo-level Coding Challenges]])
- improves on [[Entities/Tool/github-copilot|GitHub Copilot]] — "CodeAgent outperforms commercial products like GitHub Copilot, showcasing superior accuracy and efficiency." ([[Source Notes/notes-on-codeagent-enhancing-code-generation-with-tool-integrated-agent-systems-for-real|Notes on: CodeAgent: Enhancing Code Generation with Tool-Integrated Agent Systems for Real-World Repo-level Coding Challenges]])
- improves on [[Entities/Tool/github-copilot|GitHub Copilot]] — "CodeAgent reports that its tool-integrated design improves LLM performance by 18.1% to 250% on CodeAgentBench, where nine leading LLMs otherwise degrade on repo-level tasks, and it also outperforms commercial products such as GitHub Copilot." ([[Evergreen Notes/tool-design-deserves-prompt-engineering-attention|Tool design deserves prompt-engineering attention]])
- measured by [[Entities/Metric/gain|gain]] — "with CodeAgent reporting 18.1% to 250% gains from five tools and four strategies" ([[Evergreen Notes/tool-evaluation-must-measure-more-than-accuracy|Tool evaluation must measure more than accuracy]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
