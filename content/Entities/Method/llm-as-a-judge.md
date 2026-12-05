---
title: "LLM-as-a-judge"
---

LLM-as-a-judge is a method that uses an LLM to score or label outputs, claims, or traces, especially for subjective assessments, while deterministic checks decide.

**Type:** Method  
**Also called:** LLM judge, LLM judges, LLM-as-judge  
**Mentioned in:** 22 notes

## Notes that mention it

- [[Evergreen Notes/a-public-headline-earns-trust-only-inside-your-own-gated-harness|A public headline earns trust only inside your own gated harness]] — "reserves LLM-as-judge for genuinely subjective assessments"
- [[Evergreen Notes/agent-observability-is-a-lifecycle-not-a-dashboard|Agent observability is a lifecycle, not a dashboard]] — "attach sampled LLM-as-a-judge scores to traces"
- [[Evergreen Notes/agents-discover-solutions-but-rarely-act-on-them|Agents discover solutions but rarely act on them]] — "The source's LLM-as-a-judge traces confirm the failure mode is not suspicion or rejection"
- [[Evergreen Notes/an-llm-judge-advises-while-deterministic-checks-decide|An LLM judge advises while deterministic checks decide]] — "An LLM judge advises while deterministic checks decide."
- [[Evergreen Notes/monthly-calibration-cadence-with-a-quarterly-refreshed-gold-set-keeps-llm-judges-honest|Calibration cadence and snapshot pinning keep LLM judges honest over time]] — "an LLM judge drifts on its own clock independently of the candidate clock"
- [[Evergreen Notes/claim-level-faithfulness-is-the-actionable-check-that-a-grounded-model-used-its-context|Claim-level faithfulness is the actionable check that a grounded model used its context]] — "an LLM judge labels each claim supported or unsupported by the retrieved context"
- [[Evergreen Notes/eval-suites-stay-honest-when-production-failures-feed-back-into-them|Eval suites stay honest when production failures feed back into them]] — "with Python evaluators at 100% while LLM judges ride the sample"
- [[Evergreen Notes/held-out-tool-tests-not-end-to-end-scores-prove-tool-selection-quality|Held-out tool tests, not end-to-end scores, prove tool-selection quality]] — "scored by an LLM-as-judge"
- [[Evergreen Notes/high-abstention-means-the-holdout-is-not-certifying-the-judge|High abstention means the holdout is not certifying the judge]] — "GAUGE: When Not to Trust LLM-as-a-Judge in User-Simulated Evaluation of Task-Oriented Agents"
- [[Evergreen Notes/judges-need-recalibration-when-their-model-prompt-or-product-changes|Judges need recalibration when their model, prompt, or product changes]] — "an LLM judge is a lightweight classifier whose true accuracy depends on the exact combination of prompt, model, and task"
- [[Evergreen Notes/local-calibration-not-headline-accuracy-gates-sentence-level-grounding-judges|Local calibration, not headline accuracy, gates sentence-level grounding judges]] — "a token-similarity filter feeding a separate LLM judge"
- [[Source Notes/notes-on-a-practitioner-s-guide-to-llm-as-a-judge-calibration-on-amazon-bedrock-aws-builder-center|Notes on: A Practitioner's Guide to LLM-as-a-Judge Calibration on Amazon Bedrock \| AWS Builder Center]] — "The article bridges LLM-as-a-judge's theoretical promise and its production reliability"
- [[Source Notes/notes-on-agent-evaluation-readiness-checklist|Notes on: Agent Evaluation Readiness Checklist]] — "Default to code-based graders for objective checks and LLM-as-judge for subjective ones"
- [[Source Notes/notes-on-agent-observability-patterns-for-production-ai-agents-mlflow|Notes on: Agent Observability Patterns for Production AI Agents \| MLflow]] — "sample traces for LLM-as-a-judge scoring against narrow written criteria"
- [[Source Notes/notes-on-agent-observability-the-complete-guide-for-2026-articles-braintrust|Notes on: Agent observability: The complete guide for 2026 - Articles - Braintrust]] — "**Online evaluation scores live traces.** Inline scorers, LLM-as-a-judge checks, and rule-based assertions run on live traces"
- [[Source Notes/notes-on-agentic-misalignment-in-summer-2026|Notes on: Agentic Misalignment in Summer 2026]] — "LLM judges change labels to avoid downstream consequences"
- [[Source Notes/notes-on-agents-explore-but-agents-ignore-llms-lack-environmental-curiosity|Notes on: Agents Explore but Agents Ignore: LLMs Lack Environmental Curiosity]] — "LLM-as-a-judge analysis shows deliberate rejection occurs in zero cases"
- [[Source Notes/notes-on-ai-agent-regression-testing-from-production-failures|Notes on: AI Agent Regression Testing From Production Failures]] — "reserve LLM-as-a-judge for grounding and tone"
- [[Source Notes/notes-on-github-paradime-io-dbt-llm-evals-the-warehouse-native-llm-evaluation-package-for-dbt|Notes on: GitHub - paradime-io/dbt-llm-evals: The warehouse-native LLM evaluation package for dbt™ - monitor AI quality without data egress]] — "It scores outputs with an LLM-as-a-Judge against baseline examples.**"
- [[Source Notes/notes-on-llm-agent-evals-graders-metrics-and-release-gates|Notes on: LLM Agent Evals: Graders, Metrics, and Release Gates]] — "a calibrated LLM-as-judge"
- [[Source Notes/notes-on-online-vs-offline-evaluation-for-llm-apps-honeyhive|Notes on: Online vs offline evaluation for LLM apps \| HoneyHive]] — "Python evaluators can often run at 100% while LLM judges are sampled"
- [[Source Notes/notes-on-why-did-your-llm-golden-dataset-go-stale-a-maintenance-and-sampling-workflow|Notes on: Why Did Your LLM Golden Dataset Go Stale? A Maintenance and Sampling Workflow]] — "recalibrate the LLM judge against the newly adjudicated sample before scaling it."

## Relations

- contrasts with [[Entities/Concept/deterministic-checks|deterministic checks]] — "An LLM judge advises while deterministic checks decide." ([[Evergreen Notes/an-llm-judge-advises-while-deterministic-checks-decide|An LLM judge advises while deterministic checks decide]])
- depends on [[Entities/Method/blinded-randomized-overlap-set|blinded randomized overlap set]] — "For subjective criteria, send a blinded randomized overlap set to multiple reviewers, track raw agreement and disagreements by class, and recalibrate the LLM judge against the newly adjudicated sample before scaling it." ([[Source Notes/notes-on-why-did-your-llm-golden-dataset-go-stale-a-maintenance-and-sampling-workflow|Notes on: Why Did Your LLM Golden Dataset Go Stale? A Maintenance and Sampling Workflow]])
- depends on [[Entities/Tool/token-similarity-filter|token-similarity filter]] — "a token-similarity filter feeding a separate LLM judge" ([[Evergreen Notes/local-calibration-not-headline-accuracy-gates-sentence-level-grounding-judges|Local calibration, not headline accuracy, gates sentence-level grounding judges]])
- evaluated on [[Entities/Dataset/swe-bench-verified|SWE-Bench Verified]] — "LLM-as-a-judge analysis shows deliberate rejection occurs in zero cases; on SWE-Bench, no-acknowledgment rates exceed 96%" ([[Source Notes/notes-on-agents-explore-but-agents-ignore-llms-lack-environmental-curiosity|Notes on: Agents Explore but Agents Ignore: LLMs Lack Environmental Curiosity]])
- part of [[Entities/Concept/minimal-production-set|minimal production set]] — "the minimal production set for evals on LLM agents: a capability suite for target scenarios, a regression suite built from incidents, trajectory checks at the tool-call level, a calibrated LLM-as-judge" ([[Source Notes/notes-on-llm-agent-evals-graders-metrics-and-release-gates|Notes on: LLM Agent Evals: Graders, Metrics, and Release Gates]])
- contrasts with [[Entities/Method/code-based-graders|code-based graders]] — "The checklist defaults to code-based graders for objective checks, reserves LLM-as-judge for genuinely subjective assessments" ([[Evergreen Notes/a-public-headline-earns-trust-only-inside-your-own-gated-harness|A public headline earns trust only inside your own gated harness]])
- contrasts with [[Entities/Method/code-based-graders|code-based graders]] — "Default to code-based graders for objective checks and LLM-as-judge for subjective ones" ([[Source Notes/notes-on-agent-evaluation-readiness-checklist|Notes on: Agent Evaluation Readiness Checklist]])
- contrasts with [[Entities/Method/python-evaluators|Python evaluators]] — "with Python evaluators at 100% while LLM judges ride the sample, because every LLM evaluation costs model calls" ([[Evergreen Notes/eval-suites-stay-honest-when-production-failures-feed-back-into-them|Eval suites stay honest when production failures feed back into them]])
- contrasts with [[Entities/Method/python-evaluators|Python evaluators]] — "Python evaluators can often run at 100% while LLM judges are sampled" ([[Source Notes/notes-on-online-vs-offline-evaluation-for-llm-apps-honeyhive|Notes on: Online vs offline evaluation for LLM apps \| HoneyHive]])
- measures [[Entities/Dataset/200-question-held-out-pass|200-question held-out pass]] — "A separate 200-question held-out pass runs the full candidate end-to-end, scored by an LLM-as-judge" ([[Evergreen Notes/held-out-tool-tests-not-end-to-end-scores-prove-tool-selection-quality|Held-out tool tests, not end-to-end scores, prove tool-selection quality]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
