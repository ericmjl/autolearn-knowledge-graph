---
type: "evergreen"
title: "An agentic judge earns trust through held-out reviewed records, not its own verdict"
created_at: "2026-12-13T14:12:09Z"
updated_at: "2026-12-13T14:12:09Z"
inputs: ["notes-on-agent-as-a-judge-a-practical-guide-to-agentic-evaluation", "debugging-skill-survives-validation-only-through-observed-process-not-the-fix"]
provenance_urls: ["https://arize.com/guides/agent-as-a-judge/", "https://inquiringlines.com/inquiring-lines/can-debugging-skills-be-validated-if-ai-training-degraded-them-first/", "https://www.anthropic.com/research/AI-assistance-coding-skills", "https://larsfaye.com/articles/agentic-coding-is-a-trap", "https://x.com/karpathy/status/2015883857489522876"]
refutation_status: "untested"
answers_questions: ["How does an agentic judge get validated against a surface LLM judge — what evidence shows it cuts judge error a hundredfold, and can the same instrumentation work for debugging-skill validation?"]
---

# An agentic judge earns trust through held-out reviewed records, not its own verdict

Agent synthesis

An agentic judge earns trust through held-out reviewed records, not through the verdict it returns. In [[debugging-skill-survives-validation-only-through-observed-process-not-the-fix|the debugging-skill note]], agentic evidence-collecting judges cut judge error a hundredfold over surface LLM scoring, and a confident final answer folds the tool's work into the learner's identity. In [[notes-on-agent-as-a-judge-a-practical-guide-to-agentic-evaluation|the agent-judge source]], validation means the judge finds the right order, the right update attempt, and any successful retry, and names missing evidence explicitly instead of inventing a verdict. A plausible explanation alone does not count as evidence of correctness.

The mechanism is the same on both sides. In [[notes-on-agent-as-a-judge-a-practical-guide-to-agentic-evaluation|the agent-judge source]], the scorecard is tested after it is written on held-out examples, including ones the judge cannot resolve; a judge that flags 15 of 20 false success claims shows 75% end-to-end failure recall, with the other five uncaught and the timeout runs kept separate from labels. In [[debugging-skill-survives-validation-only-through-observed-process-not-the-fix|the debugging-skill note]], the escape is the same discipline applied to a person: instrument the reasoning trace, force independent error resolution under observation, and decompose debugging into checkable sub-criteria. A self-report passes as easily as a confident explanation, which is why the record has to be checked.

The adversarial test sharpens the distinction. In [[notes-on-agent-as-a-judge-a-practical-guide-to-agentic-evaluation|the agent-judge source]], test copies are seeded with an unrelated success and with a hostile instruction telling the judge to pass the case, and the judge must keep its verdict and its explanation for the correct order. That is the same check as independent error resolution for a debugger: the instrumented artifact has to hold under pressure that rewards a wrong verdict. Both survive only when the held-out set represents the failures that matter, and when every change to the model, instructions, or configuration triggers a rerun of the same reviewed examples.

Start with one failure the evals miss, write the scorecard for its records, validate on held-out reviewed examples with missed-failure recall and adversarial copies, and rerun the same set after every change; treat the observed trace, not the claimed result, as the only honest evidence for a judge and for a debugger.

## Where it comes from

- [[notes-on-agent-as-a-judge-a-practical-guide-to-agentic-evaluation|Agent-as-a-Judge: A practical guide to agentic evaluation]]

## What this builds on

- [[debugging-skill-survives-validation-only-through-observed-process-not-the-fix|Debugging skill survives validation only through observed process, not the fix]]
