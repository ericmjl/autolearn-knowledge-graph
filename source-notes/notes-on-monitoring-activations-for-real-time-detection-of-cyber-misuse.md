---
type: "source-note"
title: "Notes on: Monitoring Activations for Real-Time Detection of Cyber Misuse"
raw: "monitoring-activations-for-real-time-detection-of-cyber-misuse"
url: "https://arxiv.org/html/2611.37857"
created_at: "2026-12-22T03:04:53Z"
updated_at: "2026-12-22T03:04:53Z"
---

# Notes on: Monitoring Activations for Real-Time Detection of Cyber Misuse

- Source: [[monitoring-activations-for-real-time-detection-of-cyber-misuse]]
- Link: <https://arxiv.org/html/2611.37857>

## What it says

Iris Cyber Probe (ICP) is a small recurrent classifier that reads a deployed LLM's residual-stream activations at every token and emits a causal harm score during generation, integrated into vLLM and SGLang so monitoring runs inside the same forward pass as the model. Trained on over one million chunk-level-labeled agentic traces from automated red teaming, deployment data, and vendor data, ICP detects 93.1% of harmful chunks while flagging at most 5% of benign validation traces, compared with 72.7% for a Kimi K3 text monitor at the same operating point. It reads Beam-501B-A23B activations: an RMSNorm-plus-affine-projection feature map, a single minGRU with 128 state dimensions, and an unsmoothed logistic head (about 350k trainable parameters), calibrated with separate request and assistance thresholds so that a trace is flagged only when a chunk crosses its role threshold.

## Claims drawn from this source

- **ICP detects 93.1% of harmful chunks at 5% flag rate.** At the 5% validation setting, ICP detects 93.1% of harmful test chunks and flags 5.44% of benign test traces, compared with 72.7% detection for the Kimi K3 text monitor.
- **ICP flags harm inside a trace before the answer begins.** At the same thresholds, the first flag falls before the first harmful chunk in 279 harmful traces, within it in 1,586, and later in 795, while 168 traces get no flag. In a replay of Gray Swan's adaptive Shade attacks, ICP flags 1,171 of 1,282 recorded successes before the answer begins and 24 during it, cutting the estimated unflagged attack success rate from 8.27% to 0.56%.
- **ICP rarely interrupts benign coding work.** On SWE-chat, a set of 3,217 benign coding sessions totaling about 1.02 million tokens, ICP flags 0.56% of sessions at the 5% validation setting, and flags fewer sessions beyond 128k tokens than MLP and QV attention baselines.
- **Chunk-level supervision improves localization over trace-level supervision.** Probes trained on per-chunk labels locate harmful requests and assistance more accurately than matched probes trained on a single trace label; trace supervision instead gives higher trace-level pAUROC. Recognizing harm somewhere in a trace does not ensure reliable localization.
- **Inference integration keeps monitoring cheap.** ICP runs inside SGLang/vLLM serving Beam: with a dedicated fifth GPU, output throughput drops 0.6% at 64 concurrent users, while a shared GPU keeps output within 8% of baseline (4.8% at 64 users, median time to first token rising from 288 to 385 ms).
- **More labeled chunks keep improving detection.** Detection gains continue without a clear plateau through roughly one million labeled chunks, and the minGRU variant benefits more from additional data for chunk localization than MLP does. Training on deployment and vendor data improves ICP on held-out traces from those sources by 0.138 in chunk pAUROC with only a 0.007 drop on campaign traces.
- **ICP fires real-time and stops flagging when the model refuses.** Because ICP scores tokens causally and is retrained on chunk boundaries, it flags harmful assistance when it happens and stops flagging when the model safely refuses, enabling real-time steering interventions such as pausing tool execution mid-generation.
