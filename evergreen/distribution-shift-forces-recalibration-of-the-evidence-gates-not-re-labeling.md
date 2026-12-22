---
type: "evergreen"
title: "Distribution shift forces recalibration of the evidence gates, not re-labeling"
created_at: "2026-12-22T06:12:55Z"
updated_at: "2026-12-22T06:12:55Z"
inputs: ["notes-on-two-sided-conformal-evidence-sets-for-retrieval-augmented-generation", "corpus-growth-re-gates-a-fused-retriever", "uncertainty-evidence-fusion-turns-source-disagreement-into-an-abstain-signal"]
provenance_urls: ["https://arxiv.org/html/2611.10335", "https://berktugberke.com/blogs/measuring-retrieval-quality-without-vanity-metrics", "https://www.infoq.com/articles/vector-search-hybrid-retrieval-rag/", "https://atlan.com/know/llm-wiki-vs-rag-knowledge-base/", "https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://arxiv.org/html/2607.10491", "https://arxiv.org/abs/2005.11401"]
refutation_status: "untested"
answers_questions: ["How should abstention thresholds and slice-level recall gates be re-tuned after a bulk corpus import without re-labeling the whole corpus?"]
---

# Distribution shift forces recalibration of the evidence gates, not re-labeling

Agent synthesis

Distribution shift after a bulk corpus import forces recalibration of the evidence gates, not a re-labeling project. In [[notes-on-two-sided-conformal-evidence-sets-for-retrieval-augmented-generation|the Conformal Evidence Sets source]], calibrated inclusion degrades under transfer: on the FEVER side both sets under-cover, by 3 to 7 points for support and up to 12.7 points for refutation at alpha = 0.20. That is the mechanism behind the slice-level re-gate the [[corpus-growth-re-gates-a-fused-retriever|corpus-growth note]] demands: thresholds tuned at 500 documents over-retrieve at 50,000, and an aggregate score hides a catastrophic regression in one high-risk slice while FAQ trivia improves.

Recalibration is a quantile computation on the existing labeled evidence, not a re-label of the corpus. In [[notes-on-two-sided-conformal-evidence-sets-for-retrieval-augmented-generation|the Conformal Evidence Sets source]], group-stratified recalibration by page-name cluster, with per-group support thresholds when at least 30 calibration examples are available, recovers near-nominal support coverage at alpha = 0.05 and substantially cuts the support-side gap at alpha = 0.10 and 0.20; the refutation-side gap is not addressed by support-only stratification. The choice of calibration target is a use-case decision: existential inclusion suits triage of one trustworthy passage, while universal inclusion suits audit and citation rendering, at the price of a 2.5x larger set (mean 8.31 passages at 0.916 universal coverage vs 3.26 at existential). Exchangeability stays a prerequisite, and when retrieval misses the relevant evidence the guarantee is void, regardless of any threshold.

Coverage and verdicts must be reported separately. In [[notes-on-two-sided-conformal-evidence-sets-for-retrieval-augmented-generation|the Conformal Evidence Sets source]], a weaker roberta-large-mnli scorer keeps support coverage within 1.4 to 3.1 points of nominal but inflates sets past 6.7 passages and drops verdict accuracy from 0.898 to 0.516, and raising the dominance margin delta helps only under a strong scorer. The same routing logic appears in [[uncertainty-evidence-fusion-turns-source-disagreement-into-an-abstain-signal|the uncertainty-fusion note]]: conflict becomes a route decision, not a prompt detail, and a calibrated support set does not rescue an unreliable verdict.

Re-run the labeled slice set after each bulk import, recompute per-side conformal thresholds on the new index, report slice-reported coverage next to the verdict accuracy, and abstain rather than certify when the labeled evidence shows the retrieved pool is unsupported. Do not trust a single aggregate score to carry the release.

## Where it comes from

- [[notes-on-two-sided-conformal-evidence-sets-for-retrieval-augmented-generation|Two-Sided Conformal Evidence Sets for Retrieval-Augmented Generation]]

## What this builds on

- [[corpus-growth-re-gates-a-fused-retriever|Corpus growth re-gates a fused retriever]]
- [[uncertainty-evidence-fusion-turns-source-disagreement-into-an-abstain-signal|Uncertainty-evidence fusion turns source disagreement into an abstain signal]]
