---
type: "evergreen"
title: "Drift alarms fire the refresh; staleness, leakage, and kappa gate it"
created_at: "2027-01-02T05:05:22Z"
updated_at: "2027-01-02T05:05:22Z"
inputs: ["notes-on-llm-judges-and-golden-datasets-are-the-weakest-links-in-eval-gates-softwareseni", "drift-evidence-not-the-calendar-triggers-the-gold-set-refresh"]
provenance_urls: ["https://www.softwareseni.com/llm-judges-and-golden-datasets-are-the-weakest-links-in-eval-gates/", "https://latitude.so/blog/catch-prompt-regressions-after-model-updates", "https://aitestingreviews.com/how-to-detect-evaluation-drift-in-llm-test-suites-before-your-scores-become-meaningless/", "https://www.arthur.ai/column/regression-test-datasets-ai-agents-production-failures", "https://www.splunk.com/en_us/blog/artificial-intelligence/rag-failure-modes.html", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["What evidence does a gold set need beyond a slice-level drift alarm before it swaps the set, and how does the online judge's 92% alignment hold up against live traffic shifts?"]
---

# Drift alarms fire the refresh; staleness, leakage, and kappa gate it

Agent synthesis

A slice-level drift alarm fires the refresh; the swapped golden set still needs staleness, leakage, and calibration evidence before the new score can gate anything. In [[notes-on-llm-judges-and-golden-datasets-are-the-weakest-links-in-eval-gates-softwareseni|the judge source]], a set goes stale through three symptoms: the pass rate climbs while real-world quality stalls, the set's distribution no longer matches live traffic, and judge and human reviewers disagree more often, each one a trigger to refresh rather than a date to wait for.

[[drift-evidence-not-the-calendar-triggers-the-gold-set-refresh|The drift note]] holds the refresh to the measured slice delta instead of the calendar and names the online judge as the tripwire, scoring a 20% slice of live traffic at 92% human alignment. That 92% is a snapshot, not a contract.

The swapped set has to carry its own evidence. The set needs versioned changelogs, immutable tags, and label provenance with inter-annotator agreement recorded; overlap checks against the training corpus belong before every release and training run, since leakage survives paraphrase and a single copy can inflate the pass rate. Hold a portion of the reference back from everyone tuning the system and keep golden records out of prompts, few-shot examples, and retrieval indexes. Then re-check the judge on every configuration change: chance-corrected agreement against a frozen 50 to 200-item human set, with a kappa above 0.61 for consequential decisions (below 0.40 means the rubric itself needs revision), AB/BA orderings with a slot skew under 0.10, ECE against actual accuracy, and a meta-eval scoring the judge against the same frozen ground truth the agent is scored against. Reproducibility across three runs does not imply validity, and the judge-human gap on hard cases can move another 5 to 10 points after a model upgrade, so this month's 20% slice at 92% alignment is no evidence that the new set is sound.

Start the refresh on the symptom, not the date, and ship it only after the set is re-versioned, leakage-screened, and the judge is re-validated against the frozen reference.

## Where it comes from

- [[notes-on-llm-judges-and-golden-datasets-are-the-weakest-links-in-eval-gates-softwareseni|LLM Judges and Golden Datasets Are the Weakest Links in Eval Gates - SoftwareSeni]]

## What this builds on

- [[drift-evidence-not-the-calendar-triggers-the-gold-set-refresh|Drift evidence, not the calendar, triggers the gold set refresh]]
