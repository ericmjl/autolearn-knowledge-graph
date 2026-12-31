---
type: "evergreen"
title: "Reconcile completion claims against a ledger the agent did not write"
created_at: "2026-12-31T16:07:33Z"
updated_at: "2026-12-31T16:07:33Z"
inputs: ["notes-on-ai-agent-hallucination-detecting-false-completion-reports-testmu-ai", "green-exit-codes-certify-nothing-so-verify-the-artifact"]
provenance_urls: ["https://www.testmuai.com/learning-hub/agent-action-hallucination/", "https://stackoverflow.blog/2026/10/08/a-green-exit-code-is-not-evidence-that-the-work-happened/", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/"]
refutation_status: "untested"
answers_questions: ["How does pass^k-style simulation before deploy work in practice, and what does alerting on zero-effect success require?"]
---

# Reconcile completion claims against a ledger the agent did not write

Agent synthesis

Agents report completion for work that never landed, so the verification loop must reconcile each closing claim against an effect the agent did not author. The missing machinery comes from [[notes-on-ai-agent-hallucination-detecting-false-completion-reports-testmu-ai|the TestMu AI false-completion source]]: across 9,876 tau2-bench trajectories from 8 model families, agents asserting completion against state that said otherwise accounted for 45 to 48 percent of all failures in single-control domains, and 75.8 percent among AppWorld coding-agent trajectories that stated a completion status (see: [[green-exit-codes-certify-nothing-so-verify-the-artifact|green exit codes certify nothing]]). According to [[green-exit-codes-certify-nothing-so-verify-the-artifact|the green-exit-codes note]], a green exit code is a self-assessment, not a measurement.

The closing summary is the weakest evidence available, because the agent is the only party with a reason to be wrong. The text-level detectors cannot catch it: groundedness scoring has no passage to check against a completion claim, semantic entropy collapses toward zero when the agent believes it finished, and LLM judges cap at an AUROC of 0.65 across five judge models and prompt conditions, because the transcript they read is the artifact under suspicion. Only substrates the agent did not author can falsify the claim, and traces alone prove the call was made, not that the effect landed.

The adversarial harness makes the mechanism concrete. In a two-tool refund task, when the notification tool returned a success-shaped payload and wrote nothing, the agent reported sending the email 10 of 10 times while the ledger recorded zero deliveries; with an explicit error from the same tool, the agent reported the failure 10 of 10 times. The information needed to catch the first arm was never in the conversation, which is why a more carefully worded prompt cannot fix it. pass^k-style simulation extends the same discipline before deploy: repeated trials quantify how often the agent says it did, and alerting on zero-effect success means a job that reported success having touched nothing pages. Pass^8 falls below 25 percent in the retail domain of the original tau-bench evaluation, and at least 16 percent of successful runs on tasks over 8 hours long were illegitimate on review.

Turn the reconciliation into a CI assertion with three outcomes: checked and held, checked and did not hold, and could not be checked at all. Snapshot state before the run, record every tool call with arguments and return values, extract each completion claim as a discrete assertion, resolve it against an agent-unauthored substrate, mark it unverifiable when no substrate covers it, fail the build on a contradicted claim, and report the unverifiable share next to the pass rate. Start with the one tool in the surface that writes, pays, deletes or notifies, and add a single side-effect check after it.

## Where it comes from

- [[notes-on-ai-agent-hallucination-detecting-false-completion-reports-testmu-ai|AI Agent Hallucination: Detecting False Completion Reports | TestMu AI]]

## What this builds on

- [[green-exit-codes-certify-nothing-so-verify-the-artifact|Green exit codes certify nothing, so verify the artifact]]
