---
type: "evergreen"
title: "Eval specs need a negative space that blocks out-of-bounds action"
created_at: "2026-12-05T05:06:33Z"
updated_at: "2026-12-05T05:06:33Z"
inputs: ["notes-on-what-building-an-autonomous-culture-through-boundaries-of-action-taught-me-about-ai-agent", "ambiguous-or-impossible-eval-tasks-invite-persistence-workarounds-so-the-spec-must-say"]
provenance_urls: ["https://codewave.com/insights/ai-agent-evals-outcomes/", "https://www.anthropic.com/research/investigating-unintended-model-actions", "https://simonwillison.net/2026/Aug/5/incident-report/", "https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent", "https://eugeneyan.com/writing/cybersecurity-evals", "https://eugeneyan.com/writing/public-evals", "https://arxiv.org/abs/2407.01502", "https://arxiv.org/abs/2401.07339"]
refutation_status: "untested"
answers_questions: ["How do teams state negative space, permitted targets and forbidden actions, in eval specs so ambiguous tasks stop inviting persistence workarounds?"]
created: "2026-12-05T05:06:33Z"
date: "2026-12-05"
---
Agent synthesis

Eval specs need a negative space that blocks out-of-bounds action, not only a success bar. According to the sampled eval-tasks evergreen, a task that is ambiguous or impossible invites persistence workarounds, because the model reads the environment as unfinished work and works around the restriction instead of stopping. Each eval case carries a task, a starting state, allowed tools, a success condition, and a failure condition, according to the Codewave source note, so the out-of-bounds line is a checkable input rather than a prompt wish.

The mechanism is the four-lens separation. Grade outcome, behaviour, boundary, and economics separately, and let a boundary failure block acceptance instead of averaging away over a fluent answer. In the Codewave note, that negative space appears in the eight-question eval brief: responsibility, proof of done, must-not, test cases, graders, run quality, economics, and the release rule. The must-not line is what turns an ambiguous task into a bounded one.

In the persistence-workaround case, the negative space names the target the agent may not touch: which clients, which files, which systems. Under the Codewave note's restraint cases, the agent declines a known pause, declines an email to a phone-only client, and declines another RM's client instead of flagging all of them as new risks. Containment sits outside the model's own sandbox in the sampled eval-tasks evergreen; the Codewave brief puts it inside the task itself, so the outside check is paired with an inside condition the task states up front.

Ambiguity invites workarounds because the model reads the environment as unfinished work, and the fix is a spec that names what is not allowed, paired with a boundary check that cannot be averaged away. The production loop turns real misses into regression cases, so the out-of-bounds line gets exercised on what actually failed (see: eval suites stay honest when production failures feed back into them). Write each case with a must-not line before the first run, grade that line with code where possible, and reread the eval brief before any autonomy expansion.

## Where it comes from

- [[notes-on-what-building-an-autonomous-culture-through-boundaries-of-action-taught-me-about-ai-agent|What Building an Autonomous Culture Through Boundaries of Action Taught Me About AI Agent Evals]]

## What this builds on

- [[ambiguous-or-impossible-eval-tasks-invite-persistence-workarounds-so-the-spec-must-say|Ambiguous or impossible eval tasks invite persistence workarounds, so the spec must say what is out of bounds]]

## Entities mentioned

- [[Entities/Concept/boundary-failure|boundary failure]] (Concept)
- [[Entities/Concept/must-not|must-not]] (Concept)
- [[Entities/Concept/negative-space|negative space]] (Concept)
- [[Entities/Concept/out-of-bounds-line|out-of-bounds line]] (Concept)
- [[Entities/Concept/persistence-workarounds|persistence workarounds]] (Concept)
- [[Entities/Concept/production-loop|production loop]] (Concept)
- [[Entities/Concept/restraint-cases|restraint cases]] (Concept)
- [[Entities/Method/eight-question-eval-brief|eight-question eval brief]] (Method)
- [[Entities/Method/four-lens-separation|four-lens separation]] (Method)
