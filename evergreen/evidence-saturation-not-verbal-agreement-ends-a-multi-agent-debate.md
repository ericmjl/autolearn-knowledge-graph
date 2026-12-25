---
type: "evergreen"
title: "Evidence saturation, not verbal agreement, ends a multi-agent debate"
created_at: "2026-12-25T16:10:57Z"
updated_at: "2026-12-25T16:10:57Z"
inputs: ["notes-on-dissent-breaking-false-consensus-in-multi-agent-debate-via-evidence-grounded-adaptive", "multi-agent-debate-separates-ambiguity-from-misinformation-in-rag"]
provenance_urls: ["https://arxiv.org/html/2612.03780v1", "https://www.alphaxiv.org/abs/2504.13079", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://arxiv.org/abs/2005.11401"]
refutation_status: "untested"
answers_questions: ["How does multi-agent debate converge or terminate, and does it scale to more than three agents or many retrieved documents?"]
---

# Evidence saturation, not verbal agreement, ends a multi-agent debate

Agent synthesis

Evidence saturation, not verbal agreement, ends a multi-agent debate. A single agent cannot adjudicate contradictory sources, and concatenating them into one context produces frequency bias and position bias. In [[multi-agent-debate-separates-ambiguity-from-misinformation-in-rag|the multi-agent debate note]], multi-agent debate is the mechanism that separates legitimate ambiguity from misinformation, and adjudication is a layer apart from the retrieval that supplies the evidence. In [[notes-on-dissent-breaking-false-consensus-in-multi-agent-debate-via-evidence-grounded-adaptive|the Dissent source]], that adjudication gains a process: each agent must ground its argument in evidence and the agents it cites, and the debate stops when evidence stops being novel rather than when the answers agree.

The mechanism refuses two failure modes at once. A minority agent assimilates toward an erroneous majority through sycophancy and conformity, and once that happens, multi-agent debate underperforms single-agent chain-of-thought reasoning. A consensus-based rule keeps the debate until verbal agreement settles, a fixed round budget ignores problem difficulty, and a judge-based stop adds another agent's cost and bias. In the circular three-agent setup with asymmetric context, Isolation-Triggered Steering fires only when an agent changes its answer to diverge from the contextual majority, with at most 25 self-contrastive examples and a fusion of isolation, context, and error directions.

The numbers are concrete. Dissent reaches 72.98 on CSQA against a fixed-round baseline of 65.78, and 24.40 on LIAR-Raw against 20.60, and it stops adaptively before the five-round limit in most cases while consensus termination falls back to full-trajectory voting about 12 percentage points more often at lower accuracy. Retrieval supplies the evidence; adjudication is a separate layer (see: [[multi-agent-debate-separates-ambiguity-from-misinformation-in-rag|grounding is necessary but not sufficient]]). The reader should gate a debate on novel evidence, keep the patience window small, and treat verbal agreement as a symptom rather than a stopping rule.

## Where it comes from

- [[notes-on-dissent-breaking-false-consensus-in-multi-agent-debate-via-evidence-grounded-adaptive|Dissent: Breaking False Consensus in Multi-Agent Debate via Evidence-Grounded Adaptive Control]]

## What this builds on

- [[multi-agent-debate-separates-ambiguity-from-misinformation-in-rag|Multi-agent debate separates ambiguity from misinformation in RAG]]
