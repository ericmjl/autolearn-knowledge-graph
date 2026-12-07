---
type: "source-note"
title: "Notes on: Why Your Multi-Agent AI System Keeps Failing (And What the Research Actually Says) — Mark Laursen"
raw: "why-your-multi-agent-ai-system-keeps-failing-and-what-the-research-actually-says-mark"
url: "https://marklaursen.com/blog/why-your-multi-agent-ai-system-keeps-failing"
created_at: "2026-12-07T20:03:10Z"
updated_at: "2026-12-07T20:03:10Z"
---

# Notes on: Why Your Multi-Agent AI System Keeps Failing (And What the Research Actually Says) — Mark Laursen

- Source: [[why-your-multi-agent-ai-system-keeps-failing-and-what-the-research-actually-says-mark]]
- Link: <https://marklaursen.com/blog/why-your-multi-agent-ai-system-keeps-failing>

## What it says

Mark Laursen's synthesis of multi-agent research: the Google Research scaling study shows most multi-agent systems perform worse than a single agent; failure rates run 41-87% with coordination breakdowns the largest single category; coordination helps only below the ~45% single-agent saturation line and on parallelizable tasks; a thin router plus structured handoffs beats hierarchical boss-agent designs.

## Claims drawn from this source

- **Most multi-agent systems perform worse than a single agent.** The Google Research study (180 configurations, four benchmarks, five architectures, three model families) confirmed that most multi-agent systems perform worse than a single agent doing the same work, measurably and reproducibly.
- **16+ tools is the strongest predictor of multi-agent overhead.** Tasks involving 16 or more tools suffer disproportionately from multi-agent overhead; this was the strongest predictor in the model, with a 57% larger effect than the next strongest variable. Tool confusion, not agent count, is what breaks large-tool domains.
- **Coordination yields diminishing or negative returns above the ~45% single-agent saturation line.** Below roughly 45% single-agent success, coordination helps; above it, communication and conflict-resolution overhead eats the gains. Multi-agent coordination is a solution for tasks genuinely too hard for one agent, not a general-purpose boost.
- **Architecture determines error amplification.** Independent agents amplify errors 17.2x; centralized coordination contains amplification to 4.4x. Fully decentralized swarms without structure are the worst-performing pattern.
- **41-87% of multi-agent runs fail; coordination breakdowns are the largest category.** The MAST study analyzed 1,642 execution traces across seven major frameworks and found failure rates between 41% and 86.7%, with coordination breakdowns at 36.9% the single largest category, followed by specification and other issues at 42.1%.
- **Three optimized agents outperform seven.** DyLAN showed an optimized team of three agents beats a team of seven; pruning from seven to four improved performance while cutting token costs by 52.9-67.8%. Coordination gains plateau beyond 3-4 agents.
- **Parallelizable tasks gain up to 80.9%; sequential reasoning degrades 39-70%.** Google Research measured an 80.9% improvement over single-agent baselines on parallelizable work (research, financial analysis, data enrichment), while every multi-agent variant degraded sequential reasoning by 39-70%.
- **Split only on six criteria, and use a thin router with structured handoffs.** Split work into a separate agent only for persistent private state, 10-15+ tools, parallelizable tasks with single-agent success below 45%, adversarial review dynamics, structured intermediate outputs between phases, or different model capabilities. Orchestration should be a thin router that classifies, selects the graph, and steps back, communicating through a context bus with defined schemas rather than a boss agent relaying free-text messages; MetaGPT's structured handoffs scored 3.9/4 vs ChatDev's unstructured 2.1/4.
