---
type: "source-note"
title: "Notes on: Agent-assisted data science with marimo notebooks"
raw: "agent-assisted-data-science-with-marimo-notebooks"
url: "https://ericmjl.github.io/blog/2026/10/14/agent-assisted-data-science-with-marimo/"
created_at: "2026-12-06T15:36:02Z"
updated_at: "2026-12-06T15:36:02Z"
---

# Notes on: Agent-assisted data science with marimo notebooks

- Source: [[agent-assisted-data-science-with-marimo-notebooks]]
- Link: <https://ericmjl.github.io/blog/2026/10/14/agent-assisted-data-science-with-marimo/>

## What it says

Eric walks through his setup for agentic data science with marimo notebooks: pick a harness and a model, write instruction files that hold the agent to notebook standards, load the official marimo-pair skill, and run marimo in a sandboxed environment with uv or pixi. Then pair the agent with a live notebook and work in a loop where you think out loud and the agent types, one idea unit at a time. Feedback goes through marimo-lens, which attaches a selection and a note to the output and the code behind it, and a finished notebook can be presented with CellTour, a reveal.js export, or Marimo Studio, all from the same plain-text .py artifact.

## Claims drawn from this source

- **Agents do their best data science work when the environment is structured around them.** The setup is a harness and a model, instruction files that hold the agent to your standards, a skill that teaches marimo specifics, and a sandboxed environment, followed by pairing the agent with a live notebook.
- **For interactive notebook sessions, faster models keep the loop conversational.** Eric's ranking, fastest to slowest, is Composer 2.5, Grok 4.6 fast, GLM 5.3 Flash, and GPT 5.6 on medium effort. Slower models can handle more work in one shot but need more prompting and wait longer for feedback, so he leans toward the fast end for interactive sessions.
- **AGENTS.md holds the agent to three notebook standards: the sandwich, named cells, and hidden code.** The sandwich wraps every code cell in narration before and after (markdown, code, output, markdown). Named cells give both people a vocabulary to point at work by name. Code stays hidden by default with @app.cell(hide_code=True), while narration and outputs stay in view.
- **The official marimo-pair skill should be installed per data-science repository, not globally.** The marimo team maintains marimo-pair as the recommended way to collaborate with agents on notebooks, and it teaches the agent how to drive a live notebook. A growing pile of global skills bloats every session, including ones that are not data science work.
- **Sandbox mode records each notebook's dependencies in the .py file itself.** Run marimo through uv or pixi in sandbox mode. marimo writes PEP 723 inline script metadata into the notebook file and prepares an isolated environment from those requirements, so when the agent installs what an analysis needs, the notebook carries that environment with it.
- **Each session follows the same shape: start marimo, pair the agent, state the goal, then iterate one idea unit at a time.** Start with uvx marimo edit --sandbox notebook.py (or the pixi equivalent), pair the agent so it can read, write, and run cells in the live kernel, state the analysis goal out loud, have the agent write opening narration, then iterate one plot, table view, statistical test, or model fit at a time, including custom anywidget viewers when the data calls for them.
- **marimo-lens attaches feedback to the output you are looking at, along with the code and data behind it.** You point at a cell output, drop a note there, and Lens hands the agent the selection together with the code and data behind it. After a fix, the agent can post a message back onto the notebook next to the output it changed.
- **marimo-pair, marimo-lens, and presentation tools all work from one plain-text .py notebook.** CellTour walks through named cells, marimo can export a slides layout as a reveal.js deck, and Marimo Studio builds apps, reports, and presentations on top of the same notebook. The notebook, the slides, and the app can all go into git.
