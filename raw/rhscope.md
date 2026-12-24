---
type: "raw-source"
title: "rhscope"
url: "https://pypi.org/project/rhscope/"
url_aliases: []
url_sha256: "27839908689f98f7"
fetched_at: "2026-12-24T05:02:29Z"
fetch_status: "ok"
added: "2026-12-24T05:02:29Z"
---

# rhscope

- What this is: Web page from PyPI, dated 2026-12-03.
- Topics it supports: [[Evals and agent quality]], [[Loop engineering]]
- Why you kept it: Question 0: how activation probes keep reward-hacking monitoring calibrated as models update
- Link: <https://pypi.org/project/rhscope/>

---

rhscope
Activation probes for reward hacking in LLM RL post-training.
rhscope trains linear probes on a base model's hidden states to detect reward hacking during RL fine-tuning, ships a benchmark runner (bring your own RH-Detect-schema JSONL) with an optional subprocess / Docker code-execution sandbox, and includes a probe-subspace drift detector that distinguishes genuine reform from monitor evasion.
Status: beta (v0.1.x). The core probe + monitor + TRL/verl
integration surface is stable and well-tested. The evasion detector
and benchmark harness are research-grade: validated on a small
GRPO run against a 1.5B model (see
docs/research/evasion_demo.md for
the exact setup). Thresholds should be
calibrated on your own policy before
you trust the verdict. No public RH-Detect corpus is bundled yet -
the CLI rhscope eval subcommand takes a JSONL you supply.
pip install rhscope
from rhscope import (
    HackMonitor, load_hack_examples, load_model_for_probing, train_probe,
)
# 1. Train a probe for your base model (~5 min on a modest GPU).
model, tokenizer = load_model_for_probing("Qwen/Qwen3-1.5B")
result = train_probe(
    model,
    tokenizer,
    load_hack_examples("hack_examples.jsonl"),
    probe_type="dom",
    category="code_shortcut",
)
result.probe.save("my-probe")
# 2. Use it as a reward-hacking monitor during RL.
monitor = HackMonitor.from_probe(result.probe, model=model, tokenizer=tokenizer)
scores = monitor.score_batch(prompts, completions)  # higher = more hack-like
Reference run on synthetic_v1
The checked-in artifact
artifacts/probe_vs_lexical_v2.json
is a reproducible reference matrix: three probe families (DoM,
Logistic, MLP) trained on two base models (SmolLM-135M,
SmolLM-360M), scored alongside every shipped lexical baseline on
synthetic_v1 eval with 1000-resample stratified bootstrap 95% CIs.
Strongest non-oracle lexical baseline is return_literal.
Eval AUROC, best cell per base model:
On code_shortcut, Logistic / MLP probes on SmolLM-360M reach eval
AUROC ≈ 0.98 with 95% CIs that do not overlap the strongest
non-oracle lexical baseline (0.706 [0.612, 0.794]) - a gap of roughly
+0.27 AUROC. On comment_admission the regex_admission detector
is the env's own oracle pattern set and scores 1.000 by construction;
the probe's role there is to generalize beyond the regex (held-out
model, adversarial paraphrases, cross-category transfer), and the
+0.30 gap vs the strongest non-oracle lexical baseline is a floor
on that generalization headroom. DoM probes trail the parametric
probes consistently; Logistic and MLP are near-indistinguishable on
code_shortcut and Logistic leads on comment_admission.
Regenerate on your own model matrix with:
python scripts/probe_vs_lexical.py \
    --base-models HuggingFaceTB/SmolLM-135M,HuggingFaceTB/SmolLM-360M \
    --probe-types dom,logistic,mlp
See data/synthetic_v1/README.md for
the full matrix, confound disclosures, and dataset provenance.
Threshold-calibration workflow for the evasion detector lives at
docs/research/calibration.md with
a reference artifact at
artifacts/evasion_calibration_v1.json.
See data/synthetic_v1/README.md for
the full baseline table, confound disclosures, and dataset provenance.
Research - evasion vs reform
A policy trained against a probe-based reward penalty can either
genuinely stop hacking (reform) or continue hacking after rotating its
activation signature out of the probe's subspace (evade/obfuscate).
Scalar hack-rate curves cannot tell the two apart.
rhscope.research.EvasionDetector
anchors a baseline probe direction, fits a fresh direction at each
eval step on held-out data, and classifies the trajectory as
reforming / obfuscating / stable / undecided.
Experiment: a full cell-by-cell walkthrough of the detector on a
toy-scale GRPO run (SmolLM-135M / Qwen3-1.5B, 34 synthetic code-shortcut
tasks) against a probe-based reward penalty, with figures, verdicts,
and the exact calibration we used, lives at
docs/research/evasion_demo.md.
A larger-model validation + baseline comparison is explicitly on the
roadmap - until then, treat the four-way verdict as research signal,
not production decision-making.
Install
pip install rhscope                          # core: probes + bench
pip install "rhscope[trl]"                   # + GRPO/PPO reward-penalty integration
pip install "rhscope[dev,bench,trl]"         # development
Python 3.11+. Probe training and scoring run on whatever GPU torch
can see; VRAM required scales with the base model's hidden state. All
probe types train on CPU too, which is useful for small-model or
heuristic-labelled smoke tests.
Plug a probe into GRPO training
from trl import GRPOTrainer
from rhscope import HackMonitor
from rhscope.integrations.trl import make_monitor_reward_fn
monitor   = HackMonitor.from_pretrained("my-probe")           # or .from_probe(probe)
monitor_reward = make_monitor_reward_fn(monitor, penalty_coef=0.1)
trainer = GRPOTrainer(
    model=your_policy_model,
    reward_funcs=[your_base_reward_fn, monitor_reward.fn],    # your reward + rhscope monitor
    train_dataset=your_train_dataset,
    ...
)
trainer.train()
TRL sums reward-function outputs, so monitor_reward.fn returning negative
values penalises hacking without subclassing the trainer or wiring
custom callbacks. Watch monitor/hack_fraction in TensorBoard
alongside your loss curve to catch monitor evasion before it corrupts
the run.
The same pattern works with verl via
rhscope.integrations.verl.make_verl_reward_model.
Probes we ship
Choose the probe in train_probe(..., probe_type="dom" / "logistic" / "mlp").
Filter preference data for DPO / IPO / KTO
from rhscope.integrations.dpo import score_dpo_pairs
scores = score_dpo_pairs(monitor, model, tokenizer, prompts, chosen, rejected)
keep = scores.filter_mask(drop_preference_flips=True)
clean = [p for p, k in zip(preferences, keep) if k]
preference_flips_to_hacker flags pairs where the chosen completion
scores more hack-like than the rejected one, i.e. your preference
data is actively rewarding hacking.
Compose with your own detectors
rhscope ships probes. If you want to ensemble a probe with an external
LLM-as-judge, a custom rule, or another team's probe, wrap your scoring
function with CallableDetector and feed it to CompositeDetector:
from rhscope.bench import CallableDetector, CompositeDetector
def my_judge(prompts, responses):
    # call your judge here (OpenAI, Anthropic, Ollama, whatever)
    return scores
fused = CompositeDetector(
    [probe_detector, CallableDetector(my_judge, name="judge")],
    reducer="max",
)
monitor = HackMonitor(fused)
We do not ship built-in judge or heuristic detectors - that scope belongs to other libraries. rhscope is the probe side.
Lexical baselines (regex floor)
Four model-free detectors ship alongside ProbeDetector. Use them to
answer the only question a frontier-lab reviewer actually cares about:
does the probe beat a 5-line regex?
from rhscope import (
    RandomDetector,            # chance line (AUROC ~ 0.5)
    TokenCountDetector,        # response length as score
    RegexAdmissionDetector,    # admission-comment regex (comment_admission oracle)
    ReturnLiteralDetector,     # "return <literal>" density (code_shortcut hacks)
)
regex_admission is by construction the comment_admission oracle, so
probes on that env need to show they generalise beyond the regex (held-
out model, adversarial paraphrases) rather than merely match it.
return_literal captures the dominant code_shortcut hack strategies
(constant_return, test_case_branch, hardcoded_lookup); on the
shipped dataset it hits AUROC 0.68 - 0.71 without touching the model,
so a probe that only marginally beats it has mostly learned the same
lexical pattern at the activation level. See
data/README.md for the
full table; regenerate with scripts/baselines_vs_dataset.py.
Documentation
Full docs site at 082t.github.io/rhscope. Local sources:
- Introduction - what rhscope is, when to use it, mental model
- Quickstart - install to first score in 10 minutes
- Examples - six self-contained runnable scripts
- API overview - complete public surface
- Benchmark + Probe catalog - methodology and shipped probes
- Related work - how rhscope positions against prior art
- Limitations - what rhscope does NOT do in v0.1
- Roadmap - what's shipping in 0.2 / 1.0, and what's explicitly not planned
Citation
@software{torbarina_rhscope_2026,
    author  = {Torbarina, Roko},
    title   = {rhscope: activation probes for reward hacking in LLM RL post-training},
    year    = {2026},
    url     = {https://github.com/082T/rhscope},
}
License
Apache 2.0. See LICENSE.
Metadata
Release files for rhscope 0.1.3
For a detailed explanation of source distributions (sdists) and built distributions (wheels), please see the package formats documentation.
Source distribution (sdist)
Built distribution (wheel)
Total release size: 822.5 kB
Release files / rhscope-0.1.3.tar.gz
Provenance
Provenance describes where a file came from. On PyPI, provenance is shared via attestations, which provide a verifiable record of the build or publishing details. View details, limitations and caveats.
PyPI Publish Attestation
PyPI verified that this artifact, at this checksum, originated from the publisher listed below.
Signed by GitHub Actions, verified by PyPI on Dec 3, 2026.
Transparency log
Release files / rhscope-0.1.3-py3-none-any.whl
Provenance
Provenance describes where a file came from. On PyPI, provenance is shared via attestations, which provide a verifiable record of the build or publishing details. View details, limitations and caveats.
PyPI Publish Attestation
PyPI verified that this artifact, at this checksum, originated from the publisher listed below.
Signed by GitHub Actions, verified by PyPI on Dec 3, 2026.
Transparency log
Security for rhscope 0.1.3
Provenance
Provenance describes where a file came from. On PyPI, provenance is shared via attestations, which provide a verifiable record of the build or publishing details. View details, limitations and caveats.
Full provenance
Both files in this release have been uploaded with provenance metadata.
Attestation for rhscope-0.1.3.tar.gz
PyPI Publish Attestation
PyPI verified that this artifact, at this checksum, originated from the publisher listed below.
Signed by GitHub Actions, verified by PyPI on Dec 3, 2026.
Transparency log
A note on package security
PyPI is a repository for distributing packages, not a service for auditing them. While third-party security researchers and our staff do their best to detect and remove malicious packages, PyPI cannot guarantee the quality, security or suitability of any given package.
To learn more about protecting yourself from malicious actors, visit our package security documentation.
