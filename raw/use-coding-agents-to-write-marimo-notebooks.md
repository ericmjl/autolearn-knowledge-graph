---
type: "raw-source"
title: "Use coding agents to write Marimo notebooks"
url: "https://ericmjl.github.io/blog/2025/10/28/use-coding-agents-to-write-marimo-notebooks/"
url_aliases: []
url_sha256: "49d859865d3229bb"
fetched_at: "2026-12-06T14:55:42Z"
fetch_status: "ok"
added: "2026-12-06T14:55:42Z"
---

# Use coding agents to write Marimo notebooks

- What this is: Web page from ericmjl.github.io, by Eric J Ma, dated 2025-10-28.
- Topics it supports: [[Loop engineering]], [[Agentic data science]]
- Why you kept it: Seed the Agentic data science map with Eric Ma's walkthrough of coding agents writing marimo notebooks for data science work.
- Link: <https://ericmjl.github.io/blog/2025/10/28/use-coding-agents-to-write-marimo-notebooks/>

---

written by Eric J. Ma on 2025-10-28 | tags:
In this blog post, I share how combining AI coding assistants with Marimo notebooks can supercharge your Python development and data science workflows. I walk through handy features like the --watch flag for live updates, the marimo check command for code quality, and even advanced options like MCP and built-in AI editing. Curious how you can automate and speed up your notebook workflow while keeping your code clean?
If you're like me, you might find coding with AI assistants somewhat addictive. And if you're like me, you might also like to write code in Marimo notebooks, the modern alternative to Jupyter that offers better reproducibility and cleaner Python development.
Turns out there's a way to put these two together for automated Python development and data science workflows, creating a powerful combination for rapid prototyping and iterative coding.
--watch Flag
A few months ago, at SciPy 2025, my friend Trevor Manz showed me a cool neat trick for writing Marimo notebooks. Apart from launching a Marimo notebook in sandbox mode, you add a --watch flag:
uvx marimo edit --sandbox my_notebook.py --watch
When edits are made to the source file notebook.py, they will now be reflected in the browser as well. This was my reaction:
If you ever meet Trevor in person, he can confirm that reaction of mine.
marimo check
So now, AI coding assistants can write your Marimo notebooks for you... but it's not always going to be correct first time, right? After all, the latest features of Marimo are not going to be part of the large language model training sets.
Turns out, Marimo also ships with a check command that you can ask coding agents to call on:
uvx marimo check my_notebook.py
And that will print to stdout any issues that Marimo finds that break its execution model, such as variables that are repeated variables or invalid cells.
You can instruct coding agents to always run marimo check by adding the following prompt (or analogous) into AGENTS.md:
When editing Marimo notebooks, always run `uvx marimo check` on the file and fix all issues that you find.
This will virtually guarantee correctly-written, AI-generated notebooks. All that's left for us as users is to check the correctness of the analysis that was done.
Now, AI coding assistants (like Cursor, GitHub Copilot, or Claude Code) can write and edit large chunks of Marimo notebook cells for you, check what they wrote, and fix any syntactic issues that show up. And by checking that the cells are syntactically valid. Now you can speed-run those routine and yet highly mundane data manipulation code-writing activities while making yourself an espresso drink. This aligns perfectly with my philosophy on optimizing for productivity in data science workflows.
I've used this mode to speed-run first versions of probabilistic models in PyMC, create explainer notebooks for hard concepts, make notebooks that process data, and many, many more things that you'd usually be able to do within a coding notebook system. The key thing that makes this work is feedback given (via the command line) that the coding agent can use for self-correction.
It doesn't stop there, though. There's a new --mcp flag that makes a notebook an MCP server that coding agents can connect to; read more about it here. Marimo also has built-in AI editing capabilities itself as well. Check out the functionality here, as well as Vincent Warmerdam's short video on using coding agents from within Marimo. He's got my vote for best facial/eyebrow expressions from a coding YouTuber!
After sharing this post on LinkedIn, Séverin H. shared a couple of additional use cases worth highlighting:
One use case I would also recommend is getting the coding assistant to run queries for you, especially when it is to debug a existing query. You can ask [it] to check for corner cases (and especially dig into the data to understand the corner cases).
The --watch flag is indeed very interesting use case. Also to note they created a Claude.md to get you started that you can directly curl:
curl https://docs.marimo.io/CLAUDE.md > [your agents.md file]
Some more reference from their blog: https://marimo.io/blog/claude-code
Thanks for the suggestions, Séverin!
@article{
    ericmjl-2025-use-coding-agents-to-write-marimo-notebooks,
    author = {Eric J. Ma},
    title = {Use coding agents to write Marimo notebooks},
    year = {2025},
    month = {10},
    day = {28},
    howpublished = {\url{https://ericmjl.github.io}},
    journal = {Eric J. Ma's Blog},
    url = {https://ericmjl.github.io/blog/2025/10/28/use-coding-agents-to-write-marimo-notebooks},
}
  
    I send out a newsletter with tips and tools for data scientists. Come check it out at Substack.
# TODO(eric): learn how to learn anything. feb 2027.
If you would like to sponsor the coffee that goes into making my posts, please consider GitHub Sponsors!
