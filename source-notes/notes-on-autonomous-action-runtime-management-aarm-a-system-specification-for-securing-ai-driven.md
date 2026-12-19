---
type: "source-note"
title: "Notes on: Autonomous Action Runtime Management (AARM): A System Specification for Securing AI-Driven Actions at Runtime"
raw: "autonomous-action-runtime-management-aarm-a-system-specification-for-securing-ai-driven"
url: "https://arxiv.org/html/2602.09433"
created_at: "2026-12-19T06:03:55Z"
updated_at: "2026-12-19T06:03:55Z"
---

# Notes on: Autonomous Action Runtime Management (AARM): A System Specification for Securing AI-Driven Actions at Runtime

- Source: [[autonomous-action-runtime-management-aarm-a-system-specification-for-securing-ai-driven]]
- Link: <https://arxiv.org/html/2602.09433>

## What it says

AARM specifies a runtime security system for AI-driven actions that intercepts actions before execution, accumulates session context, evaluates against policy and intent alignment, enforces authorization decisions (allow, deny, modify, defer, step-up), and records tamper-evident receipts. The boundary is the action layer, not the model: agents act at machine speed and the orchestration layer is treated as potentially compromised. The paper formalizes compositional risk (a read followed by an external send can be a breach though each action is permitted), four action classifications (forbidden, context-dependent deny, allow, defer), intent drift as gradual divergence through the agent's own reasoning, and four implementation architectures (protocol gateway, SDK instrumentation, kernel eBPF, vendor integration).

## Claims drawn from this source

- **The action boundary is the only reliable intervention point.** Injection and hijacking happen inside opaque model reasoning, and impact happens in external systems; AARM intervenes between decision and execution, after the agent decides to act but before the action executes.
- **Individual actions can each satisfy policy while their composition violates it.** Reading customer PII is permitted and sending email to a partner is permitted, but doing both in sequence constitutes exfiltration that neither action reveals in isolation; context accumulation tracks data classification so the later send is denied by context mismatch rather than by email being forbidden.
- **Intent drift happens without adversarial content.** The agent interprets a narrow request broadly, follows a clarifying sub-question, and expands scope over successive plausible-seeming steps, ending with access to confidential strategy documents for a routine meeting prep request.
- **Semantic distance and intent boundaries detect drift.** Semantic distance measures how far each action has drifted from the original request using embedding similarity; when cumulative divergence exceeds configurable thresholds the system triggers deferral, step-up authorization, or denial, and intent boundaries flag actions exceeding expected tool usage or data classification levels.
- **Actions classify into forbidden, context-dependent deny, allow, and defer.** Forbidden actions are always blocked; context-dependent deny blocks individually permitted actions that reveal intent misalignment; context-dependent allow keeps default-deny actions when context confirms alignment; context-dependent defer suspends actions whose risk cannot be conclusively determined.
- **Cross-agent delegation propagates compromise across trust boundaries.** A subverted Agent A may invoke Agent B with instructions that appear legitimate within B's context but serve the attacker's goals, and the receiving agent has no visibility into the compromise; AARM partially mitigates with cross-agent context tracking, transitive trust limits, and blast-radius containment, but full mitigation requires distributed tracing standards and federated receipt verification that remain under active research.
- **HITL controls are recorded as bypassable.** Human-in-the-loop approvals are implemented server-side per tool provider without standardization, and attackers can forge approval prompts or manipulate what users see, while at hundreds of actions per minute human reviewers face cognitive overload and rubber-stamping.
