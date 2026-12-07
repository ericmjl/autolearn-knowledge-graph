---
type: "evergreen"
title: "Coordination pays only below the 45% saturation line"
created_at: "2026-12-07T20:09:44Z"
updated_at: "2026-12-07T20:09:44Z"
inputs: ["notes-on-why-your-multi-agent-ai-system-keeps-failing-and-what-the-research-actually-says-mark", "task-properties-not-agent-count-decide-when-multi-agent-complexity-pays"]
provenance_urls: ["https://marklaursen.com/blog/why-your-multi-agent-ai-system-keeps-failing", "https://research.google/blog/towards-a-science-of-scaling-agent-systems-when-and-why-agent-systems-work/", "https://blog.anthropic.com/building-effective-agents", "https://arxiv.org/abs/2407.01502", "https://www.media.mit.edu/publications/capable-language-models-can-outgrow-the-benefits-of-collaboration/"]
refutation_status: "untested"
answers_questions: ["Does multi-agent coordination help at all once the single-agent baseline is above the ~45% capability-saturation threshold, or is coordination dead weight past that point?"]
---

# Coordination pays only below the 45% saturation line

Agent synthesis

Coordination pays only below the 45% saturation line. Above the line, the overhead of inter-agent communication and conflict resolution runs away past the gains; below it, coordination pays. The mechanism is a measured baseline: the right number of agents follows the task shape and the single-agent score, not the org chart.

According to [[notes-on-why-your-multi-agent-ai-system-keeps-failing-and-what-the-research-actually-says-mark|the new source note]], 1,642 execution traces across seven frameworks show failure rates from 41% to 86.7%, with coordination breakdowns at 36.9% the largest single category. Tasks with 16 or more tools carry the strongest predictor in the model, a 57% larger effect than the next variable. Independent agents amplify errors 17.2x, centralized coordination contains them to 4.4x. Agent economics saturate fast: three optimized agents beat seven, pruning from seven to four improved performance while cutting token costs 52.9-67.8%, and gains plateau beyond three or four agents. Parallelizable domains like research and financial analysis gain up to 80.9% over single-agent baselines, while sequential reasoning degrades 39-70%.

That sharpens the broader rule in [[task-properties-not-agent-count-decide-when-multi-agent-complexity-pays|task properties, not agent count]]: the boundary is set by the task shape and the measured baseline, not by a default agent count. The cost of getting the decision wrong is failure, amplification, and dead agents. Split only when the task parallelizes with the baseline below the line, and only for a good reason: persistent state, adversarial review, structured handoffs, or a different model.

Measure the single-agent baseline first; split only below the line; cap coordination at three or four agents with a central router.

## Where it comes from

- [[notes-on-why-your-multi-agent-ai-system-keeps-failing-and-what-the-research-actually-says-mark|Why Your Multi-Agent AI System Keeps Failing (And What the Research Actually Says) — Mark Laursen]]

## What this builds on

- [[task-properties-not-agent-count-decide-when-multi-agent-complexity-pays|Task properties, not agent count, decide when multi-agent complexity pays]]
