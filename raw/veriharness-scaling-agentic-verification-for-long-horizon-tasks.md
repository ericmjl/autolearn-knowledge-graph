---
type: "raw-source"
title: "VeriHarness: Scaling Agentic Verification for Long-Horizon Tasks"
url: "https://www.alphaxiv.org/abs/2610.00972"
url_aliases: []
url_sha256: "fb48b48eadee8dfe"
fetched_at: "2026-12-14T10:02:43Z"
fetch_status: "ok"
added: "2026-12-14T10:02:43Z"
---

# VeriHarness: Scaling Agentic Verification for Long-Horizon Tasks

- What this is: Web page from Alphaxiv, by Caiqi Zhang; Rujun Han; Zifeng Wang; Zoey CuiZhu; Nigel Collier; Tomas Pfister; Chen-Yu Lee, dated 2026-10-01.
- Topics it supports: [[Evals and agent quality]]
- Why you kept it: Q0: what happens when the verifier shares the model with the agent in a long-horizon agentic loop
- Link: <https://www.alphaxiv.org/abs/2610.00972>

---

Submitted 01 Oct 2026
VeriHarness: Scaling Agentic Verification for Long-Horizon Tasks
Abstract
As LLM agents undertake increasingly complex, long-horizon tasks, verifying their outputs becomes increasingly challenging. We study how verification capability can be strengthened with a fixed base model, without access to reference answers or grading rubrics at test time. Repeated sampling yields multiple rollouts that can contain complementary correct claims, but we need a reliable verification mechanism to determine which claims to trust. We first find that disagreement often exposes correct alternatives, while consensus can conceal errors. These observations motivate VeriHarness, which turns the underlying LLM a generator uses into an agentic verifier by giving it a workspace, evidence tools, and reusable verification skills. A disagreement resolver checks competing claims against environmental evidence, while a consensus challenger tests shared claims and searches for omitted requirements. Their findings guide the selection and revision of the final artifact. Across five long-horizon workspace benchmarks and two frontier models, VeriHarness achieves the highest selection scores among the evaluated baselines. Evidence-backed revision further improves average performance, bringing gains over a single rollout to 6.2 points with Gemini 3.5 Flash and 6.4 points with Claude Opus 4.8. We further show that verification skills can self-improve from failure feedback, demonstrating VeriHarness as a novel and critical approach for scaling long-horizon agentic verification. We release the full pool of approximately 26,000 rollouts across all five benchmarks and both models, produced at a cost of over $100,000, to support future research on agentic verification.
AI Overview
Judging a long, file-based deliverable can mean tracing claims to sources, recomputing figures, and checking requirements across documents. That work often has no simple answer key or unit test. A polished answer can still rely on a superseded source, or share a wrong unit with every other attempt.
The authors give the generator's same model a verification workspace, evidence tools, and reusable checking skills. They then direct it to investigate both disagreements among attempts and errors the attempts may all share. The verifier does not see reference answers or grading rubrics at test time. This harness, VeriHarness, was evaluated on five workspace benchmarks with Gemini 3.5 Flash and Claude Opus 4.8 as both generator and verifier. It has the highest primary selection score among the evaluated baselines in all ten model–benchmark settings.
Two investigations, one delivery
A claim is a task-relevant assertion in an artifact: a value, an interpretation, or whether a requirement is met. The workspace exposes candidate artifacts, their final states and action traces, task inputs, and environmental files. Tools let the verifier trace sources, recompute quantities, inspect metadata, and run code. Tools do the checking, while skills suggest what to check.
The model works in separate contexts. The disagreement resolver traces competing claims to sources or calculations and chooses checks that distinguish the alternatives. The consensus challenger proposes ways a unanimous value, interpretation, or omission could be wrong, then checks those possibilities against the environment. A fresh context then reviews both evidence records, selects a base artifact, and makes only evidence-supported revisions. Unsettled claims remain marked unresolved in the verification record.
Why checking votes matters
The authors ran a claim-level analysis on ten-rollout pools from Claude Opus 4.8 on APEX-Agents. It covered 917 consensus claims and 775 disputed claims, with correctness assigned using the benchmark's rubric grades. In this analysis, 34% of consensus values were judged incorrect. A correct candidate appeared in 74% of disputed claims, but the most frequent value was correct in only 47%. These are percentages of claims, not whole-artifact accuracy.
For the method comparison, all methods receive the same frozen pool of ten rollouts per task and model. Scores use each benchmark's native scale, and "Avg" is an unweighted mean of the five benchmark scores. With Gemini 3.5 Flash, the five-benchmark averages are:
- 51.6 for VeriHarness selection
- 49.5 for LLM-as-a-Verifier
- 49.4 for an agentic verifier given the same workspace and evidence tools but not the protocol or skills
- 47.2 for a single rollout
On Workspace-Bench Lite, which reports mean rubric score, VeriHarness selection scores 62.0 versus 60.4 for LLM-as-a-Verifier. Revision, an added editing pass, scores 65.4. That is an 8.9-point gain over the single-rollout score of 56.5.
Revision improves every model–benchmark setting. It raises the unweighted average gain over a single rollout to 6.2 points with Flash and 6.4 with Opus. These are benchmark-score gains, not fewer generated tokens, fewer attempts, or reduced elapsed time.
The comparison with the same-environment-access verifier shows that workspace access alone is not sufficient. It does not isolate which missing component explains the difference.
Scope
This study covers two models, five benchmarks, and ten rollouts per task, with verification-time access to neither grader nor rubric. Verification adds multi-turn work and wall-clock time. The harness returns an artifact and a record of checks, findings, and unresolved issues. It does not provide a calibrated scalar score or a guarantee of correctness.
Audio
Audio summary
Re-generate the summary with our new system for an improved script, citations within the audio, and more.
