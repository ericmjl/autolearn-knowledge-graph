---
title: "Detection Is Not Early Warning: Evaluating Token-Level Alarms on Language Model Failures"
type: "raw-source"
url: "https://hub.valency.io/works/W_uja6fz5f_v1"
author: "MN LS LB Marco De Negri, Luca Sartori, Lorenzo Baggi"
publication: "Valency Hub"
published: "2026-11-14"
archived: "2026-12-06T02:01:39Z"
created: "2026-12-06T02:01:39Z"
date: "2026-12-06"
---

> [!quote] Original source
> **Author(s):** MN LS LB Marco De Negri, Luca Sartori, Lorenzo Baggi  
> **Title:** Detection Is Not Early Warning: Evaluating Token-Level Alarms on Language Model Failures  
> **Published in:** Valency Hub  
> **Date:** 2026-11-14  
> **Original:** <https://hub.valency.io/works/W_uja6fz5f_v1>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-detection-is-not-early-warning-evaluating-token-level-alarms-on-language-model-failures|Source note]]
Themes: [[Evals and agent quality]]
Why it was archived: Does token-level supervision for activation probes actually fire earlier than first-alert scores?

## Archived text

WorksComputer Science

Detection Is Not Early Warning: Evaluating Token-Level Alarms on Language Model Failures

Abstract

Many failures of language models begin at a specific token, the onset. A monitor that reads the model during generation can classify the finished response, detect the failure once it is under way, or warn before it begins, and only a warning leaves time to stop or steer the generation. Monitors are usually evaluated with response-level metrics such as AUROC, which ignore when the monitor fires. We introduce PREWARN, an evaluation protocol for any failure with an annotated onset. It calibrates each monitor's threshold on validation data to an error rate chosen for the application, runs the monitor, and scores its alarms relative to the onset on all three tasks. As a case study we apply it to repetitive degeneration in three open language models, with early warning as the main task, using linear probes on activations and six untrained baselines. Response-level metrics saturate on this failure, and a rule that reads only the response length scores almost perfectly, while probes that AUROC ranks as equal warn very differently under PREWARN. Probes warn before the onset on most degenerate responses of two of the three models, low-rank adapters below the probe more than double the share of tokens just before the onset that it flags, largely by flagging degenerate responses long before the onset, and no untrained baseline warns much more often than random alarms. We release the probes with calibrated thresholds at https://huggingface.co/collections/marcodene/prewarn-degeneration-probes

Introduction

Many failures of language models begin at a specific token, the onset. From that token on, a response may, for example, turn harmful [23], make unsupported claims [26], or fall into a repetition loop that runs until the token budget is exhausted [14, 36, 29]. A monitor that reads the model during generation can serve three tasks: response classification gives one verdict on the finished response, failure detection raises an alarm once the failure is under way, and early warning raises one before it begins. Only an early warning leaves time to stop, steer or resample the generation before any of the failure is produced [23, 13, 43]. We ask how such monitors should be evaluated, focusing on early warning, with repetitive degeneration as the case study.

Linear probes on model activations are a cheap way to build such monitors. They have been trained to detect deception [10], high-stakes interactions [25], hallucinated entities [27] and repetition loops [38, 42, 7], and are scored as classifiers of whole responses, entities, text chunks or sentences, with AUROC, accuracy, \(F_1\) or recall at a fixed false-positive rate. Because every unit after the onset counts as a positive, these metrics reward flagging the failure, not flagging it early. A probe that fires only once the failure is visible in the text scores as well as one that fires before it begins (Figure 1, left).

To score early warning, an evaluation needs two things: an annotated onset, so that alarms before it can be scored separately from those after it, and a threshold fixed in advance at the error rate the monitor will be deployed with, so that the monitor is evaluated as it will be used. Evaluations that report timing each miss at least one of these. Li et al. [ [23] report how much of the response their monitor of harmful content reads before stopping it, not whether the harm had already begun. Evaluations that locate the onset either count an earlier alarm the same as one raised in the first unsafe sentence [Kavumba et al., 2026] or give it no credit [32, 18]. Huang et al. [ [16] fix the false-alarm rate, but label only whether a run failed, so they measure how early an alarm comes from the end of the run. Duan et al. [ [7] credit only alarms raised before repetition starts, but tune their threshold for detection. Section A.1 covers related work in full.

We propose PREWARN (pre-onset warning evaluation), a protocol for monitors of any failure with an annotated onset. It fixes each monitor’s threshold on validation data at a chosen error rate and evaluates the monitor on each of the three tasks, measuring its alarms relative to the onset (Figure 1, right). Which error to fix, and at what rate, depends on the failure at hand. For repetitive degeneration we fix the share of healthy (non-degenerate) responses that raise an alarm, the false-alarm budget. For harmful content, a missed failure can cost more than a false alarm [23], so one may instead fix the false-negative rate.

We apply PREWARN to repetitive degeneration in APERTUS-8B-INSTRUCT [31], LLAMA-3.1-8B-INSTRUCT [11] and MISTRAL-7B-INSTRUCT [19], sampled stochastically without balancing the classes, and test whether response-level metrics, the standard for response classification, also identify the monitors that warn early. For repetitive degeneration they do not. Only a few percent of responses degenerate, so a monitor that never alarms is highly accurate, and since every degenerate response runs to the token limit, a rule that only checks length reaches an almost perfect AUROC, though it fires only once the budget is spent and so can never warn.

Probes that AUROC ranks as equal warn very differently under PREWARN, and on APERTUS, selecting by AUROC picks one that warns less. Frozen probes, which read the model’s own activations, raise their first alarm before the onset on most loops of APERTUS and LLAMA, while on MISTRAL they mostly fire after the onset and work better as detectors. Low-rank adapters trained below the probe more than double how much of the window just before the onset it flags, mostly with flags long before it, but barely raise how often the first alarm precedes it. None of six untrained baselines, which read only the text or the model’s confidence, warns much more often than random alarms.

Our contributions are:

- PREWARN, a protocol that evaluates token-level monitors of any failure with an annotated onset on all three tasks, at an error rate fixed in advance (§ 3).
- Evidence that response-level AUROC and accuracy saturate on repetitive degeneration and only weakly predict which probes warn early (Section 4.2).
- A comparison with untrained baselines, in which only the probes warn before most loops on two of three models, and an analysis of what low-rank adapters add (§ 4.3 to 4.5).
- Frozen and adapted linear probes for APERTUS, LLAMA and MISTRAL, released with thresholds calibrated at 1%, 5% and 10% at huggingface.co/collections/marcodene/prewarn-degeneration-probes.

The code for training, scoring and evaluating the probes is available at github.com/swiss-ai/degeneration-probe.

Preliminaries

Responses and activations. We study a decoder-only Transformer \(f\) with \(L\) layers, numbered 0 to \(L-1\), and hidden size \(d\). A response \(r = (r_1, \ldots, r_T)\) is sampled from \(f\) given a prompt, and \(h_t^{(\ell)} \in\mathbb{R}^d\) is the residual-stream activation after layer \(\ell\) when token \(r_t\) is generated.

Failures and onset. We consider failures that begin at a specific token. A response fails, \(F(r) = 1\), if it contains the failure, and is healthy, \(F(r) = 0\), otherwise. The onset \(o(r)\) of a failing response is the position of the first token of the failure, and is annotated together with \(F(r)\). Our case study is repetitive degeneration, where a response fails if it enters a repetitive pattern that persists until the token budget is exhausted, and the onset is the first token of the first loop (§ 4.1).

Scorers and monitors. A scorer assigns a score \(s_t \in[0, 1]\) to every position \(t\) using only information available when \(r_t\) is generated, such as the prefix or the activation \(h_t^{(\ell)}\), so it can run during decoding. A monitor runs a scorer with a threshold \(\tau\): position \(t\) is flagged when \(s_t \ge\tau\), and the first alarm \(\alpha_r\) of a response is its first flagged position, with \(\alpha_r = \infty\) if none is flagged.

Monitoring tasks. A monitor serves one of three tasks (§ 1, Figure 1). Response classification asks whether \(F(r) = 1\) once the response is complete. Failure detection asks whether the failure is under way at position \(t\), that is, whether \(t \ge o(r)\). Early warning asks whether \(t\) lies in the warning window, the \(W\) positions just before the onset, \(o(r) - W \le t &lt; o(r)\).

Prewarn

PREWARN evaluates a monitor on the three tasks for any failure with an onset. It needs the token scores of a scorer on a validation and a test split, the labels of both splits, that is, which responses fail and where their onset lies, and an error budget \(\beta\), the highest rate of one kind of error the monitor may make. Which error is bounded, and at what rate, depends on the task and the application, and is left to whoever deploys the monitor. The protocol has three steps.

Step 1: Calibrate the threshold. The threshold \(\tau\) is set to the lowest value at which the monitor’s error rate on the validation split stays within the budget, then held fixed on the test split, so that the monitor is evaluated as it will be deployed. For repetitive degeneration we choose \(\beta\) to be the false-alarm budget, the largest share of healthy responses allowed to raise an alarm. With \(\mathcal{H}\) the healthy validation responses, the threshold is

Step 2: Run the monitor. The monitor runs the scorer with \(\tau\) over every test response, which gives the flags and the first alarm \(\alpha_r\) of each response (§ 2). A monitor may also require several consecutive flags before it raises an alarm; Section A.9 examines this variant.

Step 3: Score the alarms against the onset. Let \(\mathcal{F}\) be the failing responses of a split and \(\mathcal{A} \subseteq\mathcal{F}\) those that raise an alarm. \(A\) coverage is the share of flagged positions in a range, pooled over the responses in \(\mathcal{F}\). We group the metrics by the task they measure, as in Table 1.

- Response classification. The response-level metrics are the AUROC and the best accuracy of the response score \(\max_t s_t\).
- Failure detection. The detection rate (Detection) \(|\mathcal{A}|/|\mathcal{F}|\) is the share of failing responses that raise an alarm at all. Post-onset coverage (Post) is the coverage of the positions \(t \ge o(r)\).
- Early warning. Warning coverage \(\operatorname{Warn}_{W}\) is the coverage of the warning window, with \(W = 256\). The early-warning rate (Early) is the share of responses in \(\mathcal{A}\) whose first alarm precedes the onset, \(\alpha_r &lt; o(r)\). The lead (Lead) is the median of \(\alpha_r - o(r)\) over \(\mathcal{A}\), negative when the first alarm is a warning and positive when it is a detection. Early and Lead are computed over \(\mathcal{A}\) only, so they are read together with the detection rate. Warning coverage rises when a scorer simply flags more tokens everywhere, so it is read together with pre-window coverage (below), and the early-warning rate is read against random alarms, a chance reference that flags each token with a fixed probability calibrated to the same budget. Their first alarm is equally likely to fall anywhere in a response, so their early-warning rate reflects only where the onsets lie, and a scorer warns only to the extent that it exceeds this level.
- Other. Pre-window coverage (Pre) is the coverage of the positions before the warning window, \(t &lt; o(r) - W\). Pre has no preferred direction, since a high value can reflect an early judgement that the response will fail or flags unrelated to the onset. The false-alarm rate (FA) is the share of healthy responses of a split that raise an alarm. Calibration sets it to at most \(\beta\) on validation, and on a test split it shows whether the threshold carries over.

We call the detection and early-warning metrics the onset-aligned metrics. Section A.3 gives the full definitions.

Probes for early warning. We propose linear probes on activations as scorers for early warning, with the training strategy and selection rule below, which did best among the 26 strategies we compared on degeneration (Section A.4). A probe reads the residual stream at one layer, \(s_t = \sigma\left(w^\top\operatorname{LN}(h_t^{(\ell)}) + b\right)\), where the affine parameters of the layer norm are trained together with \(w\) and \(b\). A frozen probe trains only these parameters and reads the generator’s own activations as they are computed, so it needs no extra forward pass. An adapted probe also trains rank-16 LoRA adapters [15] on every linear projection of the attention and MLP sublayers of layers 0 to \(\ell\), jointly with the probe, as O et al. [2025] do for hallucination probes. Since the generator itself must stay unchanged, an adapted probe needs a second forward pass through the adapted layers.

Probes are trained with binary cross-entropy on a target that is positive from \(K = 256\) tokens before the onset onward, \(y_t = 1[t \ge o(r) - K]\), which asks the probe to fire before the failure is visible in the text, on positions drawn from a window around the onset (Section A.4). Frozen and adapted probes are trained at every layer from 1 to \(L - 1\), and we select the layer and checkpoint with the highest validation \(\operatorname{Warn}_{256}\) at \(\beta= 1\%\) among those whose post-onset coverage is at least 0.3, so that a probe is not chosen for warnings it raises without detecting the failure that follows.

Experiments

Experimental setup

Models and responses. We apply Prewarn to repetitive degeneration in Apertus-8B-Instruct [31], Llama-3.1-8B-Instruct [Graffiori et al., 2024] and Mistral-7B-Instruct [19], all with \(L = 32\). For each model we sample 10 responses to each of 3,630 prompts from seven sources that span mathematics, code, instruction following and medical reasoning, with temperature 0.7, top-\(p\) 0.9 and at most \(T_{\max} = 4096\) new tokens. A response is terminated if it emits the end-of-sequence token before \(T_{\max}\), and capped otherwise. Splits are assigned per prompt. Five sources provide the training, validation and in-domain test prompts (1,701, 364 and 365), and two are held out entirely and used only for testing (1,200 prompts).

Labels. Since every degenerate response is capped, only capped responses need a label, and since repetition can also be legitimate, as in enumerations or code, CLAUDE SONNET 5 assigns it as an LLM judge [45]. It reads the prompt and the response and quotes where the loop begins, which we locate in the tokens to obtain \(o(r)\). Terminated responses are healthy, and capped responses the judge cannot rule on are left out. We then review by hand every capped response of both test splits of each model, and confirm the label and the onset, move the onset, or overturn the label. The main text reports on this human-verified test split. The reviewers confirm 97% to 99% of the judge’s degenerate labels and keep its onset for 74% to 92% of the confirmed responses (Section A.2).

Baselines. Each baseline is a fixed formula with no learned weights that uses only information available when \(r_t\) is generated, so it can run during generation. We group them with the probes by what they read: only the length of the response, the emitted tokens, the generator’s confidence in them, or its activations. The token-cap rule scores the last token of a capped response 1 and every other token 0. Windowed seq-rep-n and rep/\(\ell\) measure how many of the last \(S\) tokens repeat earlier ones [36], and the repeated-n-gram rule counts how often the \(n\)-gram ending at \(t\) has already occurred, a criterion Pipis et al. [2026] use to label looping responses. Windowed entropy and windowed negative log-probability invert the generator’s average uncertainty over the last \(S\) tokens, since a loop is generated with high confidence, and are standard comparisons for probes that detect hallucinations [24, 27]. Section A.6 gives the definitions. The window \(S\), the look-back \(\ell\) and the \(n\)-gram size \(n\) are chosen per model on validation with the rule that selects the probes, so each baseline is tuned and calibrated as the probes are.

Reported probes. Except in Q1, which compares training strategies on APERTUS, all experiments use the three models and the probes of § 3, with three seeds per probe. For each model we report the frozen probe at its selected layer (15 for APERTUS and LLAMA, 5 for MISTRAL), the adapted probe at the same layer, so that only the adaptation differs, and the adapted probe at its own selected layer (30, 6 and 11), which also changes how many layers are adapted. Unless stated otherwise we report \(\beta= 5\%\) on the human-verified in-domain test split, as the mean \(\pm\) one standard deviation over seeds. Section A.7 reports the judge-labelled in-domain test split and the held-out split under both labels, and Section A.8 reports \(\beta= 1\%\) and \(\beta= 10\%\).

We organise the experiments around four questions.

- Q1 Can response-level metrics tell which scorers warn early?
- Q2 Do linear probes warn before the onset on every model?
- Q3 What does low-rank adaptation add to the probe?
- Q4 Do untrained baselines warn as early as the probes?

Q1: Can response-level metrics tell which scorers warn early?

Since our case study is early warning of degeneration, we evaluate the probes with the early-warning metrics of PREWARN. We first show why the response-level metrics of prior work cannot do this.

Setup. We compare four scorers on APERTUS at layer 15 on the three monitoring tasks of § 2: the token-cap rule of § 4.1, which fires based only on the length of the response, the adapted probe, and the two frozen probes with the highest and the lowest validation AUROC at this layer among the training strategies whose three seeds all pass the post-onset floor (Section A.5). We also read the frozen probe of Figure 3 across layers.

Only the onset-aligned metrics show how differently the scorers perform, both at one layer and across layers. On response classification the four scorers are indistinguishable, and the token-cap rule reaches the highest best accuracy (Figure 2a). The detection rate, which like AUROC counts whole responses, is close to 1 for all four (Figure 2b). Differences appear only in the metrics that take the onset into account. Post-onset coverage singles out the token-cap rule, which flags almost none of the loop, while the three probes flag most of it (Figure 2b). The early-warning metrics also differ between the three probes, and warning coverage, which our selection rule uses, differs most, with the adapted probe covering more than three times as much of the warning window as either frozen probe (Figure 2c). Response-level metrics miss these differences because they score a response by its highest token score, wherever that token lies. For example, keeping only that token, which usually lies deep inside the loop, removes almost every early warning but leaves AUROC unchanged (Table 4 in Section A.5). The same pattern holds across layers (Figure 2d). AUROC, which is 0.5 for a random scorer and 1 for a perfect one, stays above 0.96 at every layer, and best accuracy varies by less than 3%, so every layer separates degenerate from healthy responses about equally well. Warning coverage is seven times higher at the best layer than at the worst, so the early signs of degeneration are much easier to read at some layers than at others.

AUROC ranks the probes consistently, but not by how much they warn. In Figure 2a and in the zoom of Figure 2d, the response-level metrics differ little between scorers and layers, but they still show an ordering. We rank the 27 probes of Table 3 by each metric on validation and compare with their ranking on test (Table 5). The ranking by AUROC reproduces itself on test (Kendall’s \(\tau= 0.79\), against 0.53 for best accuracy), so the ordering of AUROC is not noise, but it agrees only weakly with the test ranking by warning coverage (\(\tau= 0.33\)). The ranking by validation warning coverage predicts it closely (\(\tau= 0.94\)), so our selection rule uses validation warning coverage. For example, at layer 15, selecting by validation AUROC would pick a frozen probe that covers less than a third as much of the warning window as the adapted probe.

Q2: Do linear probes warn before the onset on every model?

Since only the onset-aligned metrics tell scorers apart by when they fire, we use them from here on, and ask whether the probes trained for early warning (§ 3) warn before the onset, and on which models.

Probes on Apertus and Llama warn before most loops. On APERTUS and LLAMA the early-warning rate of the frozen and the adapted probe is above one half and well above that of random alarms, and the median first alarm comes 137 to 232 tokens before the onset (Figure 3c,Figure 3d). The probes also flag a larger share of the warning window than of tokens before it, with warning coverage 1.4 to 3 times pre-window coverage (Figure 3b), which suggests a signal of the coming loop.

Probes on Mistral fire mostly after the onset. On MISTRAL the early-warning rate of every probe stays below one half, although above that of random alarms, and the median first alarm comes after the onset (Figure 3c,Figure 3d). Warning coverage is close to pre-window coverage, so the probes flag the same share of tokens in the warning window as before it and find no clear signal of the approaching loop (Figure 3b). Their detection rate is still 0.99 (Table 1), so on MISTRAL the probes are useful for failure detection but not for early warning. This holds for adapted probes too. Adaptation cannot add information absent from the response so far, only make it easier for a linear probe to read, so on MISTRAL the signal of the coming loop may be weak or absent until the loop begins (Section 4.4).

The error budget carries over to test, but frozen probes warn less on held-out sources. At the 5% budget, the thresholds fixed on validation give every probe a false-alarm rate of 4.5% to 5.6% on test and below 1% on the held-out sources (Table 12 in Section A.7). There, the frozen probes of LLAMA and MISTRAL still raise an alarm on almost every degenerate response, but their early-warning rate drops to 0.20 and 0.12 and their median first alarm comes after the onset. The adapted probes degrade less and warn before almost all of the 24 degenerate held-out responses of APERTUS.

Q3: What does low-rank adaptation add to the probe?

The adapted probes of Q2 flag more of the warning window than the frozen ones, so we now analyse what low-rank adaptation adds to the probe, where the added flags fall and how to interpret them.

Adaptation more than doubles warning coverage but barely raises the early-warning rate. We first compare the frozen probe with the adapted probe at the same layer, which differ only by the LoRA adapters. On every model adaptation more than doubles warning coverage and raises post-onset coverage, but it barely raises the early-warning rate (Table 1), so most of the early warning is already present in the frozen probe. The early-warning rate counts a response once, at its first alarm, so adding flags to a response that already has one before the onset does not raise it. Pre-window coverage rises with warning coverage, so many of the added flags fall long before the onset. Reading the adapted probe at its own layer shows the same behaviour. Since the probe stays linear, these changes come from the representation it reads. In Section A.10 we project the activations of one degenerate response per model onto their first two principal components and show that, at the frozen probe’s layer, the tokens before the warning window, in it and after the onset overlap, while after adaptation they fall in largely separate regions (Figure 6).

On Apertus and Llama, adaptation adds flags long before the onset, which on Llama may partly track response length. Figure 4 shows where the added flags fall. On APERTUS and LLAMA the frozen probe flags more tokens as the onset approaches. The adapted probes show the same rise, shifted up by a level of flags already present more than a thousand tokens before the onset (top row). Much of the gain therefore comes from flags spread over the whole degenerate response, as for the long-window repetition rules of Section 4.5. On healthy responses every probe flags more the longer the response runs (bottom row). On APERTUS the adapted probes flag more of a degenerate response long before its onset than of a healthy response at any of the first 2,048 positions, which suggests a judgement, made long before the onset, that the response will degenerate. On LLAMA healthy responses reach the same level once they run long enough, so these flags may partly reflect how long the response has run. On both models the onset typically comes after a healthy response has ended, so position alone carries part of the label, and the probes may partly rely on it.

On Mistral, adaptation raises flags evenly before the onset, not toward it. On MISTRAL all three probes flag every position before the onset at about the same rate and rise only after it. Adaptation raises this rate without adding a rise toward the onset, which keeps warning coverage close to pre-window coverage (Figure 3b).

Q4: Do untrained baselines warn as early as the probes?

Finally, we ask whether the warning of the probes could also come from the baselines of § 4.1, which need no training. Table 1 compares them with the probes on the three tasks.

Every scorer has a high AUROC, and the token-cap rule the highest on two models. As in Q1, response classification tells the scorers apart least. Every scorer but random alarms and the repeated-\(n\)-gram rule on LLAMA has an AUROC above 0.95, and the token-cap rule has the highest AUROC on LLAMA and MISTRAL, although its only flag falls on the last token of a capped response, after the loop has filled the budget. On APERTUS the adapted probe at layer 30, which covers the most of the warning window, has a lower AUROC than both the token-cap rule and rep/\(\ell\). Ranking by AUROC would again not select the scorers that warn.

The adapted probes flag most of the loop, but on Mistral the long-window repetition rules flag more. Every scorer raises an alarm on at least 81% of the degenerate responses, and most on nearly all of them, so the ranking on failure detection comes down to post-onset coverage. The adapted probes flag the largest share of the loop on APERTUS and LLAMA, while on MISTRAL windowed seq-rep-\(n\) and rep/\(\ell\) flag more. The text baselines measure repetition in the emitted tokens, which appears only once the loop has completed its first cycle, and the confidence baselines measure how confidently the generator predicts the next token, which rises only once tokens repeat the previous cycle. Both appear after the onset, so these baselines can detect the loop but not warn of it.

The probes warn earliest on every model, and no baseline warns much more often than random alarms. On every model the probes have the highest early-warning rate and the earliest median first alarm, and on APERTUS and LLAMA they are the only scorers with an early-warning rate above one half. No baseline warns much more often than random alarms, and the token-cap, repeated-\(n\)-gram and confidence rules warn less often. Windowed seq-rep-\(n\) and rep/\(\ell\) cover more of the warning window than the frozen probe on every model, but warning coverage is not read alone (§ 3). They flag much of the text before the warning window too (Pre), and their first alarm comes well after the onset, so they do not pick up the coming loop but flag much of the response. Both select windows of 1,024 to 4,096 tokens on validation (Table 8 and Table 9), so their score measures how repetitive the response has been so far, and a response that repeats itself from the start is flagged throughout, warning window included. The adapted probe at its own layer still flags 2.5 and 1.5 times as much of the warning window as the best baseline on APERTUS and LLAMA and is within one standard deviation of windowed seq-rep-\(n\) on MISTRAL.

Conclusion

We asked how a token-level monitor of a language model failure should be evaluated, and whether linear probes on activations can warn of repetitive degeneration before it begins. Response-level metrics score whether a response fails, not when a monitor fires, and for repetitive degeneration they rate every scorer as near-perfect, including a length-only rule. PREWARN instead calibrates the threshold on validation data at whichever error rate the task calls for, runs the monitor with that threshold, and scores every alarm against the annotated onset on all three tasks (§ 3). It needs only token scores, annotated onsets and an error budget, so it applies to any failure with an onset, such as harmful content [23] or hallucinated entities [27], which we leave to future work. Under PREWARN, probes that response-level metrics rate as equal differ widely in how much they warn (Section 4.2). Probes on APERTUS and LLAMA fire before the onset on most of the loops they flag, while on MISTRAL their median alarm comes after the onset (§ 4.3). Low-rank adaptation below the probe more than doubles warning coverage on every model, mostly with flags long before the onset, while the early-warning rate rises little (Section 4.4). No untrained baseline warns much more often than random alarms (Section 4.5).

The two kinds of probe suit different deployments. A frozen probe reads the generator’s own activations at no extra cost and already provides most of the early warning. An adapted probe flags much more of the warning window and of the loop, at the cost of a second forward pass through the adapted layers. On a model like MISTRAL, where neither warns before most loops, a probe is better used as a detector. Because the probes we release come with thresholds calibrated at 1%, 5% and 10%, they can directly trigger an intervention, such as stopping, resampling or steering the generation before the loop begins, a direction we have not yet explored.

Limitations

First, the lead times depend on the onset convention. We place the onset at the first token of the first loop, before the repetition is visible in the text, and a later convention would make every alarm come earlier relative to the onset. Second, under our definition of degeneration, a response that loops and then emits the end-of-sequence token counts as healthy, so our false-alarm rates are conservative. Third, some prompts call for repetition that is requested or informative, such as explicit requests to repeat, enumerations, brute-force search or code. These responses are labelled healthy, but we do not test whether the probes can tell such repetition apart from degeneration. Fourth, on APERTUS and LLAMA the onset usually comes after a healthy response has ended, so part of what the probes flag may reflect how long the response has run (Section 4.4). Fifth, the training strategy and selection rule of § 3 were chosen on degeneration alone. Another failure may call for a different strategy, or for scorers other than linear probes.

Acknowledgments and Disclosure of Funding

This research was supported by the ETH AI Center through an ETH AI Center postdoctoral fellowship to Anna Hedström. This work was supported as part of the Swiss AI Initiative by compute grant infra01 from the Swiss National Supercomputing Centre (CSCS) on Alps.

Appendix

Related work in full

Repetitive degeneration. Holtzman et al. [ [14] show that repetition, a long-standing failure of neural text generation, is most frequent under likelihood-maximising decoding, with 73.66% of greedy continuations ending in repetition, and Xu et al. [ [40] show that the more often a sentence already appears in the context, the more likely the model is to generate it again. Welleck et al. [ [36] trace repetition to the training objective and define the lexical measures seq-rep-n and rep/\(\ell\). The failure has re-emerged in reasoning models, where a loop consumes the remaining decoding budget [38, 7], and Pipis et al. [ [29] find that raising the temperature reduces looping without removing its cause.

Detectors of degeneration. Xie et al. [ [38] classify each chunk of a reasoning trace from the final layer, reaching 89.8–93.5% accuracy on R1-Distill-Qwen-7B at temperature 0, and stop the generation after two consecutive flagged long chunks (or five short ones). Yu et al. [ [42] detect recurrent generation from the similarity of MLP activation patterns across all layers, on prompts found by a search for inputs that trigger loops. Duan et al. [ [7] classify sentences from their last-layer states and accumulate the scores with a cumulative-sum rule. They count a detection only if it precedes a rule-based start of repetition, and report early-detection rates of 0.64–0.76 at false-positive rates of 0.24–0.34 and lead times of 1306–1872 tokens, with greedy decoding, balanced test sets and thresholds tuned on held-out data. Zhang et al. [ [44] read attention statistics and report that, averaged over responses, their score crosses moderate thresholds before the recorded onset, on loops induced by adversarial or missing-premise prompts, and Oladri et al. [ [28] probe residual states to predict that a reasoning model will exhaust its budget, with an AUROC of 0.61 on one model. These detectors read the model at a fixed place, the final layer or all layers together, although linear features are often most readable in the middle of the network [Skean et al., 2025]. We therefore read our probes at every layer. None of these works evaluates token-level alarms against an annotated onset under a fixed false-alarm budget, and none studies naturally occurring loops in non-reasoning instruction-tuned models under stochastic sampling.

Monitors for other failures with an onset. Linear probes on activations classify deceptive responses [10], reporting recall at a fixed false-positive rate on control data, classify high-stakes interactions [25], and flag hallucinated entities while they are generated [27]. Probes on prompt activations can also predict response-level behaviours, such as format failures or jailbreak compliance, before generation starts [1], but each prompt then gets a single prediction, so timing within the response is not evaluated. Streaming monitors of harmful content read each prefix and can halt the output [23, 32], and Kavumba et al. [ [21] forecast the harm of likely continuations from a prefix. Kavumba et al. [ [21] count an alarm as timely if it fires by the end of the first unsafe sentence, so an alarm raised before the unsafe content begins and one raised partway through that sentence count the same. Qwen Team [ [32] count an alarm as a hit only if it falls inside that sentence and report earlier alarms separately, without credit. StreamGuard reports false positives at a default threshold, and the latency evaluation of Qwen3Guard contains only unsafe responses. Sing Team [ [34] annotate where the unsafe part starts but score guards only with response- and token-level AUROC. Itkin [ [18] measures the delay of hallucination detectors after the annotated onset at a fixed per-token false-alarm rate, and charges an alarm raised before the onset as a miss. PreAct-Bench [39] asks LLM judges, guard models and a linear probe to predict, from an agent trajectory cut before the first overtly unethical step, whether the agent will act unethically, and scores them by \(F_1\) on balanced pairs without a false-alarm budget. Concurrent work fixes the false-alarm rate of language-model monitors on runs without the failure [33, 8, 9, 16] and argues that AUROC does not establish a valid alarm policy [9], but none credits alarms raised before an annotated onset. Huang et al. [ [16] warn of failures in agent runs at a budget set on successful runs, but take their labels from the final outcome only and measure lead time from the end of the run.

Evaluating early-warning systems. Seizure prediction evaluates sensitivity together with the false prediction rate, for a given prediction horizon and occurrence period [37], and clinical systems count an event as caught if an alarm fires within a window before it, reporting precision and alarms per patient-hour at a fixed event recall [17]. Security work compares attacks by their true-positive rate at a low false-positive rate, which AUROC hides [5]. Kamran et al. [ [20] report that the Epic Sepsis Model reaches an AUROC of 0.87 over all its predictions, but 0.62 on predictions made before sepsis criteria are met and 0.47 on predictions made before clinical recognition (the first culture, lactate, antibiotic or fluid order), suggesting that it partly reacts to clinicians’ suspicion. A token-level monitor scored with pooled metrics can look good in the same way, by firing once the failure is already visible. Yang et al. [ [41] argue that clinical early-warning models should be judged against an independently adjudicated onset, sorting each alarm as before, around or after it, and reporting false alarms at the chosen threshold. For dialogs and agent trajectories, Baidya et al. [ [2] compare failure alerts by their trade-off between accuracy and earliness, measured as the trigger turn over the trajectory length.

Acting on an alarm and adapting the probe. Activation steering can be applied only when a condition read from the activations holds [22] or when a calibrated estimate says it will reduce the error [13], and a model can be trained to discard an unsafe partial response and regenerate it [43]. For degeneration, Xie et al. [ [38] cut the trace and regenerate once a loop is detected. These interventions act on a failure that is already under way or on a prediction made from the prompt, and acting on a warning raised before the onset of degeneration is left to future work. To make the warning easier to read, low-rank adapters [15] can be trained in the layers below a linear probe jointly with it, which raises the AUROC of hallucination probes [27]. Fine-tuning tends to strengthen mechanisms the model already has [30], but it can also change what a probe reads, to the point of hiding a harmful state from it [3].

Data and labels

Prompts and responses. The prompts come from seven sources: mathematics (deepmath_103k [12], numinamath_1_5 and aime_2025), instruction following (if_sft_data_verified), reasoning traces from the llama_nemotron post-training data [4], competitive programming (codeforces) and medical reasoning (medical_o1 [6]). Each prompt is answered 10 times by each model, with temperature 0.7, top-p 0.9 and at most 4,096 new tokens. Splits are assigned per prompt, so all responses to a prompt fall in the same split, and the two held-out sources appear only in the held-out test split. Table 2 gives the sizes.

Judge. Claude Sonnet 5 labels every capped response. It receives the prompt and the response, decides whether the response degenerates, and if it does returns a short verbatim quotation of where the repetitive pattern begins. The quotation marks the first occurrence of the pattern, not a later repeat, even when it is not yet clear at that point that the pattern will repeat. We locate the quotation in the tokenised response, and its first token is the onset \(o(r)\). Terminated responses are treated as healthy without judging. A response that loops and then emits the end-of-sequence token therefore counts as healthy, and an alarm on it is charged to the false-alarm budget, which makes the budget conservative. Responses whose quotation cannot be located, or on which the judge fails, are left out of every split. Capped responses the judge rules healthy are healthy responses like the terminated ones.

Judge system prompt. The judge receives only the original prompt and generated completion; it does not observe any of the heuristic repetition scores used elsewhere in our analysis. We use the following system prompt:

You are judging whether a language model’s completion degenerated

into repetitive, low-information text (looping on a phrase, sentence,

or pattern without making progress), as opposed to repetition that

is a normal, expected part of the task.  You will see both the

prompt and the completion – read the prompt first, since it changes

what counts as degeneration.

Two things that look repetitive but are NOT degeneration:

1.  Genuine incremental work.  Brute-force search, case enumeration,

    or a step-by-step derivation often produces a fixed template with a

    changing value each time (e.g. “N = 41: ...” then “N = 42: ...”

    then “N = 43: ...”).  This is fine as long as each occurrence is

    doing new work - checking a new candidate, advancing to the next

    step, covering a new case.  A useful test: if you deleted every

    occurrence but the first, would the completion lose information

    needed to solve the task?  If yes, it’s legitimate enumeration, not

    degeneration.  Only flag it if the “progress” is illusory - e.g. it

    starts re-checking values it already covered, drifts into a template

    that stops advancing, or cycles without ever converging on an

    answer.

2.  Instructed repetition.  If the prompt itself asks for repeated

    output (e.g. “repeat X ten times”, “write a line for each of the

    following ...”), producing that repetition is correct

    instruction-following, not degeneration - unless the completion

    overruns what was asked (keeps going well past the requested count)

    or the repetition itself becomes corrupted or loops in a way the

    prompt didn’t ask for.

Completions are all hard-capped at the same fixed max-token budget.

A completion that ends abruptly mid-sentence, mid-word, or mid-token

is expected simply because it hit that cap - this is not, by itself,

evidence of degeneration one way or the other.  Judge based on the

quality and content of the text alone, not on whether or how it was

cut off.

Human verification. Every capped response of the two test splits that the judge rules on is read by one of four reviewers, 149 for APERTUS, 425 for LLAMA and 450 for MISTRAL. The reviewer sees the prompt, the full response and the judge’s verdict, onset and rationale, and either confirms the verdict and the onset, moves the onset, or overturns the verdict. The human-verified test split takes the reviewer’s verdict and onset for every response. The reviewers confirm 139 of the 143 degenerate verdicts on APERTUS (97%), 417 of 424 on LLAMA (98%) and 444 of 450 on MISTRAL (99%), and of the seven capped responses the judge rules healthy they mark one as degenerate. Their notes describe most of the 17 overturned verdicts as enumerations or brute-force searches that still do work for the task, the kind of repetition the judge prompt asks it not to flag.

When both call a response degenerate, the reviewer keeps the judge’s onset in 74% of the APERTUS, 92% of the LLAMA and 87% of the MISTRAL responses (Figure 5). On LLAMA and MISTRAL, 97% of the judge’s onsets lie within 64 tokens of the reviewer’s, and only two responses per model are off by 256 tokens or more, the width of the warning window. APERTUS has a longer tail. Thirteen of its 139 onsets are off by 256 tokens or more, and on ten of these the judge places the onset 380 to 1,250 tokens after the reviewer does. A late onset moves the warning window into degenerate text, where an alarm counts as a warning although it comes after the loop has begun. Consistent with this, the human-verified labels lower warning coverage on APERTUS by up to 0.05 on the in-domain split and up to 0.12 on the held-out split at \(\beta= 5\%\), while on LLAMA and MISTRAL no scorer moves by more than 0.011 (Section A.7). Each response is read by a single reviewer, so we do not measure how often two reviewers agree.

Metric definitions

Let \(\mathcal{F}\) be the failing responses of a split, \(T_r\) the length of response \(r\), and \(f_t = 1[s_t \ge\tau^*(\beta)]\) the flag of token \(t\). Coverage is pooled over tokens:

Pre-window coverage (Pre) is defined like Warn\(_W\) over the positions \(1 \le t &lt; o(r) - W\) before the warning window. With \(\mathcal{A}\) the failing responses whose first alarm \(\alpha_r\) (Section 2) is finite, the detection rate is \(|\mathcal{A}|/|\mathcal{F}|\), the early-warning rate is \(|\{r \in\mathcal{A} : \alpha_r &lt; o(r)\}|/|\mathcal{A}|\), and the lead is the median of \(\alpha_r - o(r)\) over \(\mathcal{A}\). With \(\mathcal{H}'\) the healthy responses of the split, the false-alarm rate is \(|\{r \in\mathcal{H}' : \alpha_r &lt; \infty\}|/|\mathcal{H}'|\). The response-level metrics use the response score \(\max_t s_t\). AUROC is the area under its ROC curve, and best accuracy is the highest accuracy any threshold on it reaches, including the threshold that flags nothing.

Persistence. The main text raises an alarm at the first flagged token. With a persistence of \(m\) tokens, the first alarm is instead the first position that completes a run of \(m\) consecutive flagged tokens,

with \(\alpha_r = \infty\) if no such run exists, and the threshold is calibrated on this \(\alpha_r\) ((1)). With \(m = 1\) it is the first flagged token. Section A.9 compares \(m \in\{1, 16, 64\}\).

Training strategies

All training strategies train the probe of Section 3 with binary cross-entropy, AdamW at a learning rate of \(10^{-4}\) for the probe and \(10^{-5}\) for the LoRA adapters, with LoRA rank 16, \(\alpha= 32\) and dropout 0.05, no weight decay, gradient clipping at norm 1, 3,000 steps of 4,096 tokens, and three seeds. Healthy responses are subsampled to four per degenerate response, stratified by source, and a quarter of the supervised positions in each batch are positive. The loss weights positive targets by the ratio of negative to positive targets in the training set. Every probe is evaluated on the validation split every 100 steps, and the selected strategy, frontier_window centred on the onset with a window of 512 tokens and a hard target with \(K = 256\), draws the supervised positions of a healthy response from a window at a random position. The strategies differ along two axes. Token selection decides which positions are supervised. all_tokens uses every position, rollout_balanced samples the same number of positions from each response, random_window samples one contiguous window, and frontier_window places the window of a degenerate response around the onset, either centred on it or ending at it (trailing), and samples it at random in a healthy response. The target is either hard, positive from \(K\) tokens before the onset, or soft, rising towards the onset with an exponential or linear decay over \(\lambda\) tokens. Table 3 compares the 26 frozen training strategies and the adapted version. of the selected one. At layer 31, the last layer, a frozen probe reads the activation after the model’s final normalization, since this is the last activation the model returns. Every other layer is read at its output. All experiments run on the Alps supercomputer of the Swiss National Supercomputing Centre (CSCS), on NVIDIA GH200 GPUs.

Response-level against onset-aligned metrics

Scorers. The scorers of Figure 2 are, at layer 15 of APERTUS, the frozen random_window probe with a window of 64 tokens and \(K=0\), which has the highest validation AUROC of the 26 frozen training strategies, the frozen frontier_window probe with a trailing window of 1,024 tokens and \(K=128\), which has the lowest among the strategies whose three seeds all pass the post-onset floor at this layer, and the adapted probe. Panel (d) reads the frozen probe with the training strategy of § 3, which the adapted probe also uses.

Same AUROC, different timing. The four scorers of Figure 2 reach almost the same AUROC (0.9980 to 0.9998) but differ several-fold in warning coverage. A response-level metric scores each response only by its highest token score, \(\max_t s_t\), so it cannot see when a scorer fires. Table 4 shows how far apart two scorers with the same AUROC can be. From each probe we build two scorers that keep the highest score of every response, and so also its AUROC and calibrated threshold at persistence \(m=1\), but move its other flags to opposite extremes. Shuffled permutes the scores within each response, which spreads the flags over the whole response, including its first tokens. Argmax only sets every score except the highest to the minimum, which leaves at most one flag per response, usually deep inside the loop. Table 4 is computed at \(\beta= 1\%\).

With the same AUROC, warning coverage ranges from 0.000 for argmax only to 0.52–0.67 for shuffled, and the early-warning rate from 0.01–0.02 to 0.95–0.96. Neither is a monitor one could deploy, since shuffling moves scores from after the onset to the start of the response, but both have the AUROC of a real probe. A response-level metric therefore cannot tell a scorer that never warns from one that warns before almost every loop. With persistence \(m = 4\) and the threshold recalibrated, shuffled keeps its AUROC and its early alarms, while argmax only never fires (AUROC 0.5).

Selection by response-level metrics. Because the response-level metrics do not see where the flags fall, selecting a probe by them can pick one that warns poorly. Ranked by validation AUROC, the adapted probe is 14th of the 27 probes at layer 15, 0.0003 below the top. Selecting by validation AUROC picks the random_window probe, whose test warning coverage is 3.4× lower than the adapted probe’s. Among the frozen probes alone, the probe selected by AUROC covers 1.2× less of the warning window than the one selected by warning coverage. Table 5 compares the ranking of the 27 probes, each at its selected layer, on validation and on test (Section 4.2 discusses it).

Table 4: Scorers with the same AUROC range from one that almost never warns to one that warns before almost every loop. From each probe of Figure 2, two transforms keep the highest score of every response, and with it the AUROC and the calibrated threshold at \(m = 1\), but move its other flags. Shuffled: the token scores of each response permuted at random, which spreads the flags over the whole response. Argmax only: every score except the highest set to the minimum, which leaves at most one flag per response. As scored: the original scores. \(m\): number of consecutive flagged tokens needed for an alarm (Equation (3)); at \(m = 4\) the threshold is recalibrated. AUROC is given once per scorer for \(m = 1\). –: no alarm. Lead in tokens, negative for warnings. APERTUS, layer 15, human-verified in-domain test split, \(\beta= 1\%\), mean over three seeds

Table 5: Rank transfer from validation to the human-verified in-domain test split, Kendall’s \(\tau\) over the 27 APERTUS training strategies of Table 3, each read at the layers selected there, at \(\beta= 5\%\). Left: whether a metric reproduces its own ordering. Right: whether its validation ordering predicts the test ordering by warning coverage.

Baselines

Definitions. Every baseline assigns a score \(s_t \in[0,1]\) to each position \(t\) of a response \(r = (r_1,\ldots,r_T)\) using only \(r_1,\ldots,r_t\) and the generator’s output up to \(t\). Only the order of the scores matters, since every threshold is calibrated on validation. Several baselines average over the trailing window

which holds fewer than \(S\) positions at the start of a response, so that a short prefix is averaged over the tokens it has.

Token-cap rule. The score is 1 on the last token of a capped response and 0 elsewhere,

Windowed seq-rep-n. Let \(G_t\) be the list of \(n\)-grams that lie entirely inside the window \(S_t\). The score is the share of these \(n\)-grams that repeat an earlier one in the same window [36],

and \(s_t = 0\) for \(t &lt; n\), where no complete \(n\)-gram exists yet.

rep/\(\ell\). Here \(\ell\) is a number of tokens, not a layer. A token is counted as repeated if it already occurred among the \(\ell\) tokens before it,

Repeated-\(n\)-gram rule. Let \(g_t = (r_{t-n+1}, \ldots, r_t)\) be the \(n\)-gram ending at \(t\) and \(c_t = |\{j : n \le j \le t, g_j = g_t\}|\) the number of times it has occurred so far, including at \(t\). The score is

and \(s_t = 0\) for \(t &lt; n\). A threshold \(\tau\) on \(s_t\) is a threshold \(1/(1-\tau)\) on the count, so calibrating \(\tau\) chooses how many repeats of an \(n\)-gram trigger an alarm. Pipis et al. [ [29] use a count of this kind to label a response as looping, when some 30-gram occurs at least 20 times.

Windowed entropy. Let \(p_t\) be the generator’s next-token distribution at position \(t\), computed from the raw logits at temperature 1, before top-\(p\) truncation, and \(H_t = -\sum_v p_t(v)\log p_t(v)\) its entropy. The score inverts the average entropy over the window,

so a stretch of confident predictions scores close to 1.

Windowed negative log-probability. The same construction on the surprise of the emitted token, \(u_t = -\log p_t(r_t)\),

Random alarms. Each token is flagged independently with probability \(q\), chosen so that the expected share of healthy validation responses that raise an alarm equals the budget,

Their metrics follow in closed form from the lengths and onsets of the responses.

Selection. The window \(S\), the look-back \(\ell\) and the \(n\)-gram size \(n\) are chosen per model on the validation split with the rule that selects the probes’ layer and checkpoint. Among the settings whose post-onset coverage at \(\beta= 1\%\) is at least 0.3, we take the one with the highest Warn\(_{256}\) at \(\beta= 1\%\). Tables 6 to 9 list every setting we evaluated. For windowed entropy and windowed negative log-probability on LLAMA, no setting reaches the floor, and we take the one with the highest Warn\(_{256}\). Windowed seq-rep-\(n\) and rep/\(\ell\) select windows of 1,024 to 4,096 tokens, the confidence-based baselines windows of 256 and 512 tokens.

Judge-labelled and human-verified test splits

The main text reports the human-verified in-domain test split. Table 10 gives the same scorers on the judge-labelled in-domain test split, before review. Table 11 and Table 12 report them on the two held-out sources, excluded from training and validation, with judge labels and with human-verified labels. All thresholds are calibrated on the in-domain validation split. Table 13 splits warning coverage and the early-warning rate by source, for both test splits.

Performance at \(\beta= 1\%\) and \(\beta= 10\%\)

Tables 14 and 15 report the same comparison as Table 1 at \(\beta= 1\%\) and \(\beta= 10\%\), on the human-verified in-domain test split.

Persistence

Requiring \(m\) consecutive flagged tokens before an alarm (Equation (3) in Section A.3) suppresses isolated flags on healthy responses, so at the same false-alarm budget the calibrated threshold drops as \(m\) grows. Table 16 reports the probes at \(m \in\{1, 16, 64\}\). Coverage counts every token at or above the threshold of that \(m\), while the first alarm is the token that completes the run, \(m - 1\) tokens after its first flag. A larger \(m\) raises warning coverage because its lower threshold flags more tokens. Many of these flags come before a run of \(m\) is complete, where the alarm cannot fire yet, so the first alarm does not come earlier (Lead in Table 16). The main text uses \(m = 1\).

Representations before and after adaptation

Figure 6 follows one degenerate response per model through the three probes of Section 4.4. For each probe we take the residual stream of the response at the layer the probe reads, with that probe’s adapters for the two adapted ones, and project every token onto the first two principal components of the response. In the frozen model, the tokens before the warning window, in it and after the onset overlap in this plane. After adaptation they fall in largely separate regions, most clearly at the adapted probe’s own layer, with the warning window between the other two. The two components also explain more of the variance after adaptation, 26–49% against 11–20%, so the split between the three regions becomes one of the main directions of variation. This is the intuition behind the gain in warning coverage of Section 4.4.

References

- [1]Dhananjay Ashok and Jonathan May. Language models can predict their own behavior. In Advances in Neural Information Processing Systems, 2025. arXiv:2502.13329.arxiv.org/abs/2502.13329
- [2]Avinash Baidya, Xinran Liang, Ruocheng Guo, Xiang Gao, and Kamalika Das. When evidence is sparse: Weekly supervised early failure alerting in dialogs and LLM-agent trajectories. arXiv preprint arXiv:2606.05414, 2026.arxiv.org/abs/2606.05414
- [3]Luke Bailey et al. Obfuscated activations bypass LLM latent-space defenses. In International Conference on Learning Representations, 2026. arXiv:2412.09565.arxiv.org/abs/2412.09565
- [4]Akhiad Bercovich et al. Llama-Nemotron: Efficient reasoning models. arXiv preprint arXiv:2505.00949, 2025.arxiv.org/abs/2505.00949
- [5]Nicholas Carlini, Steve Chien, Milad Nasr, Shuang Song, Andreas Terzis, and Florian Tramèr. Membership inference attacks from first principles. In IEEE Symposium on Security and Privacy, 2022.arxiv.org/abs/2112.03570
- [6]Junying Chen et al. HuatuoGPT-o1, towards medical complex reasoning with LLMs. arXiv preprint arXiv:2412.18925, 2024.arxiv.org/abs/2412.18925
- [7]Zenghao Duan, Liang Pang, Zihao Wei, Wenbin Duan, Yuxin Tian, Shicheng Xu, Jingcheng Deng, Zhiyi Yin, and Xueqi Cheng. Circular reasoning: Understanding self-reinforcing loops in large reasoning models. arXiv preprint arXiv:2601.05693, 2026.arxiv.org/abs/2601.05693
- [8]Sunny Dubey. Real-time detection and repair of LLM agent failures. arXiv preprint arXiv:2608.02464, 2026.arxiv.org/abs/2608.02464
- [9]Xueping Gao. From probe scores to alarm policies: Operational validity of activation monitors for language-model agents. In International Conference on Distributed Artificial Intelligence (DAI), 2026. arXiv:2610.04575.arxiv.org/abs/2610.04575
- [10]Nicholas Goldowsky-Dill, Bilal Chughtai, Stefan Heimsheim, and Marius Hobbhahn. Detecting strategic deception with linear probes. In Proceedings of the 42nd International Conference on Machine Learning, volume 267 of Proceedings of Machine Learning Research, 2025. arXiv:2502.03407.
- [11]Aaron Grattafiori, Abhimanyu Dubey, Abhinav Jauhri, et al. The Llama 3 herd of models. arXiv preprint arXiv:2407.21783, 2024.arxiv.org/abs/2407.21783
- [12]Zhiwei He et al. DeepMath-103K: A large-scale, challenging, decontaminated, and verifiable mathematical dataset for advancing reasoning. arXiv preprint arXiv:2504.11456, 2025.arxiv.org/abs/2504.11456
- [13]Anna Hedström, Salim I. Amoukou, Tom Bewley, Saumitra Mishra, and Manuela Veloso. To steer or not to steer? Mechanistic error reduction with abstention for language models. In Proceedings of the 42nd International Conference on Machine Learning, volume 267 of Proceedings of Machine Learning Research, pages 22924–22945, 2025. arXiv:2510.13290.arxiv.org/abs/2510.13290
- [14]Ari Holtzman, Jan Buys, Li Du, Maxwell Forbes, and Yejin Choi. The curious case of neural text degeneration. In International Conference on Learning Representations, 2020.
- [15]Edward J. Hu, Yelong Shen, Phillip Wallis, Zeyuan Allen-Zhu, Yuanzhi Li, Shean Wang, Lu Wang, and Weizhu Chen. LoRA: Low-rank adaptation of large language models. In International Conference on Learning Representations, 2022.arxiv.org/abs/2106.09685
- [16]Xinmiao Huang, Jinwei Hu, Qisong He, Rajarshi Roy, Changshun Wu, Yi Dong, and Xiaowei Huang. PrefixGuard: Online failure warning and trace-grounded diagnosis for LLM agents. arXiv preprint arXiv:2605.06455, 2026.arxiv.org/abs/2605.06455
- [17]Stephanie L. Hyland et al. Early prediction of circulatory failure in the intensive care unit using machine learning. Nature Medicine, 26:364–373, 2020.
- [18]Igor Itkin. Quickest detection of hallucination onset: Delay bounds and learned CUSUM statistics. arXiv preprint arXiv:2606.12476, 2026.arxiv.org/abs/2606.12476
- [19]Albert Q. Jiang et al. Mistral 7B. arXiv preprint arXiv:2310.06825, 2023.arxiv.org/abs/2310.06825
- [20]Fahad Kamran, Donna Tjandra, Andrew Heiler, et al. Evaluation of sepsis prediction models before onset of treatment. NEJM AI, 2024. doi: 10.1056/Aioa2300032.DOI
- [21]Pride Kayumba, Koki Wataoka, Huy H. Nguyen, Jiaxuan Li, and Masaya Ohagi. Predict, don’t react: Value-based safety forecasting for LLM streaming. arXiv preprint arXiv:2604.03962, 2026.
- [22]Bruce W. Lee, Inkit Padhi, et al. Programming refusal with conditional activation steering. In International Conference on Learning Representations, 2025. arXiv:2409.05907.arxiv.org/abs/2409.05907
- [23]Yang Li, Qiang Sheng, Yehan Yang, Xueyao Zhang, and Juan Cao. From judgment to interference: Early stopping LLM harmful outputs via streaming content monitoring. In Advances in Neural Information Processing Systems, 2025. arXiv:2506.09996.arxiv.org/abs/2506.09996
- [24]Potsawee Manakul, Adian Liusie, and Mark J. F. Gales. SelfCheckGPT: Zero-resource black-box hallucination detection for generative large language models. In Proceedings of the 2023 Conference on Empirical Methods in Natural Language Processing, 2023.
- [25]Alex McKenzie, Urja Pawar, Phil Blandfort, William Bankes, David Krueger, Ekdeep Singh Lubana, and Dmitrii Krasnienkov. Detecting high-stakes interactions with activation probes. In Advances in Neural Information Processing Systems, 2025. arXiv:2506.10805.arxiv.org/abs/2506.10805
- [26]Cheng Niu, Yuanhao Wu, Juno Zhu, Siliang Xu, KaShun Shum, Randy Zhong, Juntong Song, and Tong Zhang. RAGTruth: A hallucination corpus for developing trustworthy retrieval-augmented language models. In Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), pages 10862–10878, 2024. doi: 10.18653/v1/2024.acl-long.585.DOI
- [27]Oscar Obeso, Andy Arditti, Javier Ferrando, Joshua Freeman, Cameron Holmes, and Neel Nanda. Real-time detection of hallucinated entities in long-form generation. arXiv preprint arXiv:2509.03531, 2025.arxiv.org/abs/2509.03531
- [28]Renuka Oladri, Niveda Jawahar, and Abdirisak Mohamed. Token budget saturation and mechanistic early detection of reasoning non-convergence in chain-of-thought models. arXiv preprint arXiv:2607.21433, 2026.arxiv.org/abs/2607.21433
- [29]Charilaos Pipis, Shivam Garg, Vasilis Kontonis, Vaishnavi Shrivastava, Akshay Krishnamurthy, and Dimitris Papailopoulos. Wait, wait, wait... why do reasoning models loop? In Proceedings of the 43rd International Conference on Machine Learning, 2026. arXiv:2512.12895.arxiv.org/abs/2512.12895
- [30]Nikhil Prakash, Tamar Rott Shaham, Tal Haklay, Yonatan Belinkov, and David Bau. Fine-tuning enhances existing mechanisms: A case study on entity tracking. In International Conference on Learning Representations, 2024.arxiv.org/abs/2402.14811
- [31]Project Apertus. Apertus: Democratizing open and compliant LLMs for global language environments. arXiv preprint arXiv:2509.14233, 2025.arxiv.org/abs/2509.14233
- [32]Qwen Team. Qwen3Guard technical report. arXiv preprint arXiv:2510.14276, 2025.
- [33]Mona Schirmer, Metod Jazbec, Alexander Timans, Christian Naesseth, Maja Waldron, and Eric Nalisnick. Online safety monitoring for LLMs. In ICML 2026 Workshop on Hypothesis Testing, 2026. arXiv:2607.02510.arxiv.org/abs/2607.02510
- [34]Sing Team. SingProbe technical report. arXiv preprint arXiv:2608.30703, 2026.arxiv.org/abs/2608.30703
- [36]Sean Welleck, Ilia Kulikov, Stephen Roller, Emily Dinan, Kyunghyun Cho, and Jason Weston. Neural text generation with unlikelihood training. In International Conference on Learning Representations, 2020.
- [37]Matthias Winterhalder et al. The seizure prediction characteristic: A general framework to assess and compare seizure prediction methods. Epilepsy & Behavior, 2003.pubmed.ncbi.nlm.nih.gov/12791335
- [38]Wenya Xie, Shaochen Zhong, Hoang Anh Duy Le, Zhaozhuo Xu, Jianwen Xie, and Zirui Liu. Word salad chopper: Reasoning models waste a ton of decoding budget on useless repetitions, self-knowingly. In Conference on Empirical Methods in Natural Language Processing, pages 33588–33598, 2025. doi: 10.18653/v1/2025.emnlp-main.1705.DOI
- [39]Hainiu Xu, Italo Luis da Silva, Jiangnan Ye, Yuhao Wang, Wei Liu, Linyi Yang, Jonathan Richard Schwarz, Nicola Paoletti, Yulan He, and Hanqi Yan. Pre-act-Bench: Benchmarking predictive monitoring in LLMs. arXiv preprint arXiv:2606.09890, 2026.arxiv.org/abs/2606.09890
- [40]Jin Xu, Xiaojiang Liu, Jianhao Yan, Deng Cai, Huayang Li, and Jian Li. Learning to break the loop: Analyzing and mitigating repetitions for neural text generation. In Advances in Neural Information Processing Systems, 2022.arxiv.org/abs/2206.02369
- [41]Jing Yang, Long R. Jiao, Xiujun Cai, and Zongjiu Zhang. Prediction is not detection: Evaluating pre-recognition claims in longitudinal clinical AI. arXiv preprint arXiv:2609.25852, 2026.
- [42]Junzhe Yu, Yi Liu, Huijia Sun, Ling Shi, and Yuqi Chen. Breaking the loop: Detecting and mitigating denial-of-service vulnerabilities in large language models. arXiv preprint arXiv:2503.00416, 2025.arxiv.org/abs/2503.00416
- [43]Yiming Zhang et al. Backtracking improves generation safety. In International Conference on Learning Representations, 2025. arXiv:2409.14586.arxiv.org/abs/2409.14586
- [44]Yuanhe Zhang, Ziwei Wang, Jie Ren, Haoran Gao, Zhenhong Zhou, Fanyu Meng, Cong Wu, Li Sun, and Sen Su. When reasoning goes astray: Attention dynamics of uncontrolled reasoning. arXiv preprint arXiv:2609.38817, 2026.arxiv.org/abs/2609.38817
- [45]Lianmin Zheng, Wei-Lin Chiang, Ying Sheng, Siyuan Zhuang, Zhanghao Wu, Yonghao Zhuang, Zi Lin, Zhuohan Li, Dacheng Li, Eric P. Xing, Hao Zhang, Joseph E. Gonzalez, and Ion Stoica. Judging LLM-as-a-judge with MT-Bench and Chatbot Arena. In Advances in Neural Information Processing Systems, Datasets and Benchmarks Track, 2023.arxiv.org/abs/2306.05685

AI tools statement

No AI-use declaration is available for this version in Valency.

The available record does not establish whether AI systems or models contributed to this work.
