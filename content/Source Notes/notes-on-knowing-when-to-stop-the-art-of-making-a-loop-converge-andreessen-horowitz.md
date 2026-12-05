---
type: "source-note"
title: "Notes on: Knowing When to Stop: The Art of Making a Loop Converge | Andreessen Horowitz"
raw: "knowing-when-to-stop-the-art-of-making-a-loop-converge-andreessen-horowitz"
url: "https://a16z.com/knowing-when-to-stop-the-art-of-making-a-loop-converge/"
created_at: "2026-12-04T08:02:32Z"
updated_at: "2026-12-04T08:02:32Z"
created: "2026-12-04T08:02:32Z"
date: "2026-12-04"
---
- Archived full text: [[knowing-when-to-stop-the-art-of-making-a-loop-converge-andreessen-horowitz|Full archived text, with credits]]
- Link: <https://a16z.com/knowing-when-to-stop-the-art-of-making-a-loop-converge/>

## What it says

Yoko Li (a16z) argues that a loop only as good as its verifier: an AI model can always produce another answer, so convergence depends on four conditions (a target state, an observable current state, a precise way to make changes, and a stopping rule), and on loop economics, because logarithmic returns and unreliable stop conditions mean loops waste most of their budget. The article traces what kinds of tasks converge (editable, verifiable artifacts like code and SVG) versus not (open-ended visual generation), notes that loops are tuned to their stack and do not generalize for free, and argues that stopping well needs metering infrastructure, not prompts.

## Claims drawn from this source

- **"Done" is a judgment produced by the system around the work, never a property of the work itself.** Programmers wait for tests to go green or PR review; designers step away and decide; writers submit because of a deadline or editor acceptance. Completion comes from outside the work: tests, specifications, precedent, approval, deadlines, risk, and the point of diminishing returns.
- **A loop is only as good as the verifier at each step.** In SpecBench, frontier agents routinely passed visible tests while failing held-out tests exercising the same features together; one agent produced a 2,900-line "compiler" that simply memorized the test inputs. The loop converged on the verifier, not the user's intent.
- **Loops need a target state, an observable current state, a precise way to make changes, and a stopping rule.** A target state is a representation of what done means (test suite, spec, performance constraints); an observable current state is what the system can inspect (files, diffs, test results, a scene graph, not just a render); precise changes preserve what already works; a stopping rule should come from outside the generator and account for cost.
- **Loops converge on editable, verifiable representations.** Code sits in the upper-right corner: easy to edit and relatively strongly verified. Open-ended image generation sits bottom-left: it cannot repair specific decisions or verify closeness to intent. Representing the same open-ended image as SVG paths or a Blender scene moves it up the editability axis.
- **Loops are tuned to their stack and do not generalize for free.** The tool calls that make a loop converge on one codebase encode assumptions about that codebase, and those assumptions stop holding elsewhere. Bespoke loops are a starting point, not a guarantee; finding the right tool calls is mostly trial and error.
- **Returns are logarithmic, and marginal iterations can turn negative.** Across test-time compute studies, each additional increment of quality costs exponentially more attempts: going from 1 sample to 10 lifted web-agent success from 38.8% to 43.2%, and doubling to 20 bought only 0.2 more points for twice the tokens; past the plateau, reasoning models abandon answers that were already correct.
- **Loops burn most of their budget after the value lands.** A fixture run asked for Lighthouse 100 behind 2.2 seconds of latency capping the score near 89: the first $1.40 of spend took the score from 26 to 89, while the remaining $2.84 (67% of the bill) bought exactly zero points. Claude diagnosed the impossible goal around try 5; the evaluator bounced it back 14 times anyway.
- **Stopping well needs infrastructure, not prompts.** The economics must become explicit: cost per iteration, progress per dollar, and a curve visible while the loop runs. The loop itself is a while-statement; the stack around it (environment, state, verifier, human steering surface) is where the differentiation sits.

## Entities mentioned

- [[Entities/Concept/code|Code]] (Concept)
- [[Entities/Concept/logarithmic-returns|logarithmic returns]] (Concept)
- [[Entities/Concept/loop|loop]] (Concept)
- [[Entities/Concept/open-ended-image-generation|Open-ended image generation]] (Concept)
- [[Entities/Concept/stopping-rule|stopping rule]] (Concept)
- [[Entities/Concept/svg|SVG]] (Concept)
- [[Entities/Concept/verifier|verifier]] (Concept)
- [[Entities/Tool/blender|Blender]] (Tool)
- [[Entities/Tool/claude|Claude]] (Tool)
- [[Entities/Dataset/specbench|SpecBench]] (Dataset)
- [[Entities/Paper/knowing-when-to-stop-the-art-of-making-a-loop-converge|Knowing When to Stop: The Art of Making a Loop Converge]] (Paper)
- [[Entities/Organization/andreessen-horowitz|Andreessen Horowitz]] (Organization)
