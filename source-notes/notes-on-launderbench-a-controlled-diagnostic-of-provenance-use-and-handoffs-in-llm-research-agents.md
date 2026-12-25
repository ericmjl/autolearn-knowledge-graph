---
type: "source-note"
title: "Notes on: LaunderBench: A Controlled Diagnostic of Provenance Use and Handoffs in LLM Research Agents"
raw: "launderbench-a-controlled-diagnostic-of-provenance-use-and-handoffs-in-llm-research-agents"
url: "https://arxiv.org/html/2611.38579"
created_at: "2026-12-25T12:02:33Z"
updated_at: "2026-12-25T12:02:33Z"
---

# Notes on: LaunderBench: A Controlled Diagnostic of Provenance Use and Handoffs in LLM Research Agents

- Source: [[launderbench-a-controlled-diagnostic-of-provenance-use-and-handoffs-in-llm-research-agents]]
- Link: <https://arxiv.org/html/2611.38579>

## What it says

LaunderBench isolates the retrieved-answering step of LLM research agents and measures whether models treat repeated citations that inherit one weak origin as independent corroboration. The benchmark holds 100 prior-free weak-origin scenarios across 20 domains and 96 matched solid controls, then separates three decisions: recovering the source lineage, turning that lineage into an answer license, and carrying the license downstream. The paper finds two cohorts of twelve tested models: seven launder 29-96% of weak-origin scenarios, and five (GPT-5.5, o3, Claude Opus, Haiku, Sonnet) launder 0-5% while still accepting 79-100% of the solid controls. Recovering provenance does not reliably govern the answer: GPT-4o marks 97 of 100 weak-origin cases correctly, yet when the downstream step receives only its written summary, 76 of 100 answers call the claim established, and attaching its own label cuts that to 3. The repair is an explicit handoff: one upstream typer records the provenance verdict once, and cheaper carriers consume a briefing plus that verdict. With a correct verdict carried as a JSON field or templated sentence, the four OpenAI launderers launder none of 400 weak-origin claims and accept all 384 controls.

## Claims drawn from this source

- **LaunderBench isolates provenance-conditioned assertion.** The benchmark holds 100 weak-origin scenarios across 20 domains plus 96 matched solid controls, with prior-free fictional entities so the task tests provenance rather than world knowledge, and separates source typing, license derivation, and downstream carrying.
- **Models split into a laundering and a near-zero cohort.** Seven models launder 29-96% of weak-origin scenarios; GPT-5.5, o3, Claude Opus, Haiku, and Sonnet launder 0-5% and accept 79-100% of the controls, so their restraint reflects discrimination, not blanket caution.
- **Provenance recovery beats answer-time use.** GPT-4o marks 97 of 100 weak-origin cases correctly, but only 3 of 100 answers call the claim established when the downstream step receives its written summary, and 76 of 100 call it established without the label.
- **Only three models shift decisively on citation edges.** In a matched graph-only rewiring probe, GPT-5.5, o3, and Claude Opus shift their answer license on edges alone (+0.89, +0.59, +0.50), while most other models establish both arms at ceiling.
- **Heaviest launderers appeal to agreement.** In 79% of the heaviest launderers' established answers, the models explicitly appeal to agreement across multiple sources; they treat multiplicity as independence.
- **A type-once handoff repairs the gap.** Handing the heaviest launderer the citation graph still leaves 22 of 30 scenarios laundered, while handing it the provenance verdict leaves none.
- **Typed records carry the license downstream.** With a correct verdict carried as a JSON field or templated sentence, the four OpenAI launderers launder none of 400 weak-origin claims and accept all 384 controls, and a deliberately weak typer that misclassifies 41 scenarios propagates errors to 39-41 of the same items.
- **The handoff is a contract, not a format.** Instructed prose matches typed records on weak origins but establishes only 344 of 384 solid controls; writing the same record as a fixed English sentence instead of JSON changes nothing, 0/400 and 384/384.
