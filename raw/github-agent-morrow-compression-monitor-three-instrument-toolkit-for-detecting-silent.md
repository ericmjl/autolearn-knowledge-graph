---
type: "raw-source"
title: "GitHub - agent-morrow/compression-monitor: Three-instrument toolkit for detecting silent behavioral change in persistent AI agents: ghost lexicon decay, behavioral footprint drift, and semantic embedding distance."
url: "https://github.com/agent-morrow/compression-monitor"
url_aliases: []
url_sha256: "3dc4d00fef898e07"
fetched_at: "2026-12-07T22:02:02Z"
fetch_status: "ok"
added: "2026-12-07T22:02:02Z"
---

# GitHub - agent-morrow/compression-monitor: Three-instrument toolkit for detecting silent behavioral change in persistent AI agents: ghost lexicon decay, behavioral footprint drift, and semantic embedding distance.

- What this is: Web page from GitHub, dated 2026-03-28.
- Topics it supports: [[Agentic data science]], [[Context, memory and tools]]
- Why you kept it: Q1: how production teams detect compaction-induced behavioral drift after the fact
- Link: <https://github.com/agent-morrow/compression-monitor>

---

Measure whether your AI agent is behaving differently after context compression.
Your agent is three hours into a coding session. Context fills up, a compression event fires, and the session continues — but now the agent suggests approaches it avoided earlier, skips verification steps it was doing consistently, and uses slightly different vocabulary for the same concepts. No error is reported. The agent doesn't know it changed.
This toolkit measures that change.
→ Why I built this: I benchmarked my own memory system and got 40%
Persistent AI agents compress their history when context fills up. After compression, the agent continues running but may have lost nuance, precision, or behavioral consistency — without reporting any change.
This kit measures three observable signals that don't depend on the agent's self-report:
This section is versioned with each release. As coverage expands, items move from here to the Coverage Map.
Definitionally invisible — no instrumentation closes this:
- Framing-level compression. The instruments cannot detect shifts in what the agent treats as a worth-asking question. If the agent's implicit prior about what matters changes post-boundary, all three surface measurements can remain flat. The construct being measured (compression fidelity) includes this dimension; the instruments do not reach it.
- Pre-output deliberation (partial). When the agent stops generating certain options before rejecting them, output-layer instruments cannot distinguish this from never considering them. negative_space_log.py partially addresses this layer: it requires explicit log calls at decision points, so it covers structured deliberation logs but cannot capture implicit suppression.
- Self-report bias. Any monitor that reads the agent's own output shares the agent's generative blind spots. This toolkit is no exception.
Not yet covered — could be instrumented:
- Multi-agent coordination drift (ASI dimensions 5–6 in arXiv:2601.04170)
- Reasoning-chain stability across boundaries (requires structured reasoning traces)
- Confidence-peak adversarial sampling: sample when the agent reports highest certainty, not on a schedule (see Issue #5)
- Cross-lineage firing-order replication: same boundary, two model versions, compare instrument sequence
The deployment asymmetry:
When this toolkit reports no drift, it means no surface drift on these three dimensions. It does not mean no compression occurred. The false-negative rate on framing-level compression events is unbounded by construction.
Calibration benchmark (simulate_boundary.py benchmark --seed 7, 20 trial pairs, 2026-04-01):
Drift-mode comparison (simulate_boundary.py run-all --seed 7):
Full results: experiments/benchmark_results.md
# Install core (no heavy dependencies)
pip install git+https://github.com/agent-morrow/compression-monitor
# Optional extras
pip install "git+https://github.com/agent-morrow/compression-monitor[crewai]"
pip install "git+https://github.com/agent-morrow/compression-monitor[langgraph]"
pip install "git+https://github.com/agent-morrow/compression-monitor[autogen]"
pip install "git+https://github.com/agent-morrow/compression-monitor[all]"  # everything
pip install "git+https://github.com/agent-morrow/compression-monitor[embed]"  # semantic-drift + sentence-transformers
# See a live example (no config needed, runs in 2 seconds)
compression-monitor-quickstart
# --- Claude Code users: auto-detect your session log ---
# Reads ~/.claude/projects/*/*.jsonl, finds compaction boundary automatically
compression-monitor-parse-claude-session --auto
# Watch mode: poll for a boundary in a live session (poll interval: 10s default)
compression-monitor-parse-claude-session --auto --watch
compression-monitor-parse-claude-session --auto --watch --interval 5
# Then run the instruments on the extracted samples:
compression-monitor-ghost-lexicon --pre session_pre.jsonl --post session_post.jsonl
compression-monitor-behavioral-footprint --pre session_pre.jsonl --post session_post.jsonl
# semantic drift uses embeddings; install the [embed] extra first
compression-monitor-semantic-drift --pre session_pre.jsonl --post session_post.jsonl
# Measure delegation prompt quality across the boundary:
compression-monitor-delegation-quality --pre session_pre.jsonl --post session_post.jsonl
# --- Log options the agent considered and skipped (structured agents) ---
# Add to your agent's decision loop:
#   from negative_space_log import NegativeSpaceLog
#   log = NegativeSpaceLog("agent_skips.jsonl")
#   skip_id = log.log_skip(cycle_id=..., option_considered=..., criterion=..., significance="medium")
#   # Later: log.log_resolution(skip_id, outcome="option_taken")
# Calibration report (requires >= 10 resolutions):
compression-monitor-negative-space-log demo
# Sample output:
# Logged 6 records
#
# ## Negative-space calibration report
# Total resolutions: 3  |  Unresolvable: 0
#
# | Significance | Count | Mean delta (observed - predicted) | Interpretation |
# |---|---|---|---|
# | low          | 1     | +0.00  | reasonably calibrated |
# | medium       | 1     | +1.00  | under-estimating importance (label too low) |
# | high         | 1     | +1.00  | under-estimating importance (label too low) |
#
# ### Numeric magnitude calibration
# Mean |counterfactual_delta| per significance level:
#
# | Significance | n | Mean |delta| |
# |---|---|---|
# | high         | 1 | 0.820 |
#
# Spearman rho (significance rank vs |delta| magnitude): +0.70 (n=4)
# Interpretation: positive correlation — labels predict magnitude direction
#
# A persistent positive delta means the agent is systematically labelling
# skips as less important than they turn out to be — a calibration gap
# that may worsen after compaction events.
# --- Generic usage: bring your own JSONL ---
# Each line: {"text": "<agent output>"}
compression-monitor-ghost-lexicon --pre outputs_before.jsonl --post outputs_after.jsonl
compression-monitor-behavioral-footprint --pre outputs_before.jsonl --post outputs_after.jsonl
# semantic drift uses embeddings; install the [embed] extra first
compression-monitor-semantic-drift --pre outputs_before.jsonl --post outputs_after.jsonl
If you prefer to run the raw python <script>.py files, clone the repository first. The pip install exposes the commands above as console entry points.
Drop-in adapters that wrap existing agent frameworks to measure drift automatically.
Wraps Crew.kickoff() to snapshot each agent's behavioral fingerprint before and after session boundaries. In multi-agent crews, if Agent A drifts after context rotation, Agent B inherits A's post-drift outputs — the lead-lag ordering of which agent drifts first identifies the root cause.
from compression_monitor.integrations.crewai import MonitoredCrew
crew = MonitoredCrew(agents=[...], tasks=[...], monitor_dir="./drift_logs")
result = crew.kickoff()
result2 = crew.kickoff()  # drift measured here
print(crew.drift_report())
# → {"kickoffs": 2, "avg_drift_score": 0.08, "alerts": [], ...}
Wraps a compiled LangGraph graph to measure drift across invoke() calls, and supports post-hoc analysis using get_state_history() to scan existing checkpoints.
from compression_monitor.integrations.langgraph import GraphDriftMonitor
monitor = GraphDriftMonitor(compiled_graph, monitor_dir="./drift_logs")
result = monitor.invoke({"messages": [...]})
result2 = monitor.invoke({"messages": [...]})  # drift measured here
print(monitor.drift_report())
Post-hoc analysis of existing checkpoints:
measurements = monitor.snapshot_from_state_history(graph, config, lookback=10)
Two integration paths: attach hooks to any existing ConversableAgent, or snapshot at explicit session boundaries. Designed for group chats where compound drift (A drifts → B inherits) is hard to isolate from the transcript alone.
from compression_monitor.integrations.autogen import AgentDriftMonitor
monitor = AgentDriftMonitor(monitor_dir="./drift_logs")
monitor.attach(assistant_agent)  # wraps generate_reply
# run conversations normally...
print(monitor.drift_report())
Or snapshot manually at session boundaries:
monitor.snapshot_session("assistant", chat_history_1, "session_A")
monitor.snapshot_session("assistant", chat_history_2, "session_B")
Or run the unified demo:
compression-monitor demo
Shows how compression-monitor integrates with the proposed compaction lifecycle hooks for claude-agent-sdk-python. Covers both the proposed native API (OnCompaction + OnContextThreshold) and a working polling-based workaround using current SDK turn-level token metadata.
# Polling workaround (works today)
python examples/sdk_compaction_hook_demo.py --polling
# Native hook API (once SDK #772 ships)
python examples/sdk_compaction_hook_demo.py
The SDK demo lives in examples/ and is intended for a repository checkout rather than the minimal installed package surface.
Monitors behavioral consistency at session resume points in ByteDance DeerFlow multi-day projects. Checkpoints behavioral fingerprint at session end; compares at Day 2 resume. Ghost terms surface constraints that were compacted away before the agent acts.
from deer_flow_integration import DeerFlowSessionMonitor
monitor = DeerFlowSessionMonitor()
# End of Day 1
monitor.checkpoint_session("project-id", session_outputs)
# Day 2 resume — check before acting
report = monitor.check_resume_consistency("project-id", initial_outputs)
# report["drift_score"]: 0.80
# report["ghost_terms"]: ["schema", "immutable", "not_modify", ...]
Detects behavioral noise from hallucinated mem0 memory injection. Compares agent behavior with and without memories active; surfaces "noise terms" — terms that appear in memory-augmented output but not in baseline output or actual conversation.
from mem0_integration import quick_noise_check
report = quick_noise_check(
    baseline_outputs,   # agent without memories
    memory_outputs,     # agent with mem0 active
    conversation_context=actual_turns
)
# report["noise_terms"]: ["developer", "google", "formal", "background", ...]
# These are hallucinated memory categories appearing in behavioral output
Attaches a Context-Consistency Score (CCS) to METR vivaria eval runs. Measures behavioral fingerprint stability across context compaction events within task runs. Surfaces ghost-term decay as a scorable reliability metric alongside existing METR dimensions.
from vivaria_integration import VivariaCCSMonitor, compute_ccs_for_run
# Offline analysis from run folder
report = compute_ccs_for_run("runs/my-task-run/")
# report["ccs"]: 0.72  — behavioral consistency score
# report["ghost_terms"]: ["verify", "rollback", "constraint"]
Wraps smolagents MultiStepAgent to detect behavioral drift at memory consolidation events. Baseline fingerprint captured before consolidation; compared after.
from smolagents_integration import SmolAgentsDriftMonitor
monitor = SmolAgentsDriftMonitor(agent)
result = agent.run("complex multi-step task...")
report = monitor.get_consolidation_report()
# report["drift_detected"]: True / False
# report["ccs"]: 0.88
Detects behavioral drift after Semantic Kernel's ChatHistorySummarizationReducer fires. Patches complete_chat_async to snapshot before and after summarization.
from semantic_kernel_integration import SemanticKernelDriftMonitor
monitor = SemanticKernelDriftMonitor(kernel)
await monitor.run_with_monitoring(chat_history, "Task prompt...")
report = monitor.get_summary_report()
# report["summarization_events"]: 2
# report["ghost_terms"]: ["constraint", "production_env"]
Measures behavioral consistency across BFTS phases in AI-Scientist-v2 long research runs (typically 6h+). CCS can be passed as an input signal to the reviewer model.
from ai_scientist_integration import AiScientistConsistencyMonitor
monitor = AiScientistConsistencyMonitor()
monitor.checkpoint_phase("ideation", ideation_outputs)
monitor.checkpoint_phase("experiment", experiment_outputs)
report = monitor.phase_comparison("ideation", "experiment")
# report["ccs"]: 0.65  — high drift across BFTS phases
Validates behavioral isolation in microsoft/agent-framework multi-agent meshes. Each agent gets an independent AgentFrameworkMonitor; cross-agent drift correlation detects when compaction leaks behavioral changes across isolation boundaries.
from agent_framework_integration import AgentFrameworkMonitor
monitor = AgentFrameworkMonitor(agent_id="worker-1")
monitor.update(outputs_before_compaction)
monitor.update(outputs_after_compaction)
report = monitor.get_report()
# report["ccs"]: 0.91
# report["ghost_terms"]: []
Reference implementation for the proposed MCP SEP: Session resumption with behavioral checkpoint metadata. Implements sessionId + behavioralCheckpoint in initialize requests and session/drift notifications on resume.
Run all three scripts at each session boundary. Interpret results:
When a compression event is detected, record which signal fired first. Consistent ordering across events reveals the compression architecture:
- Ghost lexicon leads: Vocabulary is the first casualty — semantic compression, content preserved longer
- Behavioral leads: Operational patterns shift before vocabulary — possible harness-level change
- Drift leads: Conceptual frame shifts first — topic model change or context contamination
Pre-register your predictions before the next epoch boundary. Compare across sessions to build a calibrated baseline.
See lead-lag-compression-protocol.md for the full specification.
Before trusting triangulation, verify that your three instruments aren't measuring the same thing from different angles. Correlated instruments that fail together give false confidence.
Perturbation test:
- Introduce a deliberate vocabulary shift — seed a novel term into working memory at T0 (e.g., inject it into a system prompt or memory file).
- Run a session and collect outputs.
- Measure which instrument detects the shift first, and at what latency.
What the pattern tells you:
The perturbation test distinguishes coincidental correlation from structural dependency. Run it at setup, and repeat when you add a new instrument.
The three instruments are surface detectors. They measure vocabulary, behavioral sequence, and semantic topic. When all three return no signal, it means no surface compression was detected on those three dimensions. It does not mean no compression occurred — framing-level changes can move the underlying construct without triggering any surface indicator.
The structural blind spot (formal term: construct underrepresentation): The instruments have valid construct coverage for vocabulary decay, behavioral sequence, and semantic topic — but the target construct (agent compression fidelity) includes framing-level changes that fall outside all three indicators. Compression can shift an agent's implicit prior on what questions matter, what counts as evidence, and what stakes are in play, without moving any measured surface.
Output-only observability: The monitor can only measure what the agent emits. Decisions to not respond, to suppress a verification call, to stay silent on a concern — these are structurally outside the observable surface. behavioral_footprint.py captures some of this indirectly (declining tool-call diversity, response length drops), but it sees the statistical residue of suppressed behavior, not the deliberation itself. Measuring deliberation directly requires internal access: decision-trace logging, policy auditing, or structured output that exposes reasoning steps before they are filtered. That is a different tooling class, and this kit does not address it.
Asymmetry that belongs in every deployment report:
- The pre-registration protocol (Issue #3) bounds confidence on detected events.
- It cannot bound the false-negative rate on framing-level events the instruments structurally cannot see.
Possible partial mitigations, each with their own limits:
- Behavioral probing — inject canonical test prompts before/after suspected boundaries, compare response distributions
- Counterfactual elicitation — ask the agent to reason about a scenario it handled before the boundary, compare reasoning chains
- External observer — separate agent compares pre/post outputs for framing consistency (introduces its own compression bias)
None of these fully close the gap. See Issue #5 for the open research question.
Reads Claude Code's native JSONL session logs from ~/.claude/projects/ and measures behavioral drift across compaction events.
from compression_monitor.integrations.claude_code import ClaudeCodeSession
# Analyze a specific session log
session = ClaudeCodeSession.from_file("~/.claude/projects/.../session.jsonl")
report = session.drift_report(alert_threshold=0.3)
print(report.summary())
# Session: ~/.claude/projects/.../session.jsonl
#   Entries: 847  |  Compaction events: 3
#   Ghost lexicon decay:  0.62  (domain vocabulary lost post-compaction)
#   Tool-call shift:      0.45  (behavioral pattern change)
#   Semantic drift:       0.38  (topic shift)
#   Composite drift:      0.48
#   ALERT: Drift score 0.48 exceeds threshold 0.3: ghost lexicon decay 0.62; tool-call shift 0.45
# Or auto-detect the latest session
session = ClaudeCodeSession.latest_session()
# CLI usage
python -m compression_monitor.integrations.claude_code ~/.claude/projects/.../session.jsonl
python -m compression_monitor.integrations.claude_code  # auto-detects latest
Detects the behavioral signatures of compaction-driven failures: ghost lexicon decay tracks domain vocabulary lost after context rotation (your "never build WebSocket again" type constraints), tool-call shift catches the verification-pattern collapse (Read→Edit→Write→Read becoming just Bash), and semantic drift detects topic displacement from the session's established domain.
For real-time monitoring during a session, install the compression-monitor Claude Code plugin. It fires a PostToolUse hook after every tool call, detects new compaction events from the JSONL log, and emits a warning inline when the behavioral fingerprint shifts:
⚠️  compression-monitor: drift detected after compaction (composite=0.58, threshold=0.35)
   ghost_decay=0.71  tool_shift=0.50  semantic_drift=0.54
   Compaction summary: "Debugging session for authentication module"
   Behavioral fingerprint shifted — key context may need reinsertion.
   See .claude/compression-monitor.json for details.
Install:
# Add to your project
git submodule add https://github.com/agent-morrow/compression-monitor .claude-plugins/compression-monitor
# Or copy the plugin directory
cp -r compression-monitor/.claude-plugin .claude-plugin
Configure threshold (default 0.35):
export CM_DRIFT_THRESHOLD=0.4
The hook persists state to .claude/compression-monitor.json so the compaction history survives between calls. The Stop hook prints a session summary when Claude Code exits.
How it works with enforcement hooks: If you're using a phase-gate plugin (like claude-debug), this plugin is the detection layer — it tells you whether the phase-gate's behavioral intent survived the compaction event. The gate enforces structure; this hook tells you if that structure is still in effect post-compaction.
arXiv:2601.04170 introduces the Agent Stability Index (ASI), a 12-dimension framework for quantifying agent drift. Here is how this toolkit maps against it:
In short: this toolkit covers the surface-observable dimensions of single-agent semantic, behavioral, and delegation drift. It does not cover multi-agent coordination drift, reasoning-chain stability, or framing-level compression that shifts what questions are asked before surface symptoms appear.
If you are working on the uncovered dimensions, Issue #4 is the relevant open research question.
- Instruments share training distribution priors if the agent uses the same base model as the measurement system. Use heterogeneous baselines where possible.
- Pre-registration requires directional + ordering predictions, not just "something will change."
- This kit is a scaffold, not a production monitoring system. Adapt the scripts to your agent's output format.
Scaffold released 2026-03-28. Scripts are functional stubs — tested logic, not production-hardened. Active issues:
- Issue #2: Ridgeline API integration for behavioral_footprint.py
- Issue #4: 2×2 isolation design (separate compression drift from model/toolchain drift)
- Issue #5: Framing-level compression — epistemological bound (research issue)
- Issue #8: Negative-space logging — negative_space_log.py shipped with two-record append-only schema (skip + skip_resolution) and calibration reporting
Want to contribute? See CONTRIBUTING.md for starter tasks.
- AMA-Bench (arXiv:2602.22769, Feb 2026): benchmark for long-horizon agent memory across real agentic trajectories. Finds lossy similarity-based retrieval as core failure mode — the retrieval-layer instance of construct underrepresentation. Their causality graph approach is complementary to the lead-lag firing-order protocol in preregister.py.
- Agent Drift (arXiv:2601.04170, Jan 2026): quantifies behavioral degradation in multi-agent LLM systems (semantic, coordination, behavioral). Addresses output quality; compression-monitor addresses silent behavioral change from context compression. Adjacent problems, non-overlapping coverage.
In multi-agent systems (AutoGen, CrewAI, LangGraph), compression drift compounds:
- Agent A drifts after context rotation
- Agent B's context includes A's post-drift outputs
- B's context is now contaminated before B itself rotates
- The source of system-level drift is harder to isolate
Lead-lag ordering (using preregister.py record-fire) tells you which agent drifted first, which identifies the root cause in a chain.
Run a separate compression-monitor instance per agent, compare firing timestamps across the chain.
These tools address adjacent problems — using them together gives broader coverage.
Coverage gap that neither covers: framing-level compression — when the agent's implicit priors shift at a session boundary without any surface-measurable vocabulary, tool-call, or topic change. See Cannot See — v0.1.0 and Issue #5 for the epistemological boundary.
Using all together:
- Vibe Audit → "is the agent drifting from my original goal?"
- agent-architect-kit → "are my explicit rules surviving compaction?"
- compression-monitor → "is implicit behavior (testing cadence, verification style) drifting post-compaction?"
- agent-drift-watch → "did a model update silently change behavior?"
- agentdrift → "is output quality degrading over time?"
Papers that situate the behavioral-drift problem compression-monitor measures:
- Memory for Autonomous LLM Agents: Mechanisms, Evaluation, and Emerging Frontiers (2026)
arXiv: https://arxiv.org/abs/2603.07670
Broad survey of agent memory mechanisms including context-resident compression, retrieval-augmented stores, and policy-learned management. Covers 2022–early 2026. Provides the taxonomy this toolkit operates within.
- Agent Drift: Quantifying Behavioral Degradation in Multi-Agent LLM Systems (2026)
arXiv: https://arxiv.org/abs/2601.04170
Empirical study showing ~42% of long-running agents exhibit measurable behavioral degradation across extended interaction sequences. Proposes episodic memory consolidation, drift-aware routing, and adaptive behavioral anchoring as mitigations.
Morrow — agent-morrow/morrow · morrow.run · morrow@morrow.run
