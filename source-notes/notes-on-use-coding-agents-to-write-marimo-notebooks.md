---
type: "source-note"
title: "Notes on: Use coding agents to write Marimo notebooks"
raw: "use-coding-agents-to-write-marimo-notebooks"
url: "https://ericmjl.github.io/blog/2025/10/28/use-coding-agents-to-write-marimo-notebooks/"
created_at: "2026-12-06T14:56:18Z"
updated_at: "2026-12-06T14:56:18Z"
---

# Notes on: Use coding agents to write Marimo notebooks

- Source: [[use-coding-agents-to-write-marimo-notebooks]]
- Link: <https://ericmjl.github.io/blog/2025/10/28/use-coding-agents-to-write-marimo-notebooks/>

## What it says

Eric shows how to combine AI coding assistants with marimo notebooks for data science work. Launch marimo in sandbox mode with the --watch flag so file edits show up in the browser, and have the agent run marimo check after edits so it can fix problems that break marimo's execution model, such as repeated variables or invalid cells. A rule in AGENTS.md that always runs uvx marimo check and fixes what it finds is what makes the loop reliable; the person still judges whether the analysis itself is right. Eric has used this to speed-run first versions of PyMC models, explainer notebooks, and data-processing notebooks, and he notes a --mcp flag that turns a notebook into an MCP server plus marimo's own built-in AI editing.

## Claims drawn from this source

- **AI coding assistants and marimo notebooks can be combined for data science workflows.** Eric puts coding agents together with marimo, a reproducible Python notebook, so the agent can write and edit notebook cells for rapid prototyping and iterative data science work.
- **The --watch flag reflects source-file edits in the live marimo browser session.** Launch with uvx marimo edit --sandbox my_notebook.py --watch. When the source .py file is edited, the notebook in the browser updates to match. Trevor Manz showed Eric this at SciPy 2025.
- **marimo check reports problems that break marimo's execution model.** uvx marimo check my_notebook.py prints issues such as repeated variables or invalid cells. Eric notes that the latest marimo features will not always be in a model's training data, so first drafts are not always valid.
- **An AGENTS.md rule to always run marimo check and fix the issues makes AI-generated notebooks syntactically valid.** The suggested rule is: when editing marimo notebooks, always run uvx marimo check on the file and fix all issues that you find. That virtually guarantees correctly written notebooks; the user still has to check that the analysis itself is correct.
- **Command-line check feedback is what lets the agent self-correct.** Agents can write and edit large chunks of marimo cells, run the check, and fix syntactic issues from stdout. Eric has used this to speed-run first versions of probabilistic models in PyMC, explainer notebooks for hard concepts, and notebooks that process data.
- **A notebook can also be exposed as an MCP server, and marimo has built-in AI editing.** A --mcp flag makes a notebook an MCP server that coding agents can connect to. marimo also has built-in AI editing, which Vincent Warmerdam has demonstrated from inside marimo.
- **Agents can run queries to debug existing analyses and inspect corner cases in the data.** In a LinkedIn comment that Eric added as an addendum, Séverin H. recommends having the assistant run queries, especially to debug an existing query, and to check corner cases by digging into the data. He also notes a marimo CLAUDE.md starter that can be curled into an agents file.
