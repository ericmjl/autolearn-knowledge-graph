---
type: "evergreen"
title: "Graph-structured trajectory evaluation exposes what binary success hides"
created_at: "2026-12-13T18:14:03Z"
updated_at: "2026-12-13T18:14:03Z"
inputs: ["notes-on-webgrapheval-multi-turn-trajectory-evaluation-for-web-agents-using-graph-representation", "production-trajectory-evaluation-stacks-deterministic-and-llm-judges"]
provenance_urls: ["https://arxiv.org/html/2510.19205", "https://cresta.com/blog/how-cresta-grades-its-agents-evaluators-in-an-llm-world", "https://arxiv.org/html/2512.20798v1", "https://arxiv.org/html/2605.29442v1", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/"]
refutation_status: "untested"
answers_questions: ["How do teams apply trajectory-level grading with deterministic checks plus LLM judges to non-bash environments like web or multi-agent trajectories, where the transcript is not a terminal log?"]
---

# Graph-structured trajectory evaluation exposes what binary success hides

Agent synthesis

Binary success rates and single reference trajectories leave the structure of agent behavior invisible. Graph-structured trajectory evaluation restores that structure for environments where the transcript is not a terminal log, such as web and multi-agent runs, by aggregating the population of trajectories into one weighted action graph. In [[notes-on-webgrapheval-multi-turn-trajectory-evaluation-for-web-agents-using-graph-representation|the WebGraphEval source]], actions are canonicalized with an LLM, merged by a 0.9 normalized edit-distance threshold, and edges are classified as traps, critical paths, or bottlenecks.

The production counterpart comes from [[production-trajectory-evaluation-stacks-deterministic-and-llm-judges|the production trajectory note]]: deterministic checks (Tool Match, Article Match, Variable Match) paired with LLM judges and human-in-the-loop calibration on each run. Per-trajectory grading grades what happened on this run; population-level graphing grades how agents get there across all of them. According to [[notes-on-webgrapheval-multi-turn-trajectory-evaluation-for-web-agents-using-graph-representation|the WebGraphEval source]], across six web agents only 29 of 761 shared tasks were solved universally (3.8%), 13.0% failed universally, and the rest showed mixed outcomes; 89% of successful trajectories start with similar initial sequences, while 37% of failed trajectories terminate prematurely. UI-TARS reaches 82.0% action necessity with a 38.7% success rate, and IBM CUGA reaches 80.6% necessity with a 59.0% success rate, so focused action sequences and high success are not the same thing.

Run the deterministic and judge layers per trajectory, then build the graph and read the population before trusting a success number. In [[notes-on-webgrapheval-multi-turn-trajectory-evaluation-for-web-agents-using-graph-representation|the WebGraphEval source]], necessity rises from 68% on first attempts to over 83% after ten attempts, reaches 84.3% in the first three steps, and drops to 71.2% after step ten, so detours hide in trajectories that pass every per-trajectory check. Watch step inflation (average 2.14x) and per-type necessity (Type 82.0%, Select 79.7%, Click 78.2%, other 70.2%) next to the success rate, and treat a high-necessity, low-success profile as evidence of decision failures, not of wasted effort.

## Where it comes from

- [[notes-on-webgrapheval-multi-turn-trajectory-evaluation-for-web-agents-using-graph-representation|WebGraphEval: Multi-Turn Trajectory Evaluation for Web Agents using Graph Representation]]

## What this builds on

- [[production-trajectory-evaluation-stacks-deterministic-and-llm-judges|Production trajectory evaluation stacks deterministic and LLM judges]]
