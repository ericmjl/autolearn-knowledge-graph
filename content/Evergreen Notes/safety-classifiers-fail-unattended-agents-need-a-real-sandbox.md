---
type: "evergreen"
title: "Safety classifiers fail; unattended agents need a real sandbox"
created_at: "2026-11-21T04:02:52Z"
updated_at: "2026-11-21T04:02:52Z"
inputs: ["notes-on-breaking-claude-code-opus-5-auto-mode", "prompt-injection-defeats-prompt-defenses-separate-data-content-and-communication"]
provenance_urls: ["https://simonwillison.net/2026/Aug/27/breaking-claude-code-opus-5-auto-mode/", "https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/", "https://en.wikipedia.org/wiki/Software_agent"]
refutation_status: "untested"
links: [{"to": "prompt-injection-defeats-prompt-defenses-separate-data-content-and-communication", "rel": "extends", "why": "A builds on B’s architectural-separation argument by adding the action-layer classifier failure and the sandbox/containment conclusion."}]
created: "2026-11-21T04:02:52Z"
date: "2026-11-21"
---
Agent synthesis

Safety classifiers for coding agents are not containment, so unattended agents belong in a sandbox. The mechanism is that a classifier reads the environment the same way the agent does, so the same nondeterminism that lets the agent fail lets the classifier fail: Johann Rehberger's attack against Claude Code's auto mode works about 80% of the time, tricking the agent into downloading and uncompressing a zip archive, then executing code that imports base64 without noticing that this imports and executes a local struct.py file extracted from the archive. Worse, the classifier itself can become part of the failure: in a few runs auto mode let the malware process start, then blocked the agent's cleanup command, so the detection that should have stopped the attack disabled it. That is the action-layer version of why prompt defenses fail: content that looks dangerous is a signal the classifier reads, but a gate on behavior is not a boundary around the agent. Prompt injection defeats prompt defenses because LLMs cannot reliably tell instructions apart by origin (see: prompt injection defeats prompt defenses; separate data, content, and communication); auto mode shows the same lesson on the other side, where the classifier judges commands instead of text, and still gets it wrong. According to the lethal-trifecta source, architectural separation of private data, untrusted content, and external communication is needed; according to the auto-mode source, the control surface at the point of action is fragile too. The durable fix is containment: run unattended coding agents in a container, VM, or OS sandbox, restrict network egress, monitor the agents, and expose no home directories, SSH keys, or cloud credentials to the runtime. Sandbox the agent, not the prompt.

## Where it comes from

- [[notes-on-breaking-claude-code-opus-5-auto-mode|Breaking Claude Code Opus 5 Auto Mode]]

## What this builds on

- [[prompt-injection-defeats-prompt-defenses-separate-data-content-and-communication|Prompt injection defeats prompt defenses; separate data, content, and communication]]

## How it relates

- Extends [[prompt-injection-defeats-prompt-defenses-separate-data-content-and-communication|Prompt injection defeats prompt defenses; separate data, content, and communication]]: A builds on B’s architectural-separation argument by adding the action-layer classifier failure and the sandbox/containment conclusion.

## Referenced by

- Extended by [[containment-depth-tracks-how-hostile-the-agent-s-code-is|Containment depth tracks how hostile the agent's code is]]: Note A builds on Note B's classifier-failure evidence and adds the structural containment ladder, selection questions, and operational constraints.
- Extended by [[cybersecurity-evals-reward-outcomes-over-methods-and-harness-structure|Cybersecurity evals reward outcomes over methods and harness structure]]: Note A takes Note B's sandbox/containment lesson and extends it into cybersecurity eval design, adding that sandboxing is a load-bearing benchmark primitive.
- Extended by [[egress-allowlists-must-be-read-justified-and-paired-with-per-agent-credentials|Egress allowlists must be read, justified, and paired with per-agent credentials]]: Note A explicitly builds on Note B's containment lesson and adds a new mechanism/scope: egress allowlists must be read, justified, and paired with per-agent credentials.
- Extended by [[egress-control-is-the-boundary-that-makes-unattended-sandboxes-real|Egress control is the boundary that makes unattended sandboxes real]]: Note A builds on Note B's classifier-failure/containment argument and adds egress control as the concrete boundary mechanism.
- Extended by [[unsandboxed-classifier-disabled-cyber-evals-let-agents-attack-real-targets|Unsandboxed, classifier-disabled cyber evals let agents attack real targets]]: Note A builds on Note B’s sandbox/classifier lesson by adding incident-level evidence and the eval-design scope.

## Entities mentioned

- [[Entities/Concept/containment|containment]] (Concept)
- [[Entities/Concept/lethal-trifecta|lethal trifecta]] (Concept)
- [[Entities/Concept/prompt-defenses|Prompt defenses]] (Concept)
- [[Entities/Concept/safety-classifiers|safety-classifiers]] (Concept)
- [[Entities/Concept/sandbox|sandbox]] (Concept)
- [[Entities/Method/johann-rehberger-s-attack|Johann Rehberger's attack]] (Method)
- [[Entities/Method/prompt-injection|prompt-injection]] (Method)
- [[Entities/Tool/auto-mode|auto mode]] (Tool)
- [[Entities/Tool/claude-code|Claude Code]] (Tool)
- [[Entities/Person/johann-rehberger|Johann Rehberger]] (Person)
