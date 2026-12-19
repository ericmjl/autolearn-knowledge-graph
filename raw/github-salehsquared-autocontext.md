---
type: "raw-source"
title: "GitHub - salehsquared/autocontext"
url: "https://github.com/salehsquared/autocontext"
url_aliases: []
url_sha256: "b81744c12dfb7a1b"
fetched_at: "2026-12-19T05:03:01Z"
fetch_status: "ok"
added: "2026-12-19T05:03:01Z"
---

# GitHub - salehsquared/autocontext

- What this is: Web page from GitHub, dated 2026-02-11.
- Topics it supports: [[Context, memory and tools]], [[Agentic data science]]
- Why you kept it: How does an autonomous agent detect that its external source has gone stale, and who re-reads it?
- Link: <https://github.com/salehsquared/autocontext>

---

Local code-intelligence for every coding agent. .context.yaml routing, a local symbol + reference graph, token-budgeted prompt packs, and typed policy rules — all git-visible, offline, and portable across tools.
$ npx context init
Scanning project...
  ✓ .                    (12 files)
  ✓ src/                 (8 files)
  ✓ src/core/            (5 files)
  ✓ src/commands/        (9 files)
  ✓ src/generator/       (6 files)
  ✓ tests/               (4 files)
Done. 6 .context.yaml files created.
$ npx context show src/core
scope: src/core
summary: |
  Core scanning, fingerprinting, and schema validation.
  Handles directory tree traversal and content-hash based staleness detection.
decisions:
  - what: Fingerprint uses stat() only, not file content
    why: Performance — avoids reading every file on every status check
subdirectories:
  - name: scanner/
    summary: Recursive directory walker with gitignore support
$ npx context status
  ✓ .                  fresh
  ✓ src/               fresh
  ⚠ src/core/          stale (3 files changed)
  ✓ src/commands/      fresh
  ✓ src/generator/     fresh
  ✓ tests/             fresh
Every LLM coding tool — Claude Code, Cursor, Copilot, Windsurf, Aider — has the same problem: to understand a directory, it reads every file. This wastes tokens, doesn't scale, and means different LLMs working on the same project build no shared understanding of what the code does.
.context.yaml files fix this. A lean routing layer at each level of the directory tree. An LLM reads one file and knows what the directory is for, what architectural decisions were made, and where to look next — without opening a single source file.
By default, context files focus on what LLMs actually find useful: summaries (what is this directory?), decisions (why was it built this way?), and constraints (what rules must I follow?). File listings, interfaces, and dependency graphs are omitted — LLMs can get those faster from the source code itself.
The token cost of exploring code is worse than it looks. When Claude Code, Cursor, or Copilot reads files to understand a directory, each file read is a tool call — and every tool call replays the entire conversation history. An agent reading 5 files doesn't pay for 5 files. It pays for the first file, then the first and second, then all three, and so on:
Turn 1:  system + file₁                          →  1 file of context
Turn 2:  system + file₁ + file₂                  →  2 files of context
Turn 3:  system + file₁ + file₂ + file₃          →  3 files of context
Turn 4:  system + file₁ + file₂ + file₃ + file₄  →  4 files of context
Turn 5:  ...                                      →  5 files of context
                                              Total: 15 file-reads of tokens
That's N × (N + 1) / 2 — roughly 3x the naive "just sum the file sizes" estimate. For a 10-file directory, it's closer to 5.5x. And this doesn't count the files the agent opens that turn out to be irrelevant, or the imports it follows into other directories.
With .context.yaml, the agent reads one small file (~25 lines), gets oriented, and either answers immediately or opens exactly the one file it needs. Two turns instead of ten. The token savings compound with every file the agent doesn't have to explore.
README.md is still important, but it solves a different problem.
- README.md is project-level narrative for humans: onboarding, setup, usage, examples.
- .context.yaml is directory-level, structured context for agents: what this folder is for, key decisions, constraints, and where to look next.
Why .context.yaml helps where README alone does not:
- Granularity: one README cannot describe every directory without becoming huge.
- Machine queryability: MCP tools can request specific fields (summary, decisions, constraints) instead of dumping full prose.
- Freshness tracking: fingerprints provide fresh/stale/missing status per directory.
- Trust model: derived_fields makes machine-derived vs narrative content explicit.
- Lean retrieval: agents can load only the current directory context first, then drill down.
- Lean by default — context files contain only what LLMs can't infer from code: summaries, decisions, constraints. Use --full for verbose output with file listings, interfaces, and dependencies.
- Local symbol + reference graph — context index builds a tree-sitter index at .autocontext/index/ (TS/JS/Python in v1). Powers find_definition, find_references, impact analysis, and semantic staleness. Import-bound references only — see docs/limitations.md.
- Token-budgeted prompt packs — context pack compiles a budget-respecting brief using BM25F retrieval over the .context.yaml corpus plus graph proximity. Seeds accept query text, a file path, or a symbol name.
- Typed policy rules — rules: blocks in .context.yaml enforce import boundaries, file-size caps, evidence thresholds, and more. context validate --policy runs them mechanically against the index.
- 4-state semantic staleness — distinguishes cosmetic edits from API-surface changes via a semantic fingerprint over exports, imports, and policy facts. Legacy 3-state stays the default for compat.
- Active verification — context verify runs your configured test/typecheck/lint/coverage commands, normalizes the output, and writes the result back into each scope's evidence block. Opt-in; never auto-runs.
- Deterministic LLM cache — content-addressed cache at .autocontext/llm-cache/ skips redundant provider calls between regens.
- Git-aware history — context diff, context timeline, context hotspots — read-only git helpers for review and discovery.
- Schema validation — .context.yaml files are validated against a strict schema; context validate --policy adds rule enforcement on top.
- MCP queryability — 12 tools via MCP (stdio). Query context, navigate symbols, evaluate policies, build packs.
- Fingerprint-based freshness — each directory has a content fingerprint with fresh, stale, and missing states.
- Self-contained HTML viewer — context view generates a single offline HTML report (tree + detail pane + optional dep graph) ready to share in a PR.
- Library API — import { buildPack, runPolicies, computeImpact } from "autocontext" — every capability the CLI uses, with stability tiers.
autocontext files are validated against a JSON Schema (Draft 2020-12):
- .context.yaml — .context.schema.json
- .context.config.yaml — .context.config.schema.json
The schemas are published in the npm package and can be used for editor autocompletion (via YAML language server) or custom validation in any language. See docs/schema.md for the full field reference.
autocontext is not:
- An agent framework (no tool calling, no execution)
- A vector database (no embeddings, no semantic search)
- A type-aware analyzer (tree-sitter is syntactic — see docs/limitations.md for the per-language honest status)
- Behavioral rules (that's what CLAUDE.md is for)
- A cloud service (everything local, data stays on disk)
Use these questions when comparing autocontext with alternatives (tool-native indexes, memory systems, CLAUDE.md-only workflows, etc.):
- Can I fetch context by directory and field (not just full-text blobs)?
- Can I detect staleness automatically when code changes?
- Is the context git-visible, diffable, and code-reviewable?
- Is it portable across tools (Claude, Cursor, Copilot, custom MCP clients)?
- Can I distinguish machine-derived facts from narrative summaries?
- Does it support a lean mode for low token overhead, with optional verbose mode?
- Does it work offline/local-first without requiring cloud indexing?
- Can CI enforce freshness/validity (status, validate, doctor)?
- Does it complement, rather than replace, human docs like README.md?
npm install -D autocontext
npx context init                # Generate lean .context.yaml files and AGENTS.md
npx context status              # Check which files are fresh/stale
npx context regen --all --stale # Regenerate only what changed
npx context doctor              # Diagnose setup issues
npx context show src/core       # Pretty-print a context file
Requires Node.js >= 18. No accounts, no cloud services, works fully offline. See docs/quickstart.md for the full 5-minute guide.
Want a global binary instead? Use npm install -g autocontext and run context ... directly.
A .autocontext/ directory is created on first run for the index, LLM cache, and policy results. context init adds it to .gitignore automatically; existing projects can run context doctor to surface the check.
When installed locally (npm install -D autocontext), run commands as npx context ....
Most commands accept -p, --path <path> to target a specific project root. context show <target> is the exception and resolves from the current working directory. init and regen accept --no-agents to skip AGENTS.md generation, --evidence to collect test/typecheck signals, and --parallel <n> for concurrent processing. bench --tasks <path> is currently reserved for future task-file support and has no effect yet. bench --arm <csv> accepts baseline,context,pack,pack+impact,pack+policy; pack+impact and pack+policy require a usable code index and fail fast with rebuild guidance when the index is missing or stale.
# First run — generate everything (lean by default)
npx context init
# After editing code — regenerate only what changed
npx context regen --all --stale
# Preview before regenerating
npx context regen --all --stale --dry-run
# Speed up with concurrency (especially useful with --llm)
npx context regen --all --stale --parallel 4
# Generate verbose context with file listings and interfaces
npx context init --full
npx context regen --all --full
# Set full mode as the project default
npx context config --mode full
# Check project health in one command
npx context doctor
# CI: machine-readable output
npx context status --json
npx context doctor --json
npx context health --json
By default, autocontext generates lean context files — a routing layer that tells LLMs what they need to know without duplicating information available in source code.
Lean mode (default) produces:
- summary — 1-3 sentences describing the directory's purpose
- decisions — architectural choices that can't be inferred from code
- constraints — hard rules a developer must follow
- subdirectories — routing to child directories with summaries
- dependencies.internal — cross-directory import relationships (when detected; high signal for navigation)
- exports — compact API/method signatures for routing
- Metadata: version, fingerprint, scope, maintenance, derived_fields
- Root only: project, structure
Full mode (--full flag or context config --mode full) adds:
- files[] — every file with its purpose
- interfaces[] — exported functions, classes, endpoints
- dependencies.external — from package manifests
- current_state — what's working, broken, in progress
Mode resolution: --full CLI flag > config.mode > default lean.
A typical lean .context.yaml is ~20-25 lines vs ~60-80 lines in full mode. The high-value fields stay; the redundant-with-source fields move behind --full.
Static analysis (default) — no API key, works offline:
- Auto-detected summaries from file structure
- AST-based export/signature detection via tree-sitter (TypeScript, JavaScript, Python, Go, Rust) with regex fallback
- Internal dependencies from source imports (all modes when detected)
- External dependencies from package manifests in full mode
- Test evidence from existing artifacts (opt-in, --evidence)
LLM-enhanced (--llm) — richer output via configured provider:
- Rich summaries, architectural decisions, and constraints
- In full mode: interface descriptions, current state assessment
- Machine-derived fields always overlay LLM output for accuracy
Twelve tools via Model Context Protocol (stdio transport). Grouped by intent:
- Discover: list_contexts, search_context
- Read: query_context, check_freshness, aggregate_evidence
- Navigate: find_definition, find_references, find_related
- Analyze: explain_staleness, impact, check_policies
- Assemble: build_context_pack
Full request/response shapes, error envelopes, and response-size limits live in docs/mcp.md. Server version is exposed via the autocontext://capabilities resource (server_version, tools_version, per-tool since).
# Claude Code
claude mcp add autocontext -- npx --no-install context serve --path /path/to/project
# Cursor (.cursor/mcp.json)
{ "mcpServers": { "autocontext": { "command": "npx", "args": ["--no-install", "context", "serve", "--path", "."] } } }
See docs/integrations.md for Windsurf, Continue, generic MCP clients, non-MCP usage, and CI/CD setup.
# .context.config.yaml (add to .gitignore)
provider: anthropic
model: claude-3-5-haiku-latest
mode: lean          # or "full" for verbose output
ignore: [tmp, scratch]
max_depth: 5
min_tokens: 4096  # skip tiny directories unless they are needed for routing# Set config from CLI
npx context config --provider anthropic --model claude-3-5-haiku-latest
npx context config --mode full
npx context config --ignore tmp scratch
npx context config              # View current settings
Scanning — walks the directory tree, finds directories with source files. Skips node_modules, .git, dist, build, and 15+ other non-source directories. Respects .gitignore and .contextignore patterns (exact names, globs, path rules, negation). A token threshold filter (min_tokens, default 4096) excludes very small directories unless they are required for parent-child routing.
Fingerprinting — 8-char SHA-256 from sorted filename:mtime:size. Cheap (stat() only, no file reads). Detects additions, deletions, and modifications.
Staleness — fresh (fingerprint matches), stale (files changed), missing (no context file). context status checks all; context watch monitors live.
AGENTS.md — init and full-tree regen generate an AGENTS.md at project root: a directory index with summaries and instructions for reading context files. User content outside the managed section is preserved. Skip with --no-agents.
Self-maintenance — every .context.yaml embeds a maintenance field instructing LLMs to update the summary, decisions, and constraints after modifying files. Works across all tools.
MIT
