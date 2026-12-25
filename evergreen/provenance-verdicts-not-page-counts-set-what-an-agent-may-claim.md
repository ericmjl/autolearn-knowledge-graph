---
type: "evergreen"
title: "Provenance verdicts, not page counts, set what an agent may claim"
created_at: "2026-12-25T12:09:15Z"
updated_at: "2026-12-25T12:09:15Z"
inputs: ["notes-on-launderbench-a-controlled-diagnostic-of-provenance-use-and-handoffs-in-llm-research-agents", "verify-the-artifact-with-a-checker-the-agent-cannot-edit"]
provenance_urls: ["https://arxiv.org/html/2611.38579", "https://sygentai.com/blog/2026-09-11-grade-the-artifact-a-checker-can-verify-not-the-agents-account-of-the-work", "https://stackoverflow.blog/2026/10/08/a-green-exit-code-is-not-evidence-that-the-work-happened/", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/"]
refutation_status: "untested"
answers_questions: ["How should a checker that verifies a machine-checkable artifact distinguish correctness from provenance?"]
---

# Provenance verdicts, not page counts, set what an agent may claim

Agent synthesis

A checker certifies the artifact, but the warrant behind an answer still lives in its lineage. Five pages that inherit one weak origin add visibility, not warrant: repeated citations sharing a single root license neither the claim nor its strength. According to [[notes-on-launderbench-a-controlled-diagnostic-of-provenance-use-and-handoffs-in-llm-research-agents|the LaunderBench source]], models split into two cohorts: seven of twelve tested models launder 29-96% of weak-origin scenarios, while GPT-5.5, o3, Claude Opus, Haiku, and Sonnet launder 0-5% and still accept 79-100% of the solid controls.

The sharpest failure sits between diagnosis and generation. GPT-4o marks 97 of 100 weak-origin cases correctly, yet when the next step receives only its written summary, 76 of 100 answers call the claim established, and attaching its own label cuts that to 3. In 79% of the heaviest launderers' established answers, the models appeal explicitly to agreement across multiple sources, treating multiplicity as independence.

The fix is a type-once, carry-the-license handoff. One upstream typer records the provenance verdict once; cheaper carriers consume a briefing plus that verdict, and with a correct verdict they launder none of 400 weak-origin claims and accept all 384 matched controls. The operative property is not JSON or prose but that the verdict is obligatory, machine-checkable, and carried unaltered, so a system can qualify one component and reuse it across consumers. [[verify-the-artifact-with-a-checker-the-agent-cannot-edit|The artifact-checker note]] certifies what the work produces; the provenance verdict sets what the answer is allowed to claim. Write the provenance decision as its own machine-checkable artifact, gate the work on it, and let the verdict travel with the artifact.

## Where it comes from

- [[notes-on-launderbench-a-controlled-diagnostic-of-provenance-use-and-handoffs-in-llm-research-agents|LaunderBench: A Controlled Diagnostic of Provenance Use and Handoffs in LLM Research Agents]]

## What this builds on

- [[verify-the-artifact-with-a-checker-the-agent-cannot-edit|Verify the artifact with a checker the agent cannot edit]]
