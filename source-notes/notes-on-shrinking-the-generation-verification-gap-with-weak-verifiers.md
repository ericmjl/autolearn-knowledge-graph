---
type: "source-note"
title: "Notes on: Shrinking the Generation-Verification Gap with Weak Verifiers"
raw: "shrinking-the-generation-verification-gap-with-weak-verifiers"
url: "https://arxiv.org/html/2506.18203v1"
created_at: "2026-12-18T03:04:25Z"
updated_at: "2026-12-18T03:04:25Z"
---

# Notes on: Shrinking the Generation-Verification Gap with Weak Verifiers

- Source: [[shrinking-the-generation-verification-gap-with-weak-verifiers]]
- Link: <https://arxiv.org/html/2506.18203v1>

## What it says

The paper studies how to combine many weak, imperfect verifiers into a stronger selector for repeated sampling. Naive unweighted averaging of verifier scores underperforms weighted ensembles by up to 11.2 points, but the weights are usually learned from labeled data. The Weaver framework binarizes verifier outputs, discards uninformative verifiers, estimates each verifier's accuracy with a weak-supervision latent-variable model, and combines the votes into a weighted score. At 70B scale, Weaver reaches 87.7% average accuracy across reasoning and math tasks, within 0.5% of OpenAI's o3-mini, and a distilled 400M cross-encoder keeps 98.2% of the gain while cutting inference FLOPs by 99.97%.

## Claims drawn from this source

- **Naive unweighted averaging of weak verifier scores is insufficient.** Individual verifier success rates span up to 37.5%, so the implicit uniform-weight assumption in naive averaging lets low-quality verifiers dominate and degrade accuracy.
- **Weighted ensembles beat naive averaging by up to 11.2 points.** With 50,000 labeled query-response pairs, a learned weighted ensemble reaches up to 11.2 points higher success rate than the naive ensemble; dropping to 1% labeled samples loses 20.1% on average.
- **Weaver recovers weighted ensembling with minimal labeled data.** Weaver binarizes verifier scores, filters out low-quality verifiers, and uses a weak-supervision latent-variable model to estimate each verifier's accuracy parameters from the distribution of scores, then weights the ensemble by those estimates.
- **Weaver improves over repeated sampling baselines by double digits.** Weaver beats unweighted averaging by 17.1% and majority voting by 13.5% (15.5% in the results section), and improves over Pass@1 by 17.9% for 8B models and 14.5% for 70B models.
- **Weaver narrows the generation-verification gap at 70B scale.** With Llama 3.3 70B generating 100 samples per query, Weaver reaches 87.7% average accuracy, within 0.5% of o3-mini (88.2%) and 4.2% of the Pass@100 oracle upper bound.
- **Weak-to-strong verification holds at small generator scale.** Weaver at the 8B scale comes within 1.6% of majority voting at the 70B scale, and aggregating 1 to 15 verifiers adds up to 8.5% over the top-1 verifier.
- **A distilled cross-encoder keeps nearly all of Weaver's gain.** A 400M-parameter cross-encoder trained on Weaver's pseudolabels retains 98.2% of the performance while reducing compute cost by more than three orders of magnitude, saving 99.97% of the FLOPs, at 0.57% higher cost than generation alone.
