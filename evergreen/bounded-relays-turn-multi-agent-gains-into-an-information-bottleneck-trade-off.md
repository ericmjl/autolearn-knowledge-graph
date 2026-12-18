---
type: "evergreen"
title: "Bounded relays turn multi-agent gains into an information-bottleneck trade-off"
created_at: "2026-12-18T19:09:33Z"
updated_at: "2026-12-18T19:09:33Z"
inputs: ["notes-on-when-do-multi-agent-systems-help-an-information-bottleneck-perspective", "the-supervisor-pattern-buys-a-legible-interface-not-an-omniscient-record"]
provenance_urls: ["https://www.alphaxiv.org/abs/2607.16133", "https://claude.com/resources/articles/multi-agent-coordination-patterns", "https://en.wikipedia.org/wiki/Multi-agent_system", "https://blog.langchain.dev/langgraph-multi-agent-workflows/"]
refutation_status: "untested"
answers_questions: ["How does the supervisor pattern's information bottleneck affect interdependent multi-agent tasks versus parallel independent ones?"]
---

# Bounded relays turn multi-agent gains into an information-bottleneck trade-off

Agent synthesis

Bounded relays turn multi-agent gains into an information-bottleneck trade-off, and the balance swings with model capability. In [[notes-on-when-do-multi-agent-systems-help-an-information-bottleneck-perspective|the information-bottleneck paper]], single-agent systems hold the full reasoning trace in one shared context while multi-agent systems keep isolated local contexts joined by bounded relay messages; with infinite relay bandwidth any single-agent design can be simulated by a multi-agent one, so the nontrivial advantage of multi-agent design comes only under bounded relays. Compression cuts redundant context but risks dropping task-relevant information, the effective parameter beta sets where the balance lands, and across 18 controlled experiments on five benchmarks and three model scales multi-agent systems helped consistently when relays were near-sufficient, especially for weaker models. The reverse holds at the other end: when relays incur information loss, gains shrink or reverse, especially for stronger models that can already extract useful information from redundant context. In [[the-supervisor-pattern-buys-a-legible-interface-not-an-omniscient-record|the supervisor-pattern note]], the lead agent keeps a legible, condensed view while each subagent holds its own context, so the same bottleneck appears as interdependent-detail loss at the handoff. Use the relay budget where it preserves task-relevant state, and treat model capability as the variable that sets when coordination pays off (see: [[multi-agent-graphs-bottleneck-at-coordination-not-at-decomposition|multi-agent graphs bottleneck at coordination, not at decomposition]]).

## Where it comes from

- [[notes-on-when-do-multi-agent-systems-help-an-information-bottleneck-perspective|When Do Multi-Agent Systems Help? An Information Bottleneck Perspective]]

## What this builds on

- [[the-supervisor-pattern-buys-a-legible-interface-not-an-omniscient-record|The supervisor pattern buys a legible interface, not an omniscient record]]
