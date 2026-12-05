---
title: "SWE-Bench Verified"
---

SWE-Bench Verified is a benchmark used to measure agent pass rates on software-engineering tasks.

**Type:** Dataset  
**Also called:** SWE-Bench, SWE-bench-verified  
**Mentioned in:** 10 notes

## Notes that mention it

- [[Evergreen Notes/agents-discover-solutions-but-rarely-act-on-them|Agents discover solutions but rarely act on them]] — "over 96 percent of SWE-Bench no-interaction cases show the reasoning never mentioning the solution at all."
- [[Evergreen Notes/capability-evals-climb-regression-suites-hold-the-line|Capability evals climb; regression suites hold the line]] — "citing SWE-Bench Verified rising from 30% to above 80%"
- [[Evergreen Notes/first-mistake-localization-is-the-missing-signal-in-reliability-aware-evals|First-mistake localization is the missing signal in reliability-aware evals]] — "SWE-Bench Verified from 75.6% to 78.0%"
- [[Evergreen Notes/harness-evolution-makes-the-harness-itself-the-optimization-target|Harness evolution makes the harness itself the optimization target]] — "a frozen harness transfers to SWE-bench-verified"
- [[Evergreen Notes/harness-evolution-gains-decompose-into-shortcuts-compute-and-small-residual-transfer|Harness-evolution gains decompose into shortcuts, compute, and small residual transfer]] — "SWE-bench Verified is where evolution produces the most faithful gains, mainly for weaker executors with headroom."
- [[Evergreen Notes/long-horizon-agents-need-agent-initiated-context-management-not-just-bigger-windows|Long-horizon agents need agent-initiated context management, not just bigger windows]] — "ACM-Post-Trained improves a 9B model by 27% on BrowseComp-Plus, 16% on DeepSearchQA, and 8% on SWE-Bench Verified over ReAct"
- [[Source Notes/notes-on-acm-agentic-context-management-for-long-horizon-tasks|Notes on: ACM: Agentic Context Management for Long Horizon Tasks]] — "lifting Qwen3.5-9B by 27% on BrowseComp-Plus, 16% on DeepSearchQA, and 8% on SWE-Bench Verified over the ReAct baseline"
- [[Source Notes/notes-on-agents-explore-but-agents-ignore-llms-lack-environmental-curiosity|Notes on: Agents Explore but Agents Ignore: LLMs Lack Environmental Curiosity]] — "On SWE-Bench, discovery reaches 53.4-98.2% while interaction stays in the 5.9-17.4% band."
- [[Source Notes/notes-on-swe-mem-and-the-case-for-learned-compaction-what-adaptive-memory-management-means-for|Notes on: SWE-MeM and the Case for Learned Compaction: What Adaptive Memory Management Means for Codex CLI Sessions]] — "On SWE-Bench Verified with a 32K budget"
- [[Evergreen Notes/proactive-selective-compaction-beats-fixed-thresholds-on-cache-reuse|Proactive selective compaction beats fixed thresholds on cache reuse]] — "reaches 60.2% resolve on SWE-Bench Verified at 32K"

## Relations

- measured by [[Entities/Metric/discovery|discovery]] — "On SWE-Bench, discovery reaches 53.4-98.2% while interaction stays in the 5.9-17.4% band." ([[Source Notes/notes-on-agents-explore-but-agents-ignore-llms-lack-environmental-curiosity|Notes on: Agents Explore but Agents Ignore: LLMs Lack Environmental Curiosity]])
- measured by [[Entities/Metric/interaction-1|interaction@1]] — "On SWE-Bench, interaction@1 increases from 0.78% to 17.42%." ([[Source Notes/notes-on-agents-explore-but-agents-ignore-llms-lack-environmental-curiosity|Notes on: Agents Explore but Agents Ignore: LLMs Lack Environmental Curiosity]])
- used to evaluate [[Entities/Tool/4b-verifier|4B verifier]] — "A small 4B verifier trained on human-labeled first-mistake annotations beats those judges and, used at test time to select among candidate trajectories, lifts Terminal-Bench 2.0 success from 81.8% to 90.2% and SWE-Bench Verified from 75.6% to 78.0%" ([[Evergreen Notes/first-mistake-localization-is-the-missing-signal-in-reliability-aware-evals|First-mistake localization is the missing signal in reliability-aware evals]])
- used to evaluate [[Entities/Method/acm-post-trained|ACM-Post-Trained]] — "ACM-Post-Trained improves a 9B model by 27% on BrowseComp-Plus, 16% on DeepSearchQA, and 8% on SWE-Bench Verified over ReAct" ([[Evergreen Notes/long-horizon-agents-need-agent-initiated-context-management-not-just-bigger-windows|Long-horizon agents need agent-initiated context management, not just bigger windows]])
- used to evaluate [[Entities/Method/acm-post-trained|ACM-Post-Trained]] — "ACM-Post-Trained improves Qwen3.5-9B by 27% relative on BrowseComp-Plus, 16% on DeepSearchQA, and 8% on SWE-Bench Verified over ReAct" ([[Source Notes/notes-on-acm-agentic-context-management-for-long-horizon-tasks|Notes on: ACM: Agentic Context Management for Long Horizon Tasks]])
- used to evaluate [[Entities/Method/learned-policy|learned policy]] — "The learned policy, proactive triggers plus selective span compression, reaches 60.2% resolve on SWE-Bench Verified at 32K" ([[Evergreen Notes/proactive-selective-compaction-beats-fixed-thresholds-on-cache-reuse|Proactive selective compaction beats fixed thresholds on cache reuse]])
- used to evaluate [[Entities/Method/llm-as-a-judge|LLM-as-a-judge]] — "LLM-as-a-judge analysis shows deliberate rejection occurs in zero cases; on SWE-Bench, no-acknowledgment rates exceed 96%" ([[Source Notes/notes-on-agents-explore-but-agents-ignore-llms-lack-environmental-curiosity|Notes on: Agents Explore but Agents Ignore: LLMs Lack Environmental Curiosity]])
- used to evaluate [[Entities/Tool/qwen3-4b-instruct-2507|Qwen3-4B-Instruct-2507]] — "SWE-bench Verified is where evolution produces the most faithful gains, mainly for weaker executors with headroom. The validation-selected Qwen3-4B-Instruct-2507 harness lifts held-out test from 4% to 22%" ([[Evergreen Notes/harness-evolution-gains-decompose-into-shortcuts-compute-and-small-residual-transfer|Harness-evolution gains decompose into shortcuts, compute, and small residual transfer]])
- used to evaluate [[Entities/Tool/qwen3.5-4b|Qwen3.5-4B]] — "lifting Qwen3.5-9B by 27% on BrowseComp-Plus, 16% on DeepSearchQA, and 8% on SWE-Bench Verified over the ReAct baseline" ([[Source Notes/notes-on-acm-agentic-context-management-for-long-horizon-tasks|Notes on: ACM: Agentic Context Management for Long Horizon Tasks]])
- used to evaluate [[Entities/Method/swe-mem|SWE-MeM]] — "On SWE-Bench Verified with a 32K budget, threshold-based compression doubles total token usage (about 203.9% of baseline) and reduces resolve rates, while SWE-MeM achieves the highest resolve rate with fewer total tokens than the uncompressed baseline." ([[Source Notes/notes-on-swe-mem-and-the-case-for-learned-compaction-what-adaptive-memory-management-means-for|Notes on: SWE-MeM and the Case for Learned Compaction: What Adaptive Memory Management Means for Codex CLI Sessions]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
