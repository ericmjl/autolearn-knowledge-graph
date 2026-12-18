---
type: "raw-source"
title: "Agent Benchmark Leaderboard 2026: AgentBench, SWE-bench, GAIA"
url: "https://benchmarkingagents.com/for-production-monitoring/"
url_aliases: []
url_sha256: "4d84ad6bf4a3e6df"
fetched_at: "2026-12-18T05:02:36Z"
fetch_status: "ok"
added: "2026-12-18T05:02:36Z"
---

# Agent Benchmark Leaderboard 2026: AgentBench, SWE-bench, GAIA

- What this is: Web page from benchmarkingagents.com, by Oliver Wakefield-Smith, dated 2026-04-21.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: Drift-signal thresholds and sampling strategy for shadow-set intake (question id 2)
- Link: <https://benchmarkingagents.com/for-production-monitoring/>

---

Monitoring LLMs and Agents in Production - Online Eval, Drift, Cost-per-Correct
Offline evaluation (before you ship) is the gating step. Online monitoring (after you ship) is the ongoing practice that catches regressions, drift, and unexpected failures that offline eval missed. Most teams have some offline eval. Very few have systematic online monitoring. This guide covers both and explains why you need both.
Offline Eval vs Online Monitoring
Offline Evaluation
Run against a static golden dataset before shipping. Tells you: is this version better than the previous version on the tasks I care about? Gates releases.
- - Fixed, versioned dataset
- - Deterministic (run twice, same result)
- - Cheap to run (controlled environment)
- - Does not capture production distribution shift
Online Monitoring
Run continuously against a sample of live production traffic. Tells you: is quality holding in production, with real user queries, after deployment?
- - Real user queries (unpredictable)
- - Sampled (1-5% is typical)
- - Catches distribution drift
- - Catches model provider updates
What to Monitor
Quality (LLM-as-judge on sampled traces)
Tool: Arize, Langfuse, LangSmith, HoneyHive
Sample 1-5% of production calls. Run your faithfulness + relevancy judge on the sampled responses. Track the distribution over time. A drop in mean faithfulness of 5%+ relative to the previous 7 days is a regression signal worth investigating.
Latency (p50, p95, p99)
Tool: Any APM tool + model provider metrics
p50 latency matters for user experience. p95 and p99 matter for reliability - tail latency is where models fail users. Track separately for TTFT (time to first token, for streaming) and total response time. An LLM that averages 800ms but hits 10s at p99 is worse than it appears on median.
Cost (per request, per user, per feature)
Tool: Model provider dashboards + FinOps tool
Token usage translates directly to cost. Track cost per call by feature, user segment, and model. Unexpected cost spikes often indicate prompt injection, infinite loops in agent workflows, or a change in user query distribution (users asking longer questions).
Drift (input distribution + output distribution)
Tool: Arize, Langfuse (embedding features)
Input drift: are users asking different types of questions than before? Track query embedding centroids over time. A shift in mean embedding indicates the user population or task distribution is changing. Output drift: are response lengths, tones, or refusal rates changing? Can indicate model provider side updates.
User signals (thumbs-down, retry, abandon)
Tool: Your product analytics tool
The ground truth of user satisfaction. A 5% thumbs-down rate on a feature that had 2% thumbs-down last week is a strong signal. Track these as leading indicators - they move before quality metrics because users notice problems before your automated evaluation does.
Sampling Strategy
You cannot LLM-as-judge every production request. At 100,000 daily calls, judging every call at $0.002 per judge call costs $200/day - $73,000/year - to monitor a single feature. Sample instead. Standard starting point: 1-5% random sample.
Random sampling is a starting point, not an optimum. Weight sampling toward high-signal events:
- Premium users or high-value accounts: failures here have higher business impact. Sample at 10-20% for this segment.
- Error signals: calls that triggered a retry, an error code, or a response length below a threshold. Sample at 100% for these.
- High-cost calls: calls with token counts in the top 10%. These are expensive and often involve complex prompts where quality is harder to maintain.
- New features or recently changed prompts: sample at higher rate (5-10%) for the first 7 days after a change, then drop to steady-state.
A well-weighted 2% sample often provides better signal quality than a random 5% sample because it concentrates evaluation budget on high-risk, high-value events.
Cost-per-Correct-Answer
This is the most underused metric in LLM evaluation. A model that is more accurate but costs several times more per call is often not worth it. The formula: (accuracy) / (cost per call). Higher is better. The right answer is task-specific, so build this table for your own workload rather than relying on a generic ranking.
To compute it, measure each candidate model's accuracy on your own labelled eval set, then multiply each model's per-token API price by your average input and output token counts to get cost per call. Divide cost per call by accuracy to get cost-per-correct-answer. A smaller, cheaper model that is slightly less accurate frequently wins on this metric for high-volume routine tasks; for high-stakes tasks (medical, legal), higher accuracy may justify the cost.
For current API pricing, check each provider's official pricing page. Token prices change frequently, so re-measure when you re-evaluate models.
Drift Detection
Input Drift
Are users asking different types of questions? Track query embedding centroids over time. A shift in embedding space indicates the task distribution is changing. Your offline eval golden dataset may no longer represent real traffic.
Detection: compute the centroid of query embeddings for each rolling 7-day window. Alert when cosine distance between consecutive centroids exceeds a threshold (0.05-0.10 for most applications).
Output Drift
Is the model producing different outputs for the same or similar inputs? This can indicate model provider side updates (even without a version bump, model behavior can change with infrastructure updates).
Detection: maintain a set of fixed “canary” prompts (20-50 examples from your golden dataset) and run them weekly. Track response length distribution, refusal rate, and LLM-as-judge score. Alert on statistically significant changes.
