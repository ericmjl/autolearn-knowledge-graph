---
type: "source-note"
title: "Notes on: Evidence-Grounded Disagreement in Agentic Code Review (Adversarial Review) — AgentPatterns.ai"
raw: "evidence-grounded-disagreement-in-agentic-code-review-adversarial-review-agentpatterns-ai"
url: "https://agentpatterns.ai/code-review/evidence-grounded-disagreement/"
created_at: "2027-01-01T00:01:47Z"
updated_at: "2027-01-01T00:01:47Z"
---

# Notes on: Evidence-Grounded Disagreement in Agentic Code Review (Adversarial Review) — AgentPatterns.ai

- Source: [[evidence-grounded-disagreement-in-agentic-code-review-adversarial-review-agentpatterns-ai]]
- Link: <https://agentpatterns.ai/code-review/evidence-grounded-disagreement/>

## What it says

The source describes the Evidence-Grounded Disagreement protocol for agentic code review: a main agent writes the artifact, a reviewer inspects it, and a critic audits the reviewer rather than the code. The exchange is constrained to three verdicts, AGREE, DISAGREE_EVIDENCE, and DISAGREE_CONCERN, so that an objection without citable code can only be closed by fetching code or dropping it. On 100 real GitHub pull-request diffs, the unconstrained pair scored F1 0.457, below a single reviewer (0.495), two independent reviewers (0.503) and the MARS panel (0.501); one prompt change, holding agent count and wiring fixed, moved the same pair to 0.533. The authors report a false-consensus failure mode where the critic yielded to a file-level argument without code, and a backfire case where speculation was promoted into an unrequested patch. The loop costs about 4.5 times the tokens of a zero-shot run, buying 75.2% pass rate against 71.6% on SWE-bench Verified, and is not enforced outside the prompt.

## Claims drawn from this source

- **The protocol uses three roles, two of which talk to each other.** A main agent writes the artifact, a reviewer inspects it, and a critic evaluates the reviewer's review, not the code; the artifact is frozen while reviewer and critic argue and the main agent edits once the review stabilizes (Qiu and Gill, 2026).
- **Unconstrained agreement degrades review quality.** Asked to agree on a joint output, two review agents tended to agree with each other and did not always find the truth; on 100 real GitHub pull-request diffs the pair scored F1 0.457, below a single reviewer at 0.495, two independent reviewers at 0.503 and the MARS panel at 0.501 (Qiu and Gill, 2026).
- **The three-verdict grammar moves the same pair to 0.533.** Holding the agent count and wiring fixed, a single prompt change that constrains the critic to AGREE, DISAGREE_EVIDENCE and DISAGREE_CONCERN moved the pair from 0.457 to 0.533 (Qiu and Gill, 2026).
- **False consensus happens when a critic yields to a file-level argument.** In one recorded case the critic raised a real bug, the reviewer rebutted with an argument citing no code, the critic yielded, and the verdict flipped to agreement with the bug dropped; the authors call this false consensus (Qiu and Gill, 2026).
- **Inter-agent sycophancy collapses disagreement before a correct conclusion.** An operational study found sycophancy amplifies disagreement collapse before reaching a correct conclusion in multi-agent debates and yields lower accuracy than single-agent baselines (Peacemaker or Troublemaker, 2025).
- **The loop can backfire by promoting speculation.** On an astropy repair task a zero-shot agent's 24-line patch passed hidden tests, while the reviewer-critic pair shipped a 32-line patch that added an unrequested method and removed a stable class variable and failed; a separate case had the judge mark 3 of 5 resulting comments as fabricated (Qiu and Gill, 2026).
- **The loop costs about 4.5 times zero-shot tokens for 75.2% pass on SWE-bench Verified.** Against that sits a real bill: roughly 4.5 times the tokens of a zero-shot run, buying a 75.2% pass rate against 71.6% on SWE-bench Verified (Qiu and Gill, 2026).
- **Nothing outside the prompt enforces the grammar.** The authors concede that current models are prone to forgetting or ignoring instructions, especially as the context window approaches or passes full; the two round caps are five inner rounds under the Python orchestrator and seven in the skill file before escalating to a human (Qiu and Gill, 2026).
