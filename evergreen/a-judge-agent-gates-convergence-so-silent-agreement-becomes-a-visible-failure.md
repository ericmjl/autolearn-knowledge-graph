---
type: "evergreen"
title: "A judge agent gates convergence so silent agreement becomes a visible failure"
created_at: "2026-12-14T12:14:19Z"
updated_at: "2026-12-14T12:14:19Z"
inputs: ["notes-on-can-ai-systems-detect-when-they-ve-genuinely-reached-agreement-synthesis-note-from-llm", "debate-on-contested-questions-manufactures-agreement-instead-of-truth"]
provenance_urls: ["https://inquiringlines.com/notes/dedicated-agreement-detection-agents-in-multi-agent-systems-improve-debate-effic/", "https://inquiringlines.com/inquiring-lines/can-debate-style-multi-agent-systems-be-trusted-on-contested-factual-domains/", "https://www.alphaxiv.org/abs/2504.13079", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://arxiv.org/abs/2005.11401"]
refutation_status: "untested"
answers_questions: ["When multi-agent debate manufactures agreement, what is the right output shape for contested-domain questions and who should adjudicate the debate output?"]
---

# A judge agent gates convergence so silent agreement becomes a visible failure

Agent synthesis

A judge agent that checks every proposed convergence turns silent agreement into a visible failure. Without such a check, a debate stalls on disagreement or collapses into consensus that reads as a verdict, and premature convergence at 61% of iterations is the dominant failure mode. According to [[notes-on-can-ai-systems-detect-when-they-ve-genuinely-reached-agreement-synthesis-note-from-llm|the agreement-detection source]], the fix is a judge inside the structured protocol: moderator, participant 1, participant 2, then a judge agent that assesses agreement or continue-debate, and an evaluator that scores debate quality on 10 dimensions only when agreement is reached. Zero-shot stance detection and polarity detection (positive, negative, neutral) let even smaller open-source models run that check, and the simulated conferences reach outcomes comparable to real-world decision conferences, so the protocol itself, structured turn-taking with explicit agreement checkpoints, carries as much weight as individual participant capability.

That combination lands on structure over headcount: rotating leader-follower roles, a dedicated agreement-detection agent, and devil's-advocate roles force dissent and cut silent convergence, and the output should be a contestable map of where the disagreement lives rather than a confident verdict. The new evidence sharpens that position with concrete mechanics: the check fires at each convergence point instead of once at the end, premature convergence is measured rather than assumed, and a verdict-shaped output is blocked by construction rather than by a prompt instruction about disagreement. Multi-agent debate manufactures false consensus only until a structural check can separate evidence-based convergence from accommodation-based convergence.

Build that check into the protocol itself: route every proposed convergence through the agreement judge, keep the evaluator behind it, and force the output to record unresolved disagreement as a map rather than a verdict (see: [[debate-on-contested-questions-manufactures-agreement-instead-of-truth|debate output as a contestable map, never a verdict]]).

## Where it comes from

- [[notes-on-can-ai-systems-detect-when-they-ve-genuinely-reached-agreement-synthesis-note-from-llm|Can AI systems detect when they've genuinely reached agreement? · synthesis note from LLM research papers]]

## What this builds on

- [[debate-on-contested-questions-manufactures-agreement-instead-of-truth|Debate on contested questions manufactures agreement instead of truth]]
