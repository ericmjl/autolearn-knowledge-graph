---
type: "source-note"
title: "Notes on: A Closer Look at Claim Decomposition"
raw: "a-closer-look-at-claim-decomposition"
url: "https://arxiv.org/html/2403.11903"
created_at: "2026-12-30T01:02:38Z"
updated_at: "2026-12-30T01:02:38Z"
---

# Notes on: A Closer Look at Claim Decomposition

- Source: [[a-closer-look-at-claim-decomposition]]
- Link: <https://arxiv.org/html/2403.11903>

## What it says

The paper examines how the choice of claim decomposition method changes downstream factual-precision metrics such as FActScore, finding that decomposition quality drives measurement error. It introduces DecompScore, an adaptation of FActScore that measures the number of subclaims supported by the original claim, and shows that LLM-based decomposition methods differ widely from each other in atomicity, coverage and coherence, so the same generated text scores differently under different decompositions.

## Claims drawn from this source

- **FActScore is sensitive to the decomposition method.** The number and nature of subclaims FActScore evaluates depend entirely on the decomposition method used; the same underlying generated text yields different FActScore values across methods. The most reliable estimate of true factual precision is the FActScore achieved by the highest quality decomposition method.
- **DecompScore measures decomposition quality.** DecompScore is the average number of subclaims supported by the original sentence that was decomposed, computed by providing the original sentence to the validator instead of an external source. Methods with higher atomicity and coverage achieve higher DecompScore.
- **Manually-decomposed examples beat prompt instructions.** The R-ND approach (Russell/neo-Davidsonian atomization with manually decomposed in-context examples) attains DecompScore 42.3, far above FActScore-inspired methods (~32) and far above the WiCE Claim-Split method (20.0, less than half of R-ND). FActScore and Chen et al. use the same in-context examples and generate near-identical decompositions, suggesting examples drive decomposition more than the prompt instruction.
- **Decomposition introduces measurement error.** FActScore implicitly assumes complete and coherent decompositions, but the decomposition step can introduce unclaimed information or omit existing claims, adding measurement error. Filtering subclaims that are not supported by the original sentence raises FActScore in 80 of 84 cases, indicating non-coherent subclaims are also likely unsupported by the knowledge source.
- **PredPatt subclaims are low-coherence and non-atomic.** PredPatt subclaims are often ungrammatical, non-atomic and not coherent with the original claim, with only 86% supported by the original claim (4 subclaims per biography removed on average), and it has the lowest coverage. WiCE has high coherence and coverage but low atomicity, giving it the lowest DecompScore (20.0).
- **In-context examples have a small effect on decomposition count.** Using fewer in-context examples (one static example) produces around the same number of subclaims (+1.3 subclaims on average), similar DecompScore (-0.69%) and similar FActScore (+0.06%).
- **Metrics cannot see what is missing upstream.** FActScore and DecompScore only evaluate information claimed in the text; information relevant to an upstream query that is absent from the text, accidentally or intentionally, lies outside these evaluation approaches entirely.
