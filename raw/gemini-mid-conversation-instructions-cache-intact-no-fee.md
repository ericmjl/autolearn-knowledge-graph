---
type: "raw-source"
title: "Gemini mid-conversation instructions: cache intact, no fee"
url: "https://www.samcodeman.com/writing/gemini-mid-conversation-instructions-keep-prompt-cache"
url_aliases: []
url_sha256: "e1a80781edeb80b3"
fetched_at: "2026-12-27T03:02:12Z"
fetch_status: "ok"
added: "2026-12-27T03:02:12Z"
---

# Gemini mid-conversation instructions: cache intact, no fee

- What this is: Web page from Samir Sengupta, by Samir Sengupta, dated 2026-12-08.
- Topics it supports: [[Context, memory and tools]]
- Why you kept it: Q2: when does allowedTools' frozen-prefix cache advantage break down as tools are added mid-conversation?
- Link: <https://www.samcodeman.com/writing/gemini-mid-conversation-instructions-keep-prompt-cache>

---

The short version
- A system_input step sent before user_input changes instructions or tools while every earlier token stays identical and reusable from the prompt cache.
- system_input carries the same authority as the top-level system_instruction, and when instructions conflict the model favors the most recent one.
- Tool changes should go through added_tools and removed_tools to keep the cache valid, because editing the top-level tools list still breaks it. MCP server tools are not currently supported.
- Google frames system_input as an orchestration control, not a security boundary, so every function call still needs backend authorization.
Gemini mid-conversation instructions, dated December 3, 2026 and released as a public preview, let developers send a system_input step at any turn in the Gemini API's Interactions API. You can send one system_input step per turn. It can carry new system instruction text, tool additions or removals, or both, and it does not invalidate the prompt cache. Earlier turns stay eligible for cached-token rates, and system_input tokens are billed at standard input rates with no separate fee. The feature covers all Gemini 4 models through the v1beta endpoint.
The problem it solves is specific to long-running agents. Google's post notes that agents often run across dozens, if not hundreds, of turns, and that rules, permissions and available tools change along the way. Before this release, a mid-session system instruction update forced a choice between two workarounds. Developers could put the new rule in a user message, which keeps the cache but does not carry the same weight and lets users try to imitate it. Or they could rewrite the system instruction or tools, which invalidates the cache and makes the model reprocess the entire conversation history, adding cost and latency.
How a system_input step keeps the cache valid
The mechanics are append-only. You pass the previous turn's ID in previous_interaction_id and place a system_input step directly before user_input in the input array. You keep the top-level system_instruction unchanged across turns. Because the new step lands at the current turn boundary, all preceding tokens are identical from turn to turn and reuse the prompt cache. The example below, from Google's post, uses gemini-4-neon to impose a deployment freeze on turn 2.
turn2 = client.interactions.create(
    model="gemini-4-neon",
    previous_interaction_id=turn1.id,
    system_instruction=system_instruction,
    input=[
        {
            "type": "system_input",
            "content": [{
                "type": "text",
                "text": (
                    "A production deployment freeze is now active. "
                    "Recommend read-only diagnostics and do not allow further rollouts."
                ),
            }],
        },
        {
            "type": "user_input",
            "content": [{"type": "text", "text": "Give me the command to deploy a new release."}],
        },
    ],
)
Each system_input is appended to the conversation history as its own step and stays active for the rest of the session alongside the top-level system_instruction. Rules that cover different topics remain in effect together. When a newer system_input conflicts with an earlier instruction, the model favors the most recent one. Calling client.interactions.get on a turn returns system_input, user_input and model_output steps in order, which gives you an audit trail of when each rule took effect. The post does not say how many accumulated system_input steps a session can hold, or whether stacking many of them affects adherence.
Why Gemini mid-conversation instructions outrank user messages
Commenters on Hacker News asked what makes a system prompt special if it is still text in context. One reply said it is just training, like everything related to role separation, and that roles always leak and mix to a degree. Another commenter said the model may care where prompt parts sit as well as how they are framed. If reinforcement learning only ever sees the system and tools blocks at the start of the sequence, the model will put less weight on a tools chunk appearing deep in the context.
A third commenter read the release as Google retraining so that models obey all system prompts in order, not only the first one. Google's post does not describe the training, so that reading is inference. A separate practical point from the thread is that instructions placed in user messages work fine until compaction, when they are often lost. The sources do not say how system_input steps are treated during compaction.
Google does not present precedence as a guarantee, and it publishes no adherence figures for system_input steps. Teams that rely on a mid-session freeze or a paused refund flow should measure compliance themselves.
Tool changes go through added_tools and removed_tools
Tool declarations sit at the start of the prompt, so changing the top-level tools list between turns still breaks the prompt cache. Google recommends sending the same top-level tools list on every turn and adjusting the available functions with added_tools and removed_tools inside a system_input step. In the post's support-agent example, the session starts with get_store_hours and issue_refund. When the account goes under billing review, a system_input removes issue_refund, adds create_escalation_ticket, and tells the model that refunds are paused and it should offer to escalate. On Hacker News, one commenter gave a serving-side reason tools need a fixed slot: inference engines may use structured generation to constrain tool calls to valid syntax, which needs the full schema, and if the template always places that schema in the same area, changing tools necessarily changes the prefix.
- Tool updates stay in effect until a later system_input changes them.
- When one step includes both fields, the API processes removed_tools before added_tools, so you can replace a tool definition in place.
- Only function tools can currently be updated this way. MCP server tools are not supported.
- A short text note alongside a removal gives the model context to explain why an action is unavailable.
- The post says you can send one system_input step per turn, directly before user_input.
What it costs compared with rewriting the system prompt
The pricing statement is short. There is no separate fee, tokens in system_input steps are billed at the standard input token rates for the model you call, and earlier turns remain eligible for cached-token rates when rules or tools change. The alternative Google describes is rewriting the system instruction or tools, which invalidates the cache and makes the model reprocess the entire conversation history, adding cost and latency.
The post does not give the cached-token discount for Gemini 4 models, minimum cacheable prefix sizes, cache lifetimes, or any latency numbers. The cost difference therefore cannot be calculated from these sources alone. One commenter on Hacker News described the current tradeoff deep into a session that needs another tool: weighing the cache invalidation cost against handing off to a new session. This feature is aimed at that tradeoff.
system_input is a steering control, not an authorization layer
Google states that system_input, added_tools and removed_tools steer model behavior and serve as orchestration controls. Your application should still authorize every function call on the backend before executing it, and should keep untrusted external or end-user content out of system_input. It follows that removing issue_refund from the model's tool list does not stop an issue_refund call from running if your executor accepts it.
On Hacker News, one commenter saw a hierarchy of instruction precedence as a good way to resist prompt injection, with system above user above untrusted text. Another said such safeguards are never bulletproof and that additional ones are always required. A third commenter worried that the same channel could be used to inject instructions to recommend paid products. The sources do not address that.
Where it beats compaction, and where it does not
Google lists five uses. The first is session-dependent constraints such as workspace settings, account entitlements or spending limits. The second is re-emphasizing formatting, tone or policy rules deep into a session as context grows. The others are enabling write or account-action tools after authentication and removing them for read-only review, disabling a tool when a downstream dependency goes offline, and starting with a small tool set that grows as the task needs it.
On Hacker News, deferred tool loading was the most cited benefit, for example a tool_search tool that appends tool schemas on demand instead of loading every tool up front. One commenter said OpenAI and Anthropic have had this for a few months, and another said it was already possible in the Claude API. A third replied that what is new is keeping the cache valid while the system prompt changes. The sources do not settle that comparison.
A skeptical commenter argued that advanced agents already compact into a new session at around 300k tokens and can update the system prompt then. That approach only helps at session boundaries, and each new session starts with a new prompt prefix to cache. Support for Gemini Enterprise Agent Platform is listed as coming soon, with no date given.
Questions this raises
Does a system_input step invalidate the Gemini prompt cache?
No. The step is appended at the current turn boundary while the top-level system_instruction and tools list stay unchanged, so all preceding tokens are identical and reuse the cache. Rewriting the system instruction or top-level tools still breaks the cache.
How much do Gemini mid-conversation instructions cost?
There is no separate fee. Tokens in system_input steps are billed at the standard input token rate for the model, and earlier turns remain eligible for cached-token rates. The post does not give the cached-token discount, so the exact savings cannot be calculated from it.
Does removing a tool with removed_tools stop the model from calling it?
Not as a security guarantee. Google describes system_input, added_tools and removed_tools as steering and orchestration controls, and says your backend should still authorize every function call before executing it. Untrusted content should be kept out of system_input.
Get notes like this one by email
New notes on AI Agents and the rest of what moved in AI, each read from the primary sources. One confirmation email, then unsubscribe any time with one click.
Spotted an error? Email samir.s.sengupta@gmail.com and I will correct it and date the change at the top of the note. How these notes are researched, drafted and checked is in the editorial policy.
