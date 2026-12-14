---
type: "evergreen"
title: "Evaluate coordination separately from base-task competence, not as one aggregate"
created_at: "2026-12-14T20:10:48Z"
updated_at: "2026-12-14T20:13:52Z"
inputs: ["notes-on-benchmarking-open-ended-multi-agent-coordination-in-language-agents", "focused-agents-outperform-tool-heavy-monoliths"]
provenance_urls: ["https://arxiv.org/html/2606.08340", "https://blog.langchain.dev/langgraph-multi-agent-workflows/", "https://en.wikipedia.org/wiki/Multi-agent_system"]
refutation_status: "untested"
answers_questions: ["How should multi-agent systems be evaluated when the failure lives in cross-agent coordination rather than inside any single agent?"]
---

# Evaluate coordination separately from base-task competence, not as one aggregate

Agent synthesis

Coordination is a distinct shortfall that a single aggregate score hides. A multi-agent team can score high on base progress while contributing nothing coordinated, so the two halves need separate axes.

According to [[notes-on-benchmarking-open-ended-multi-agent-coordination-in-language-agents|the alem source]], GPT-5.4-High reaches the second-highest base-task score across difficulties (14.1%, 10.0%, 11.8%) yet lands at 7.0%, 4.0%, and 4.2% coordination reward, below smaller models on the hardest setting, while Gemini-3.1-Pro-High pairs 13.8% base progress with 17.5% coordination reward. A single difficulty scalar varies coordination demands on an unchanged world layout, and aggregate totals stay flat near 6% across Easy, Medium, and Hard: the missing ingredient is coordination conversion, since most models never advance past Basic achievements.

Separate prompts, LLMs, and tools pay off because each agent is evaluated and improved on its own, according to [[focused-agents-outperform-tool-heavy-monoliths|the focused-agents evergreen]]. The measurement corollary is missing: report base progress and coordination reward on separate axes, because a single aggregate hides the gap that decomposition is supposed to close. In [[notes-on-benchmarking-open-ended-multi-agent-coordination-in-language-agents|the alem source]], GPT-5.4-High's strong base score never translates into coordinated progress while Gemini-3.1-Pro-High's modest base score pairs with high coordination reward.

Evaluate multi-agent systems with separated base and coordination scores per difficulty, track the gap as the signal that a change is or is not buying coordination, and keep the aggregate as a summary of last resort.

## Where it comes from

- [[notes-on-benchmarking-open-ended-multi-agent-coordination-in-language-agents|Benchmarking Open-Ended Multi-Agent Coordination in Language Agents]]

## What this builds on

- [[focused-agents-outperform-tool-heavy-monoliths|Focused agents outperform tool-heavy monoliths]]
