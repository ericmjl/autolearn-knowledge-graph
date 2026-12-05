---
title: "Codex CLI"
---

Codex CLI is a command-line tool that compacts context with a static threshold; its default 200,000-token threshold summarizes the whole context in one pass.

**Type:** Tool  
**Mentioned in:** 3 notes

## Notes that mention it

- [[Source Notes/notes-on-my-llm-coding-workflow-going-into-2026-addy-osmani|Notes on: My LLM coding workflow going into 2026 (Addy Osmani)]] — "CLI and async agents (Claude Code, Codex CLI, Gemini CLI, Jules, Copilot Agent) accelerate mechanical work but should be guided with plans and specs, not left fully unattended."
- [[Source Notes/notes-on-swe-mem-and-the-case-for-learned-compaction-what-adaptive-memory-management-means-for|Notes on: SWE-MeM and the Case for Learned Compaction: What Adaptive Memory Management Means for Codex CLI Sessions]] — "Codex CLI's static threshold-based compaction pays cache invalidation"
- [[Evergreen Notes/proactive-selective-compaction-beats-fixed-thresholds-on-cache-reuse|Proactive selective compaction beats fixed thresholds on cache reuse]] — "replacing the Codex CLI default of a 200,000-token threshold"

## Relations

- contrasts with [[Entities/Tool/claude-code|Claude Code]] — "CLI and async agents (Claude Code, Codex CLI, Gemini CLI, Jules, Copilot Agent) accelerate mechanical work but should be guided with plans and specs, not left fully unattended." ([[Source Notes/notes-on-my-llm-coding-workflow-going-into-2026-addy-osmani|Notes on: My LLM coding workflow going into 2026 (Addy Osmani)]])
- improved on by [[Entities/Method/swe-mem|SWE-MeM]] — "SWE-MeM trains agents to pick when and which span to compress, replacing the Codex CLI default of a 200,000-token threshold" ([[Evergreen Notes/proactive-selective-compaction-beats-fixed-thresholds-on-cache-reuse|Proactive selective compaction beats fixed thresholds on cache reuse]])

Relations are extracted from the notes by a model and kept only when a second model check found the quote supports them. The relation `uses` is held back for now.
