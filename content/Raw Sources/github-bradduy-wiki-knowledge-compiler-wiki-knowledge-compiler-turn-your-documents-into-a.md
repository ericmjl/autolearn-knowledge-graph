---
title: "GitHub - bradduy/wiki-knowledge-compiler: Wiki Knowledge Compiler: Turn your documents into a personal LLM knowledge base"
type: "raw-source"
url: "https://github.com/bradduy/wiki-knowledge-compiler"
author: "GitHub (no individual author named)"
publication: "GitHub"
published: "2026-04-05"
archived: "2026-12-04T10:01:13Z"
created: "2026-12-04T10:01:13Z"
date: "2026-12-04"
---

> [!quote] Original source
> **Author(s):** GitHub (no individual author named)  
> **Title:** GitHub - bradduy/wiki-knowledge-compiler: Wiki Knowledge Compiler: Turn your documents into a personal LLM knowledge base  
> **Published in:** GitHub  
> **Date:** 2026-04-05  
> **Original:** <https://github.com/bradduy/wiki-knowledge-compiler>
>
> This is a plain-text archive kept so the wiki's notes can be checked against the source. Images, scripts and embedded media were removed. All rights stay with the original author(s); read and cite the original at the link above.

Notes on this source: [[notes-on-github-bradduy-wiki-knowledge-compiler-wiki-knowledge-compiler-turn-your-documents-into-a|Source note]]
Themes: [[Retrieval and agentic data science]]
Why it was archived: How retention decay constants should be set per fact type in a compiled wiki, and how confirmation against a new source interacts with decay?

## Archived text

Turn your documents into a personal knowledge base — powered by AI, stored as simple files.

- Added knowledge graph that extracts named entities (people, projects, technologies, decisions) during ingestion and connects them with typed relationships in .data/entities/
- Added typed relationships between concepts with semantic meaning: extends, contradicts, supersedes, depends-on, generalizes, component-of
- Added confidence scoring to every page (high/medium/low) with verified dates and source authority tracking (primary/secondary/commentary)
- Added supersession — when new info replaces old, pages are linked with supersedes/superseded_by instead of being silently overwritten
- Added graph-aware queries to /wiki — walks entity relationships alongside keyword/semantic search to find connections that text search misses
- Added /wiki-audit command to check wiki health: broken links, orphan pages, stale content, missing frontmatter, citation mismatches, contradictions, entity graph issues — auto-fixes what it can, reports the rest
- Added privacy filter that auto-strips API keys, tokens, passwords, and PII from derived content during ingestion (raw sources are never modified). Pages tagged with visibility: public/private/internal
- Added contradiction resolution — when sources disagree, both sides are scored by recency, authority, and evidence count. Stronger claims supersede weaker ones; close calls flagged for human review
- Added retention decay — confidence decays over time unless pages are accessed or reinforced. Each page type has its own half-life (concepts: 180 days, insights: 60 days, drafts: 30 days)
- Added crystallization — when /wiki synthesizes 3+ sources, it auto-generates a digest page capturing the question, answer, sources, key connections, and lessons
- Added quality scoring — every page scored 0–100 across 5 dimensions (frontmatter, citations, freshness, relationships, content). Grades A–F. Pages below 60 flagged during /wiki-update and /wiki-audit
- Improved /wiki-ingest to extract entities, apply privacy filtering, and set confidence/authority on summaries
- Improved /wiki-update to apply retention decay and compute quality scores after rebuilding indexes
- Improved /wiki-insights to read entity graph for structural connections alongside topic and concept pages

Upgrading from v0.0.x? Run /wiki-setup again to initialize the new .data/entities/ directory. Your existing wiki pages will continue to work — new fields (confidence, verified, entities, typed related) are added incrementally as you ingest new documents or run /wiki-update. No migration needed.

- 📅 Scheduled updates — /wiki-schedule auto-runs /wiki-update on a cron schedule via remote agents.
- 🔀 Mixed ingest — /wiki-ingest accepts files + URLs in a single command.
- 🔄 Auto-ingest on update — /wiki-update detects and ingests new files dropped into raw/.
- 📝 Simpler commands — /wiki-query renamed to /wiki.
- 📁 Flat structure — Removed knowledge-base/ wrapper; raw/ and wiki/ live at project root.
- 📥 Batch ingestion — Folders, multiple files, and glob patterns.
- 🔍 Search tiers — Grep for small projects, qmd for medium/large.
- 🔮 Obsidian integration — Auto-install and setup during /wiki-setup.
- ⚙️ Cross-platform auto-install — Node.js, qmd, Obsidian on macOS, Linux, and Windows.

🇬🇧 English · 🇻🇳 Tiếng Việt · 🇨🇳 简体中文 · 🇰🇷 한국어 · 🇯🇵 日本語 · 🇩🇪 Deutsch · 🇫🇷 Français · 🇷🇺 Русский

Three steps. Everything installs automatically — you don't need to set up anything yourself.

Step 1 — Install the plugin:

/plugin marketplace add bradduy/wiki-knowledge-compiler

After adding, configure it in the marketplace:

- Run /plugin → select Marketplace tab
- Find wiki-knowledge-compiler and open it
- Click Enable and choose the scope — pick the project folder where you want your wiki to live
- Confirm — this grants the plugin permission to create files and run commands in that folder

Step 2 — Run setup:

/wiki-setup

Pick your project size (small, medium, or large). The plugin handles the rest — it installs any tools you need, builds your wiki folder, and even offers to set up Obsidian so you can browse your wiki visually.

Step 3 — Add your first document:

/wiki-ingest ~/Documents/my-article.md

Done. Your wiki is live.

Each command tells you what to try next, so you always know the next step.

Recommended order: /wiki-setup → /wiki-ingest → /wiki → /wiki-insights → /wiki-update → /wiki-audit → /wiki-schedule

You can add documents in many ways:

# One file

/wiki-ingest ~/Documents/article.md

# A whole folder (scans everything inside)

/wiki-ingest ~/Documents/research/

# Multiple files at once

/wiki-ingest ~/notes/meeting1.md ~/notes/meeting2.md

# All PDFs in a folder

/wiki-ingest ~/papers/*.pdf

# A URL

/wiki-ingest https://example.com/interesting-article

# Or just paste text directly after the command

For folders and multiple files, the plugin shows progress as it works through each one.

Say you add an article about climate change:

/wiki-ingest ~/Articles/ipcc-summary-2023.md

The plugin creates:

Now add a second article about energy policy. The plugin notices both sources discuss carbon budgets and links them automatically — concepts get typed relationships (extends, contradicts, depends-on), and entities connect across sources.

When you ask:

/wiki How do carbon budgets affect energy policy?

The plugin doesn't just search by keywords. It walks the knowledge graph — starting from the "carbon budget" concept, following its relationships to connected entities and topics — and finds connections that keyword search would miss. You get an answer that draws from both sources, with links to exactly where each fact came from.

Every document you add doesn't just create pages — it builds a knowledge graph. The plugin extracts named entities (people, projects, technologies, decisions) and connects them with typed relationships.

Redis ──uses──→ Auth Service ──maintained-by──→ Brad

  │                                              │

  └──depends-on──→ PostgreSQL           owns ←───┘

                        │                Auth Migration

                        └──replaces──→ MySQL

This means when you ask "what's the impact of upgrading Redis?", the plugin walks outward from Redis through uses, depends-on, and maintained-by edges — finding every connected service, person, and decision. Not just pages that mention "Redis" by name.

What gets extracted automatically:

Not all knowledge is equally reliable. Every page in your wiki carries metadata that helps you trust it:

- Confidence — high, medium, or low based on how many sources support it
- Verified date — when the content was last confirmed accurate
- Authority — whether a source is primary (original research), secondary (review), or commentary (opinion)
- Typed relationships — connections between concepts aren't just links, they have meaning: extends, contradicts, supersedes, depends-on

When two sources disagree, the plugin flags the contradiction and links both sides — so you see the conflict instead of getting silently wrong answers.

When newer information replaces older claims, the old page is marked as superseded with a link to what replaced it. Nothing is deleted — you can always trace the history.

During setup, you'll be asked if you want Obsidian — a free app for browsing your wiki visually. It's installed automatically if you say yes.

Open your project folder in Obsidian and you get:

- 🕸️ Graph View — a visual map of all your pages and how they connect
- 🔙 Backlinks — click any page to see everything that links to it
- 🔍 Search — find anything across your entire wiki
- ⚡ Live sync — new pages from /wiki-ingest appear in Obsidian right away

This is optional. Your wiki works perfectly with just the commands.

your-project/

  📄 raw/           Your original documents (never modified)

  📚 wiki/          All generated pages (summaries, concepts, topics, insights)

  .data/            Internal working data (hidden)

No wrapper folder. raw/ and wiki/ live right in your project. If raw/ already exists, setup just adds wiki/ next to it.

All files are plain Markdown. Open them with any text editor, Obsidian, or VS Code.

- 🌱 Start small. Add 2–3 sources and try /wiki before adding more.
- 🎯 Be specific. "What does source X say about Y?" works better than vague questions.
- ✨ Try /wiki-insights after adding several sources on a topic — it finds patterns you might miss.
- 🔒 Your sources are safe. The plugin never changes your original files.

/wiki-setup handles everything automatically based on your project size:

The plugin detects your operating system (macOS, Linux, Windows) and installs everything using the right method for your machine. If anything fails, it falls back to built-in search — you're never stuck.

/plugin marketplace add bradduy/wiki-knowledge-compiler

After adding, configure it in the marketplace:

- Run /plugin → select Marketplace tab
- Find wiki-knowledge-compiler and open it
- Click Enable and choose the scope — pick the project folder where you want your wiki to live
- Confirm — this grants the plugin permission to create files and run commands in that folder

git clone https://github.com/bradduy/wiki-knowledge-compiler.git

cd wiki-knowledge-compiler

Open in Claude Code and run /wiki-setup.

git clone https://github.com/bradduy/wiki-knowledge-compiler.git /tmp/wkc

cp -r /tmp/wkc/.claude/ your-project/.claude/

cp -r /tmp/wkc/.claude-plugin/ your-project/.claude-plugin/

cp -r /tmp/wkc/{agents,skills,templates} your-project/

cp /tmp/wkc/CLAUDE.md your-project/CLAUDE.md

cp /tmp/wkc/.data/wiki.config.md your-project/.data/wiki.config.md

bash /tmp/wkc/scripts/init-kb.sh your-project/knowledge-base

rm -rf /tmp/wkc

Then run /wiki-setup.

- 📡 Works offline. Everything is on your computer.
- 📄 Plain text files. No database or special software needed to read your wiki.
- 📑 PDFs supported. Complex layouts (tables, multi-column) may not extract perfectly.
- 👤 Designed for personal use. Single user.
- 🕐 Want version history? Run git init in your knowledge base folder.

Want to improve the plugin? See the contributing guide or open an issue.

MIT
