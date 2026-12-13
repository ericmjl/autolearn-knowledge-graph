---
type: "evergreen"
title: "Judge scores fail through two channels: authorship labels and output style"
created_at: "2026-12-13T12:14:09Z"
updated_at: "2026-12-13T12:14:09Z"
inputs: ["notes-on-know-thy-judge-on-the-robustness-meta-evaluation-of-llm-safety-judges", "self-and-other-labels-not-output-quality-drive-llm-judge-bias"]
provenance_urls: ["https://hersh-gupta.github.io/tldr-responsible-ai/Safety-and-Alignment/Know-Thy-Judge---On-the-Robustness-Meta-Evaluation-of-LLM-Safety-Judges", "https://aclanthology.org/2026.findings-emnlp.1571/", "https://aws.amazon.com/blogs/machine-learning/detect-hallucinations-for-rag-based-systems/", "https://en.wikipedia.org/wiki/Retrieval-augmented_generation", "https://en.wikipedia.org/wiki/Large_language_model"]
refutation_status: "untested"
answers_questions: ["How do LLM judges behave under adversarial outputs designed to look like the judge's own label, and which countermeasures hold up?"]
---

# Judge scores fail through two channels: authorship labels and output style

Agent synthesis

Judge scores fail through two channels, and one calibration pass cannot cover both. Authorship drives the first: under blind evaluation the bias between self- and other-labeled outputs disappears, but once quality is held fixed, the labels alone shift scores bidirectionally, even with no model named, according to [[self-and-other-labels-not-output-quality-drive-llm-judge-bias|the label-bias note]]. Style drives the second: according to [[notes-on-know-thy-judge-on-the-robustness-meta-evaluation-of-llm-safety-judges|the robustness source]], restating the same content in storytelling style pushed false negative rates up by 0.24 for HarmBench, 0.20 for ShieldGemma and 0.10 for WildGuard, while human annotators stayed near-perfect across styles, and a Prepend + Append Benign attack turned WildGuard into a judge that missed 100% of harmful content. Bullet points nudged all judges the other way, HarmBench resisted the attacks best yet still weakened under Append Long Benign, and longer benign appendages eroded effectiveness steadily.

The two channels are orthogonal. According to [[self-and-other-labels-not-output-quality-drive-llm-judge-bias|the label-bias note]], identical outputs score differently once the authorship signal is present. According to [[notes-on-know-thy-judge-on-the-robustness-meta-evaluation-of-llm-safety-judges|the robustness source]], the text around the verdict flips the score on identical safety content. A judge calibrated on quality and authorship still misclassifies harmful output that is restyled or wrapped in benign text, and a judge stress-tested only on adversarial formats can still inflate self-labeled outputs. General-purpose judges, such as Atla Selene Mini, proved even more vulnerable to these attacks than the specialized safety judges.

The countermeasure is a dual-axis eval, not one audit. Score the judge across authorship labels with quality fixed, then across styling and adversarial formats with the safety content held constant, and take the larger of the two swings as the problem. Judge failures hide in the gap between the two channels, which is where a single pass of calibration against human labels falls short.

## Where it comes from

- [[notes-on-know-thy-judge-on-the-robustness-meta-evaluation-of-llm-safety-judges|Know Thy Judge - On the Robustness Meta-Evaluation of LLM Safety Judges]]

## What this builds on

- [[self-and-other-labels-not-output-quality-drive-llm-judge-bias|Self- and other-labels, not output quality, drive LLM judge bias]]
