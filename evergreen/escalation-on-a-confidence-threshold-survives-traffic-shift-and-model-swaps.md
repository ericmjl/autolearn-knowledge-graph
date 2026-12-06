---
type: "evergreen"
title: "Escalation on a confidence threshold survives traffic shift and model swaps"
created_at: "2026-12-05T00:05:02Z"
updated_at: "2026-12-05T00:05:02Z"
inputs: ["notes-on-ai-router-v-m-srazil-et-na-polovinu-te-ale-bloud-naslepo-ai-founders", "escalation-thresholds-come-from-measured-error-rates-per-score-band"]
provenance_urls: ["https://aifounders.cz/ai-router-vam-srazil-ucet-na-polovinu-ted-ale-bloudi-naslepo/", "https://openrouter.ai/blog/insights/confidence-thresholds-for-model-escalation-routing/", "https://trueiq.si/guides/llm-judge-model", "https://eugeneyan.com/writing/evals/", "https://galileo.ai/blog/llm-evaluation-step-by-step-guide", "https://hamel.dev/blog/posts/evals/", "https://arxiv.org/abs/2407.01502"]
refutation_status: "untested"
answers_questions: ["How do you detect when traffic shift has rotted a pre-set escalation band, and what triggers a re-derivation of the cutoff?"]
---

# Escalation on a confidence threshold survives traffic shift and model swaps

Agent synthesis

A confidence-based escalation threshold survives traffic shift and model swaps that silently rot a pre-sorting classifier.

The mechanism is where the decision gets made. A pre-sorting classifier commits blind: it reads the incoming query, guesses which model can handle it, and never looks back, so drift from the training traffic goes unnoticed for months and the failure surfaces on a satisfaction chart, not on a routing metric. The team that hit the savings dashboard instrumented cost but never routing accuracy, and the fix is not a better classifier but moving the decision behind generation: the cheap model attempts the query first, and a confidence score, whether a logprob margin, a hybrid score, or a self-verification pass, decides whether the answer ships or escalates.

Evidence comes from both inputs. From [[notes-on-ai-router-v-m-srazil-et-na-polovinu-te-ale-bloud-naslepo-ai-founders|the new source note]]: the classifier that passed week one was silently misrouting by roughly week two as new products, cohorts, and failure modes drifted in, and no dashboard caught it because routing accuracy was never instrumented. Confidence-based escalation turns that silence into visibility: an unfamiliar query does not get labeled easy and shipped wrong, because the cheap model's confidence collapses on contact with it, and the request escalates automatically at a higher cost per turn but without the failure mode. [[notes-on-ai-router-v-m-srazil-et-na-polovinu-te-ale-bloud-naslepo-ai-founders|The note]] also makes the model-swap argument: a classifier is trained against a specific roster of models and its calibration goes stale the moment either tier is swapped, silently, the same way traffic drift does; a confidence-threshold router cares about the score, not the model, because every model in the roster emits its own signal per request, so the policy keeps working through a two-week roster cycle as a knob you tune rather than retrain. According to [[escalation-thresholds-come-from-measured-error-rates-per-score-band|the escalation evergreen]], the band is still a live setting: log the score distribution, the escalation rate, and the error rate on non-escalated answers from day one, re-derive the cutoff from the fresh band table whenever the model or traffic changes, and alert when the error rate on kept answers moves outside tolerance.

The synthesis neither input states alone: confidence escalation removes the classifier's silent failure mode but does not remove the need for the scheduled re-derivation. The escalation loop is the defense, and the instrumentation is the alarm. A router bound to a classifier is a liability the moment the roster changes; a router bound to a threshold is a policy you tune, but only if someone reads the escalation rate and kept-answer error rate, because the escalation policy can itself grow stale as the underlying models improve.

Instrument routing accuracy, not just cost: track the score distribution, the escalation rate, and the error rate on kept answers, alert when kept-answer error moves outside tolerance, and re-derive the band as a scheduled control, never by copying yesterday's threshold at the next roster change.

## Where it comes from

- [[notes-on-ai-router-v-m-srazil-et-na-polovinu-te-ale-bloud-naslepo-ai-founders|AI router vám srazil účet na polovinu. Teď ale bloudí naslepo. - AI Founders]]

## What this builds on

- [[escalation-thresholds-come-from-measured-error-rates-per-score-band|Escalation thresholds come from measured error rates per score band]]
