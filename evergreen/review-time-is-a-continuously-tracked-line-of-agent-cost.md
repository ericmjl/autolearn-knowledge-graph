---
type: "evergreen"
title: "Review time is a continuously tracked line of agent cost"
created_at: "2026-12-13T01:12:19Z"
updated_at: "2026-12-13T01:12:19Z"
inputs: ["notes-on-measuring-ai-agent-roi-12-metrics-that-actually-matter-in-2026", "the-cost-of-an-agent-includes-review-and-ownership-not-just-its-tokens"]
provenance_urls: ["https://promethium.ai/guides/measuring-ai-agent-roi-12-metrics-2026/", "https://www.minglabs.com/insights/answers/what-does-it-cost-to-run-an-ai-agent-in-production", "https://managed-code.com/blog-post/are-ai-agents-more-expensive-than-humans", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://blog.anthropic.com/building-effective-agents"]
refutation_status: "untested"
answers_questions: ["What does review-time tracking actually look like in practice for the Quarter Rule?"]
---

# Review time is a continuously tracked line of agent cost

Agent synthesis

Review time belongs inside the agent's cost line and on the dashboard, not inside a one-time budget. In [[notes-on-measuring-ai-agent-roi-12-metrics-that-actually-matter-in-2026|the ROI framework]], a single data-analysis query costs $0.15 of model inference, $0.05 of vector-database operations, $0.10 of cloud infrastructure, plus 30 seconds of analyst review at $78 per hour ($0.65), for roughly $0.95 per successful task. In [[the-cost-of-an-agent-includes-review-and-ownership-not-just-its-tokens|the cost note]], runtime, review, and ownership are three lines of the budget, with a Quarter Rule that flags an agent whose review time approaches 25% of the hours it returns.

The difference is one binding detail. In [[the-cost-of-an-agent-includes-review-and-ownership-not-just-its-tokens|the cost note]], review is a budget line with a threshold; in [[notes-on-measuring-ai-agent-roi-12-metrics-that-actually-matter-in-2026|the ROI framework]], review is a baseline property that must be counted the same way before and after deployment. Baseline measurement that counts analyst time while post-deployment measurement counts only agent time is invalid; baselines run at least four weeks over 10-15 representative tasks, and time savings come from time-motion studies rather than employee estimates.

The synthesis is that the Quarter Rule is a flag inside the ROI loop, not the loop itself. Review time and cost per successful task sit on a daily or weekly dashboard, with weekly operational reviews, monthly business reviews, and quarterly strategic reviews; according to [[notes-on-measuring-ai-agent-roi-12-metrics-that-actually-matter-in-2026|the ROI framework]], 5-12% of agent outputs need human correction, and positive ROI arrives at 12-24 months for well-executed deployments. Track the review-time line weekly on the same baseline twice, and read the 25% flag against the trend rather than a single month.

## Where it comes from

- [[notes-on-measuring-ai-agent-roi-12-metrics-that-actually-matter-in-2026|Measuring AI Agent ROI: 12 Metrics That Actually Matter in 2026]]

## What this builds on

- [[the-cost-of-an-agent-includes-review-and-ownership-not-just-its-tokens|The cost of an agent includes review and ownership, not just its tokens]]
