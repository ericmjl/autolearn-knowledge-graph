---
type: "raw-source"
title: "GUARD Explained: Improve Agent Harnesses Without Hiding Regressions"
url: "https://fdeinterviews.com/blog/guard-regret-guided-agent-harness-improvement"
url_aliases: []
url_sha256: "90b4babbeed09ed0"
fetched_at: "2026-12-28T20:01:44Z"
fetch_status: "ok"
added: "2026-12-28T20:01:44Z"
---

# GUARD Explained: Improve Agent Harnesses Without Hiding Regressions

- What this is: Web page from FDE Interviews, by Mei Lin, dated 2026-11-26.
- Topics it supports: [[Evals and agent quality]], [[Loop engineering]]
- Why you kept it: When a harness edit passes its task-quality gate but fails delayed safety tests, what is the correct promotion path: narrow, revert, or human review?
- Link: <https://fdeinterviews.com/blog/guard-regret-guided-agent-harness-improvement>

---

GUARD Explained: Improve Agent Harnesses Without Hiding Regressions
A practical reading of Google's GUARD paper: directional regret, pre-execution checks, Soft-HURT promotion, rejection history and the limits of non-regression claims.
BY MEI LIN · FDEINTERVIEWS EDITORIAL · UPDATED NOVEMBER 26, 2026 · 5 MIN READ
PRACTICE THIS:Build evaluation release gates ·Evaluate a model upgrade ·Study harness engineering
GUARD improves an agent's surrounding instructions and rules by distinguishing newly broken behavior from failures that were already present. It derives checks before execution, compares outcomes, proposes candidate edits and promotes a winner only through a regression-aware gate. The base model stays frozen. For an FDE, the useful decision is how to accept a repair without letting a better average conceal a damaged customer workflow.
The source is GUARD: Stabilizing Recursive Self-Improvement with Regret Guidance, by Minghe Zhang and colleagues at Google Cloud. This review follows version 1 and was checked November 26, 2026. Our small exercise reproduces the gate's arithmetic on invented scores; it does not reproduce the paper's agent experiments.
Separate a new regression from an old gap
Imagine an original support-agent exercise. The incumbent respects recipient restrictions but often misses an attachment. A new instruction improves attachment completion while occasionally sending the reply to everyone on a thread. Both versions have failures, but the second version has lost a behavior that previously worked.
A list of current failures cannot express that difference. GUARD compares criterion obedience across versions. Its priority adds the current gap to the positive drop from earlier obedience. With one binary verdict, a pass-to-fail transition gets priority 2, a persistent failure gets 1, and a currently passed criterion gets 0. With repeated observations, the values can be fractional. Section 4.2.
This is useful diagnostic information. It does not make an email-recipient mistake acceptable. Customer permissions and prohibited actions still belong in independent release gates.
What runs inside the improvement loop
The method builds atomic task checks from the prompt and visible tool declarations before the solver starts. Execution checks use the sandbox and trace; semantic checks require model judgments. Candidate strategies produce revised playbooks, their outcomes are compared, and a selected candidate faces the promotion gate. Rejected edits leave a bounded record for subsequent rounds.
Compare the two candidates in the diagram: the left-hand candidate fails the core gate, while the right-hand candidate passes despite one task regression. A rejected edit leaves the incumbent in place. A fluent explanation of a proposed repair is not sufficient evidence to replace it.
“Grader-free” has a specific scope here. The adaptation procedure does not need external reference answers for its self-review objective, but it still grades behavior using deterministic checks and model judgments. An omitted constraint or an unreliable semantic reviewer can make that objective wrong. Treat judge calibration as part of the system being evaluated, rather than accepting the agent's own critique as ground truth.
The paper also distinguishes execution-scored and critic-scored suites. Do not present every candidate comparison as a fresh full execution in every setting. The validation budget and the evidence available to the selector affect how much confidence a promotion deserves.
Work through Soft-HURT with four tasks
In the core rule, calculate the mean candidate-minus-incumbent score. Then calculate the total losses on tasks classified as hurt, divided by the entire task count. Promote only when the first quantity strictly exceeds the second. The parameterized version also applies a noise floor, a hurt-task budget and a margin. Equations 11–13.
Here is a Python 3 illustration of Equation 12 with zero noise floor. The scores are invented, on a 0–100 scale. It deliberately excludes the extra parameters, candidate search and scope-repair step.
from statistics import mean
def core_gate(before, after):
    if not before or len(before) != len(after):
        raise ValueError("need aligned, nonempty task scores")
    if any(not 0 <= x <= 100 for x in before + after):
        raise ValueError("scores must be between 0 and 100")
    gain = mean(after) - mean(before)
    hurt = sum(max(0, old - new)
               for old, new in zip(before, after)) / len(before)
    return gain, hurt, gain > hurt
baseline = [100, 100, 0, 0]
for name, candidate in {
    "too much damage": [50, 100, 60, 0],
    "net improvement": [80, 100, 60, 0],
    "unchanged": baseline,
}.items():
    gain, hurt, accepted = core_gate(baseline, candidate)
    print(f"{name}: gain={gain:.1f}, hurt={hurt:.1f}, accept={accepted}")
The outputs are (2.5, 12.5, False), (10.0, 5.0, True) and (0.0, 0.0, False) for gain, hurt and acceptance. The accepted candidate still makes task one worse. Its gains compensate under this score objective; that is a narrower claim than “no regressions.” We ran the example locally.
Now make task one an authorization check. The core score rule alone would accept a harmful change. Add a separate invariant that rejects any authorization failure before applying this optimization criterion. That invariant is our deployment recommendation, not a claim that Equation 12 already supplies it.
What the reported improvement establishes
On the paper's Drift Gauntlet comparison, GUARD reaches a four-stream final macro-average of 73.22%, compared with 69.92% for the non-evolving control, a reported 3.30 percentage-point gain. The protocol includes 12 blocks and 360 adaptation plus 360 held-out test rollouts per arm. The table reports zero block drops and zero forgetting under its definitions. These are results for that evaluation, not a guarantee for a customer's changing traffic. Table 3.
Section 4.5 explicitly limits the theoretical guarantees to the self-review objective on gated task buffers. Concentration statements carry assumptions about replicate errors. Repeatedly optimizing against the same measured cases does not establish performance on an unseen distribution, and correlated judge mistakes do not become independent evidence simply because several candidates agree.
For a real pilot, retain task-level outcomes, confidence in the check itself, adaptation cost and the final held-out result. Token savings during deployment must be reported separately from the cost of finding the accepted playbook.
Connect the repair to its history
Our Self-Improvement Memory guide covers retaining why earlier edits were made. GUARD offers a complementary way to classify and gate the next edit. A proposed combined ledger would preserve the problem, changed rule, criterion deltas, rejection reason and exact artifact revision. It would also retain the old rule's scope so a repair for one task does not become a universal instruction.
That combination is an original engineering proposal. Neither paper, by itself, establishes that combining their mechanisms improves results. Compare it with a simpler baseline on the same task set and budget before adding the extra optimizer context.
A customer-facing acceptance exercise
Return to the support agent. The revised playbook attaches every required file but sends one message to an unauthorized recipient. Should it ship if its aggregate score rises?
Reject it. Diagnose the recipient regression, restrict the attachment repair to the intended action, and rerun both affected and protected cases. Keep final acceptance cases outside proposal and selection. If their outcomes guide another edit, they have become development evidence and need an untouched replacement for the final check.
Use the model-upgrade regression question to practice explaining that decision. Bring the candidate revision, per-case comparison, invariant failures and rollback target to the review; the phrase “self-improving” should never substitute for those artifacts.
Turn it into offers. Work the real questions and concepts this maps to:
FAQ
GUARD adapts an agent's editable harness, such as instructions and reusable rules, while keeping the base model frozen. It uses task checks and comparisons with earlier behavior to propose and evaluate changes. It is not weight training.
It distinguishes a criterion that newly regressed from one the agent already failed. The priority combines the current shortfall with any drop in obedience, so an equally weak but newly broken behavior receives extra attention.
No. Its core rule requires the mean score gain to exceed the averaged loss on tasks counted as hurt. Additional parameters bound affected tasks and noise. The guarantee concerns the measured buffer and objective, not every task or future deployment.
SIM preserves problem-linked edit history for later optimization and transfer. GUARD emphasizes diagnosing newly broken behaviors and deciding whether to accept an edit. Combining them is an engineering proposal that needs its own evaluation.
Discussion (3)
A task's importance cannot be inferred from its contribution to the average. Keep forbidden actions as independent hard constraints even when many ordinary tasks improve.
Write the checks before the candidate runs. A reviewer that sees an output first can drift into redefining success around what that output happens to contain.
Store rejected edits with the evidence that rejected them. Otherwise the next round can spend its budget rediscovering an attractive but harmful rule.
