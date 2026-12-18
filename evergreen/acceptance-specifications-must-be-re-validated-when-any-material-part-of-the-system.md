---
type: "evergreen"
title: "Acceptance specifications must be re-validated when any material part of the system changes"
created_at: "2026-12-18T23:12:05Z"
updated_at: "2026-12-18T23:12:05Z"
inputs: ["notes-on-vital-a-framework-for-validating-agentic-ai-in-pharmaceutical-drug-development-and", "verify-the-artifact-with-a-checker-the-agent-cannot-edit"]
provenance_urls: ["https://arxiv.org/html/2611.22973v1", "https://sygentai.com/blog/2026-09-11-grade-the-artifact-a-checker-can-verify-not-the-agents-account-of-the-work", "https://stackoverflow.blog/2026/10/08/a-green-exit-code-is-not-evidence-that-the-work-happened/", "https://arxiv.org/abs/2401.07339", "https://addyosmani.com/blog/ai-coding-workflow/"]
refutation_status: "untested"
answers_questions: ["How should a human-controlled, versioned acceptance specification be maintained across iterations of an agentic pipeline?"]
---

# Acceptance specifications must be re-validated when any material part of the system changes

Agent synthesis

Acceptance specifications are living contracts, not one-time gates. In [[notes-on-vital-a-framework-for-validating-agentic-ai-in-pharmaceutical-drug-development-and|the VITAL source]], the context-of-use specification, versioned assumptions and weights, validation protocol and revalidation triggers are written down and tied to a risk classification, with acceptance criteria specified before testing rather than after. This keeps the acceptance criteria under human control the way [[verify-the-artifact-with-a-checker-the-agent-cannot-edit|the verify-the-artifact note]] prescribes: the artifact and the command that checks it are fixed before the agent starts, so the human owns the specification even as the work drafts underneath it.

The mechanism is revalidation on every material change. A green run certifies only the configuration it ran against, and in [[notes-on-vital-a-framework-for-validating-agentic-ai-in-pharmaceutical-drug-development-and|the VITAL source]] revalidation follows material changes to data sources, cohort logic, models, prompts, analytical tools, orchestration, access permissions or intended use. A plausible final output is not a stable result: the framework treats the trajectory, including intermediate tool calls and human-review gates, as the unit of validation, so a correct-looking report can still hide retrieval errors, silent handling of missing signals or misattributed deviations, and a stale spec can hide a green run that no longer describes the system that will ship.

Risk proportionality decides how much evidence the spec must survive. In [[notes-on-vital-a-framework-for-validating-agentic-ai-in-pharmaceutical-drug-development-and|the VITAL source]], base agentic risk multiplied by reversibility, transparency and patient-impact multipliers routes a system to a validation depth: a trial-design support system scored 30.4 and required Very High validation, while a site-selection system scored 6.9 and needed only Moderate, and a change in either configuration can move the result or reclassify it. That mirrors [[verify-the-artifact-with-a-checker-the-agent-cannot-edit|the verify-the-artifact note]]'s checker discipline with one addition: the checker's acceptance criteria must be re-read after every configuration change, because the green exit code certifies the artifact, not the drift underneath it.

Version the acceptance specification, specify the criteria before the agentic work begins, and re-trigger validation on every material change to the data, models, tools, orchestration or intended use.

## Where it comes from

- [[notes-on-vital-a-framework-for-validating-agentic-ai-in-pharmaceutical-drug-development-and|VITAL: A framework for validating agentic AI in pharmaceutical drug development and clinical trial operations]]

## What this builds on

- [[verify-the-artifact-with-a-checker-the-agent-cannot-edit|Verify the artifact with a checker the agent cannot edit]]
