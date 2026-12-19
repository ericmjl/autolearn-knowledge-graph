---
type: "raw-source"
title: "Compaction at a token threshold"
url: "https://platform.claude.com/docs/en/build-with-claude/compaction-threshold"
url_aliases: []
url_sha256: "3fb8422441085d6b"
fetched_at: "2026-12-19T09:01:50Z"
fetch_status: "ok"
added: "2026-12-19T09:01:50Z"
---

# Compaction at a token threshold

- What this is: Web page from Claude Platform Docs, dated 2026-01-12.
- Topics it supports: [[Context, memory and tools]]
- Why you kept it: How should compaction quality be measured post-compaction and does cache-continuity survive providers with different prompt-caching semantics?
- Link: <https://platform.claude.com/docs/en/build-with-claude/compaction-threshold>

---

Compaction at a token threshold
Have the API summarize older context automatically, inside an ordinary request, when the conversation reaches a token threshold you set.
Usage differs by product
compact_20260112 edit; compaction starts at 150,000 input tokens by default.
Threshold compaction is the automatic kind of compaction: you set a token threshold on your ordinary requests, and the API summarizes older context partway through a request once the threshold is reached. It is supported alongside on-demand compaction, where you decide when the summary is written (see Compaction on demand). To choose between them, see Choose how to compact.
Compaction extends the effective context length for long-running conversations and tasks by automatically summarizing older context when approaching the context window limit. It also keeps the active context small: as a conversation grows, response quality degrades, so compaction replaces older content with a concise summary.
This is ideal for:
- Chat-based, multi-turn conversations where you want users to use one chat for a long period of time
- Task-oriented prompts that require a lot of follow-up work (often tool use) that might exceed the context window
How compaction works
When compaction is enabled, Claude automatically summarizes your conversation when it reaches the configured token threshold. The API:
- Detects when input tokens reach your specified trigger threshold.
- Generates a summary of the current conversation.
- Creates a compaction block containing the summary.
- Continues the response with the compacted context.
On subsequent requests, append the response to your messages. The API automatically drops all content blocks prior to the compaction block, continuing the conversation from the summary.
Basic usage
Enable compaction by adding the compact_20260112 strategy to context_management.edits in your Messages API request.
curl https://api.anthropic.com/v1/messages \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: compact-2026-01-12" \
  -H "content-type: application/json" \
  -d '{
    "model": "claude-opus-5-5",
    "max_tokens": 16000,
    "messages": [
      {
        "role": "user",
        "content": "Help me build a website"
      }
    ],
    "context_management": {
      "edits": [
        {
          "type": "compact_20260112"
        }
      ]
    }
  }'ant beta:messages create --beta compact-2026-01-12 <<'YAML'
model: claude-opus-5-5
max_tokens: 16000
messages:
  - role: user
    content: Help me build a website
context_management:
  edits:
    - type: compact_20260112
YAMLclient = anthropic.Anthropic()
messages = [{"role": "user", "content": "Help me build a website"}]
response = client.beta.messages.create(
    betas=["compact-2026-01-12"],
    model="claude-opus-5-5",
    max_tokens=16000,
    messages=messages,
    context_management={"edits": [{"type": "compact_20260112"}]},
)
# Append the response (including any compaction block) to continue the conversation
messages.append({"role": "assistant", "content": response.content})const client = new Anthropic();
const messages: Anthropic.Beta.Messages.BetaMessageParam[] = [
  { role: "user", content: "Help me build a website" }
];
const response = await client.beta.messages.create({
  betas: ["compact-2026-01-12"],
  model: "claude-opus-5-5",
  max_tokens: 16000,
  messages,
  context_management: {
    edits: [
      {
        type: "compact_20260112"
      }
    ]
  }
});
// Append the response (including any compaction block) to continue the conversation
messages.push({
  role: "assistant",
  content: response.content
});AnthropicClient client = new();
var messages = new List<BetaMessageParam>
{
    new BetaUserMessageParam { Content = "Help me build a website" }
};
var parameters = new MessageCreateParams
{
    Betas = ["compact-2026-01-12"],
    Model = Model.ClaudeOpus5_5,
    MaxTokens = 16000,
    Messages = messages,
    ContextManagement = new BetaContextManagementConfig
    {
        Edits = [new BetaCompact20260112Edit()]
    }
};
var response = await client.Beta.Messages.Create(parameters);
// Append the response (including any compaction block) to continue the conversation
messages.Add(new BetaAssistantMessageParam
{
    Content = response.Content.Select(block => new BetaContentBlockParam(block.Json)).ToList()
});
Console.WriteLine(response);client := anthropic.NewClient()
messages := []anthropic.BetaMessageParam{
	anthropic.NewBetaUserMessage(anthropic.NewBetaTextBlock("Help me build a website")),
}
response, err := client.Beta.Messages.New(context.TODO(), anthropic.BetaMessageNewParams{
	Model:     anthropic.ModelClaudeOpus5_5,
	MaxTokens: 16000,
	Messages:  messages,
	ContextManagement: anthropic.BetaContextManagementConfigParam{
		Edits: []anthropic.BetaContextManagementConfigEditUnionParam{
			{OfCompact20260112: &anthropic.BetaCompact20260112EditParam{}},
		},
	},
	Betas: []anthropic.AnthropicBeta{"compact-2026-01-12"},
})
if err != nil {
	log.Fatal(err)
}
// Append the response (including any compaction block) to continue the conversation
messages = append(messages, response.ToParam())
fmt.Println(response)import com.anthropic.models.beta.messages.BetaContextManagementConfig;
import com.anthropic.models.beta.messages.BetaCompact20260112Edit;
void main() {
    AnthropicClient client = AnthropicOkHttpClient.fromEnv();
    MessageCreateParams params = MessageCreateParams.builder()
        .addBeta("compact-2026-01-12")
        .model(Model.CLAUDE_OPUS_5_5)
        .maxTokens(16000L)
        .addUserMessage("Help me build a website")
        .contextManagement(BetaContextManagementConfig.builder()
            .addEdit(BetaCompact20260112Edit.builder().build())
            .build())
        .build();
    BetaMessage response = client.beta().messages().create(params);
    // To continue the conversation, add response.toParam() (including any
    // compaction block) to the next request's messages
    System.out.println(response);
}$client = new Client();
$messages = [
    ['role' => 'user', 'content' => 'Help me build a website']
];
$response = $client->beta->messages->create(
    maxTokens: 16000,
    messages: $messages,
    model: Model::CLAUDE_OPUS_5_5,
    betas: ['compact-2026-01-12'],
    contextManagement: [
        'edits' => [
            ['type' => 'compact_20260112']
        ]
    ]
);
// Append the response (including any compaction block) to continue the conversation
$messages[] = ['role' => 'assistant', 'content' => $response->content];
echo json_encode($response, JSON_PRETTY_PRINT), PHP_EOL;client = Anthropic::Client.new
messages = [
  { role: "user", content: "Help me build a website" }
]
response = client.beta.messages.create(
  betas: ["compact-2026-01-12"],
  model: Anthropic::Model::CLAUDE_OPUS_5_5,
  max_tokens: 16000,
  messages: messages,
  context_management: {
    edits: [{ type: "compact_20260112" }]
  }
)
# Append the response (including any compaction block) to continue the conversation
messages << { role: "assistant", content: response.content }
puts responselet client = anthropic::Client::from_env()?;
let edit = BetaCompact20260112Edit::new();
let question = BetaMessageParam::user("Help me build a website");
let params = MessageCreateParams::new(Model::ClaudeOpus5_5, [question], 16_000)
    .add_beta(AnthropicBeta::Compact2026_01_12)
    .context_management(BetaContextManagementConfig::new().add_edit(edit));
let response = client.beta().messages().create(¶ms).await?;
// Append the response (including any compaction block) to continue the conversation
let params = params.add_message(response);
The request’s max_tokensmaxTokensMaxTokens also caps the summary. If the limit is too low, the summary can be cut off or missing, and the API returns no error.
Parameters
Trigger configuration
Configure when compaction triggers using the trigger parameter:
curl https://api.anthropic.com/v1/messages \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: compact-2026-01-12" \
  -H "content-type: application/json" \
  -d '{
    "model": "claude-opus-5-5",
    "max_tokens": 16000,
    "messages": [
      {
        "role": "user",
        "content": "Help me build a website"
      }
    ],
    "context_management": {
      "edits": [
        {
          "type": "compact_20260112",
          "trigger": {
            "type": "input_tokens",
            "value": 150000
          }
        }
      ]
    }
  }'ant beta:messages create --beta compact-2026-01-12 <<'YAML'
model: claude-opus-5-5
max_tokens: 16000
messages:
  - role: user
    content: Help me build a website
context_management:
  edits:
    - type: compact_20260112
      trigger:
        type: input_tokens
        value: 150000
YAMLclient = anthropic.Anthropic()
messages = [{"role": "user", "content": "Help me build a website"}]
response = client.beta.messages.create(
    betas=["compact-2026-01-12"],
    model="claude-opus-5-5",
    max_tokens=16000,
    messages=messages,
    context_management={
        "edits": [
            {
                "type": "compact_20260112",
                "trigger": {"type": "input_tokens", "value": 150000},
            }
        ]
    },
)const client = new Anthropic();
const messages: Anthropic.Beta.Messages.BetaMessageParam[] = [
  { role: "user", content: "Help me build a website" }
];
const response = await client.beta.messages.create({
  betas: ["compact-2026-01-12"],
  model: "claude-opus-5-5",
  max_tokens: 16000,
  messages,
  context_management: {
    edits: [
      {
        type: "compact_20260112",
        trigger: {
          type: "input_tokens",
          value: 150000
        }
      }
    ]
  }
});AnthropicClient client = new();
List<BetaMessageParam> messages = [new BetaUserMessageParam { Content = "Help me build a website" }];
var parameters = new MessageCreateParams
{
    Model = Model.ClaudeOpus5_5,
    MaxTokens = 16000,
    Betas = ["compact-2026-01-12"],
    Messages = messages,
    ContextManagement = new BetaContextManagementConfig
    {
        Edits = [new BetaCompact20260112Edit
        {
            Trigger = new BetaInputTokensTrigger(150000)
        }]
    }
};
var message = await client.Beta.Messages.Create(parameters);
Console.WriteLine(message);client := anthropic.NewClient()
messages := []anthropic.BetaMessageParam{anthropic.NewBetaUserMessage(anthropic.NewBetaTextBlock("Help me build a website"))}
response, err := client.Beta.Messages.New(context.TODO(), anthropic.BetaMessageNewParams{
	Model:     anthropic.ModelClaudeOpus5_5,
	MaxTokens: 16000,
	Messages:  messages,
	ContextManagement: anthropic.BetaContextManagementConfigParam{
		Edits: []anthropic.BetaContextManagementConfigEditUnionParam{
			{OfCompact20260112: &anthropic.BetaCompact20260112EditParam{
				Trigger: anthropic.BetaInputTokensTriggerParam{Value: 150000},
			}},
		},
	},
	Betas: []anthropic.AnthropicBeta{"compact-2026-01-12"},
})
if err != nil {
	log.Fatal(err)
}
fmt.Println(response)import com.anthropic.models.beta.messages.BetaContextManagementConfig;
import com.anthropic.models.beta.messages.BetaCompact20260112Edit;
import com.anthropic.models.beta.messages.BetaInputTokensTrigger;
void main() {
    AnthropicClient client = AnthropicOkHttpClient.fromEnv();
    MessageCreateParams params = MessageCreateParams.builder()
        .model(Model.CLAUDE_OPUS_5_5)
        .maxTokens(16000L)
        .addBeta("compact-2026-01-12")
        .addUserMessage("Help me build a website")
        .contextManagement(BetaContextManagementConfig.builder()
            .addEdit(BetaCompact20260112Edit.builder()
                .trigger(BetaInputTokensTrigger.builder()
                    .value(150000L)
                    .build())
                .build())
            .build())
        .build();
    BetaMessage response = client.beta().messages().create(params);
    System.out.println(response);
}$client = new Client();
$messages = [['role' => 'user', 'content' => 'Help me build a website']];
$message = $client->beta->messages->create(
    maxTokens: 16000,
    messages: $messages,
    model: Model::CLAUDE_OPUS_5_5,
    betas: ['compact-2026-01-12'],
    contextManagement: [
        'edits' => [
            [
                'type' => 'compact_20260112',
                'trigger' => [
                    'type' => 'input_tokens',
                    'value' => 150000
                ]
            ]
        ]
    ]
);
echo $message;client = Anthropic::Client.new
messages = [{ role: "user", content: "Help me build a website" }]
response = client.beta.messages.create(
  betas: ["compact-2026-01-12"],
  model: Anthropic::Model::CLAUDE_OPUS_5_5,
  max_tokens: 16000,
  messages: messages,
  context_management: {
    edits: [
      {
        type: "compact_20260112",
        trigger: {
          type: "input_tokens",
          value: 150000
        }
      }
    ]
  }
)
puts responselet client = anthropic::Client::from_env()?;
let edit = BetaCompact20260112Edit::new().trigger(BetaInputTokensTrigger::new(150_000));
let question = BetaMessageParam::user("Help me build a website");
let params = MessageCreateParams::new(Model::ClaudeOpus5_5, [question], 16_000)
    .add_beta(AnthropicBeta::Compact2026_01_12)
    .context_management(BetaContextManagementConfig::new().add_edit(edit));
let response = client.beta().messages().create(params).await?;
Custom summarization instructions
The default summarization prompt varies by model. Each default instructs Claude to write a summary inside <summary></summary> tags with the information needed to continue the task in a future context window. For example, this is one of the default prompts:
You have written a partial transcript for the initial task above. Please write a summary of the transcript. The purpose of this summary is to provide continuity so you can continue to make progress towards solving the task in a future context, where the raw history above may not be accessible and will be replaced with this summary. Write down anything that would be helpful, including the state, next steps, learnings etc. You must wrap your summary in a <summary></summary> block.
To use your own prompt, set instructionsInstructions. It replaces the default prompt completely:
curl https://api.anthropic.com/v1/messages \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: compact-2026-01-12" \
  -H "content-type: application/json" \
  -d '{
    "model": "claude-opus-5-5",
    "max_tokens": 16000,
    "messages": [
      {
        "role": "user",
        "content": "Help me build a website"
      }
    ],
    "context_management": {
      "edits": [
        {
          "type": "compact_20260112",
          "instructions": "Focus on preserving code snippets, variable names, and technical decisions."
        }
      ]
    }
  }'ant beta:messages create --beta compact-2026-01-12 <<'YAML'
model: claude-opus-5-5
max_tokens: 16000
messages:
  - role: user
    content: Help me build a website
context_management:
  edits:
    - type: compact_20260112
      instructions: >-
        Focus on preserving code snippets, variable names, and
        technical decisions.
YAMLclient = anthropic.Anthropic()
messages = [{"role": "user", "content": "Help me build a website"}]
response = client.beta.messages.create(
    betas=["compact-2026-01-12"],
    model="claude-opus-5-5",
    max_tokens=16000,
    messages=messages,
    context_management={
        "edits": [
            {
                "type": "compact_20260112",
                "instructions": "Focus on preserving code snippets, variable names, and technical decisions.",
            }
        ]
    },
)const client = new Anthropic();
const messages: Anthropic.Beta.Messages.BetaMessageParam[] = [
  { role: "user", content: "Help me build a website" }
];
const response = await client.beta.messages.create({
  betas: ["compact-2026-01-12"],
  model: "claude-opus-5-5",
  max_tokens: 16000,
  messages,
  context_management: {
    edits: [
      {
        type: "compact_20260112",
        instructions:
          "Focus on preserving code snippets, variable names, and technical decisions."
      }
    ]
  }
});AnthropicClient client = new();
var parameters = new MessageCreateParams
{
    Betas = ["compact-2026-01-12"],
    Model = Model.ClaudeOpus5_5,
    MaxTokens = 16000,
    Messages =
    [
        new BetaUserMessageParam { Content = "Help me build a Python web scraper" },
        new BetaAssistantMessageParam { Content = "I'll help you build a web scraper..." },
        new BetaUserMessageParam { Content = "Add support for JavaScript-rendered pages" }
    ],
    ContextManagement = new BetaContextManagementConfig
    {
        Edits = [new BetaCompact20260112Edit
        {
            Instructions = "Focus on preserving code snippets, variable names, and technical decisions."
        }]
    }
};
var message = await client.Beta.Messages.Create(parameters);
Console.WriteLine(message);client := anthropic.NewClient()
response, err := client.Beta.Messages.New(context.TODO(), anthropic.BetaMessageNewParams{
	Model:     anthropic.ModelClaudeOpus5_5,
	MaxTokens: 16000,
	Messages: []anthropic.BetaMessageParam{
		anthropic.NewBetaUserMessage(anthropic.NewBetaTextBlock("Help me build a Python web scraper")),
		{OfAssistant: &anthropic.BetaAssistantMessageParam{Content: []anthropic.BetaContentBlockParamUnion{anthropic.NewBetaTextBlock("I'll help you build a web scraper...")}}},
		anthropic.NewBetaUserMessage(anthropic.NewBetaTextBlock("Add support for JavaScript-rendered pages")),
	},
	ContextManagement: anthropic.BetaContextManagementConfigParam{
		Edits: []anthropic.BetaContextManagementConfigEditUnionParam{
			{OfCompact20260112: &anthropic.BetaCompact20260112EditParam{
				Instructions: anthropic.String("Focus on preserving code snippets, variable names, and technical decisions."),
			}},
		},
	},
	Betas: []anthropic.AnthropicBeta{"compact-2026-01-12"},
})
if err != nil {
	log.Fatal(err)
}
fmt.Println(response)import com.anthropic.models.beta.messages.BetaContextManagementConfig;
import com.anthropic.models.beta.messages.BetaCompact20260112Edit;
void main() {
    AnthropicClient client = AnthropicOkHttpClient.fromEnv();
    MessageCreateParams params = MessageCreateParams.builder()
        .addBeta("compact-2026-01-12")
        .model(Model.CLAUDE_OPUS_5_5)
        .maxTokens(16000L)
        .addUserMessage("Help me build a Python web scraper")
        .addAssistantMessage("I'll help you build a web scraper...")
        .addUserMessage("Add support for JavaScript-rendered pages")
        .contextManagement(BetaContextManagementConfig.builder()
            .addEdit(BetaCompact20260112Edit.builder()
                .instructions("Focus on preserving code snippets, variable names, and technical decisions.")
                .build())
            .build())
        .build();
    BetaMessage response = client.beta().messages().create(params);
    System.out.println(response);
}$client = new Client();
$response = $client->beta->messages->create(
    maxTokens: 16000,
    messages: [
        ['role' => 'user', 'content' => 'Help me build a Python web scraper'],
        ['role' => 'assistant', 'content' => "I'll help you build a web scraper..."],
        ['role' => 'user', 'content' => 'Add support for JavaScript-rendered pages']
    ],
    model: Model::CLAUDE_OPUS_5_5,
    betas: ['compact-2026-01-12'],
    contextManagement: [
        'edits' => [
            [
                'type' => 'compact_20260112',
                'instructions' => 'Focus on preserving code snippets, variable names, and technical decisions.'
            ]
        ]
    ]
);
echo json_encode($response, JSON_PRETTY_PRINT), PHP_EOL;client = Anthropic::Client.new
response = client.beta.messages.create(
  betas: ["compact-2026-01-12"],
  model: Anthropic::Model::CLAUDE_OPUS_5_5,
  max_tokens: 16000,
  messages: [
    { role: "user", content: "Help me build a Python web scraper" },
    { role: "assistant", content: "I'll help you build a web scraper..." },
    { role: "user", content: "Add support for JavaScript-rendered pages" }
  ],
  context_management: {
    edits: [
      {
        type: "compact_20260112",
        instructions:
          "Focus on preserving code snippets, variable names, and technical decisions."
      }
    ]
  }
)
puts responselet client = anthropic::Client::from_env()?;
let edit = BetaCompact20260112Edit::new().instructions(
    "Focus on preserving code snippets, variable names, and technical decisions.",
);
let question = BetaMessageParam::user("Help me build a website");
let params = MessageCreateParams::new(Model::ClaudeOpus5_5, [question], 16_000)
    .add_beta(AnthropicBeta::Compact2026_01_12)
    .context_management(BetaContextManagementConfig::new().add_edit(edit));
let response = client.beta().messages().create(params).await?;
With custom instructionsInstructions, the following models summarize from the visible conversation alone, so details found only in earlier thinking blocks don’t reach the summary:
- Claude Fable 5.2 and Claude Fable 5.1
- Claude Mythos 5.2 and Claude Mythos 5.1
- Claude Opus 5.5
- Claude Sonnet 5.5
- Claude Haiku 5.5
If the summary needs those details, keep the default prompt.
Pausing after compaction
Use pause_after_compaction to pause the API after generating the compaction summary. This allows you to add additional content blocks (such as preserving recent messages or specific instruction-oriented messages) before the API continues with the response.
When enabled, the API returns a message with the compaction stop reason after generating the compaction block:
# pause_after_compaction stops the response right after the compaction
# summary so you can adjust the messages before continuing. Continuing
# needs more logic than a one-off shell command. Single paused request:
curl https://api.anthropic.com/v1/messages \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: compact-2026-01-12" \
  -H "content-type: application/json" \
  -d '{
    "model": "claude-opus-5-5",
    "max_tokens": 16000,
    "messages": [
      {
        "role": "user",
        "content": "Help me build a website"
      }
    ],
    "context_management": {
      "edits": [
        {
          "type": "compact_20260112",
          "pause_after_compaction": true
        }
      ]
    }
  }'# pause_after_compaction stops the response right after the compaction
# summary so you can adjust the messages before continuing. Continuing
# needs more logic than a one-off CLI command. Single paused request:
ant beta:messages create --beta compact-2026-01-12 <<'YAML'
model: claude-opus-5-5
max_tokens: 16000
messages:
  - role: user
    content: Help me build a website
context_management:
  edits:
    - type: compact_20260112
      pause_after_compaction: true
YAMLclient = anthropic.Anthropic()
messages = [{"role": "user", "content": "Help me build a website"}]
response = client.beta.messages.create(
    betas=["compact-2026-01-12"],
    model="claude-opus-5-5",
    max_tokens=16000,
    messages=messages,
    context_management={
        "edits": [{"type": "compact_20260112", "pause_after_compaction": True}]
    },
)
# Check if compaction triggered a pause
if response.stop_reason == "compaction":
    # Response contains only the compaction block
    messages.append({"role": "assistant", "content": response.content})
    # Continue the request
    response = client.beta.messages.create(
        betas=["compact-2026-01-12"],
        model="claude-opus-5-5",
        max_tokens=16000,
        messages=messages,
        context_management={"edits": [{"type": "compact_20260112"}]},
    )const client = new Anthropic();
const messages: Anthropic.Beta.Messages.BetaMessageParam[] = [
  { role: "user", content: "Help me build a website" }
];
let response = await client.beta.messages.create({
  betas: ["compact-2026-01-12"],
  model: "claude-opus-5-5",
  max_tokens: 16000,
  messages,
  context_management: {
    edits: [
      {
        type: "compact_20260112",
        pause_after_compaction: true
      }
    ]
  }
});
// Check if compaction triggered a pause
if (response.stop_reason === "compaction") {
  // Response contains only the compaction block
  messages.push({
    role: "assistant",
    content: response.content
  });
  // Continue the request
  response = await client.beta.messages.create({
    betas: ["compact-2026-01-12"],
    model: "claude-opus-5-5",
    max_tokens: 16000,
    messages,
    context_management: {
      edits: [{ type: "compact_20260112" }]
    }
  });
}var client = new AnthropicClient();
var messages = new List<BetaMessageParam>
{
    new BetaUserMessageParam { Content = "Help me build a website" }
};
var parameters = new MessageCreateParams
{
    Model = Model.ClaudeOpus5_5,
    MaxTokens = 16000,
    Betas = ["compact-2026-01-12"],
    Messages = messages,
    ContextManagement = new BetaContextManagementConfig
    {
        Edits = [new BetaCompact20260112Edit
        {
            PauseAfterCompaction = true
        }]
    }
};
var response = await client.Beta.Messages.Create(parameters);
if (response.StopReason == BetaStopReason.Compaction)
{
    messages.Add(new BetaAssistantMessageParam
    {
        Content = response.Content.Select(block => new BetaContentBlockParam(block.Json)).ToList()
    });
    parameters = new()
    {
        Model = Model.ClaudeOpus5_5,
        MaxTokens = 16000,
        Betas = ["compact-2026-01-12"],
        Messages = messages,
        ContextManagement = new BetaContextManagementConfig
        {
            Edits = [new BetaCompact20260112Edit()]
        }
    };
    response = await client.Beta.Messages.Create(parameters);
}
Console.WriteLine(response);client := anthropic.NewClient()
messages := []anthropic.BetaMessageParam{anthropic.NewBetaUserMessage(anthropic.NewBetaTextBlock("Help me build a website"))}
compactEdit := anthropic.BetaContextManagementConfigParam{
	Edits: []anthropic.BetaContextManagementConfigEditUnionParam{
		{OfCompact20260112: &anthropic.BetaCompact20260112EditParam{
			PauseAfterCompaction: anthropic.Bool(true),
		}},
	},
}
response, err := client.Beta.Messages.New(context.TODO(), anthropic.BetaMessageNewParams{
	Model:             anthropic.ModelClaudeOpus5_5,
	MaxTokens:         16000,
	Messages:          messages,
	ContextManagement: compactEdit,
	Betas:             []anthropic.AnthropicBeta{"compact-2026-01-12"},
})
if err != nil {
	log.Fatal(err)
}
if response.StopReason == "compaction" {
	messages = append(messages, response.ToParam())
	response, err = client.Beta.Messages.New(context.TODO(), anthropic.BetaMessageNewParams{
		Model:     anthropic.ModelClaudeOpus5_5,
		MaxTokens: 16000,
		Messages:  messages,
		ContextManagement: anthropic.BetaContextManagementConfigParam{
			Edits: []anthropic.BetaContextManagementConfigEditUnionParam{
				{OfCompact20260112: &anthropic.BetaCompact20260112EditParam{}},
			},
		},
		Betas: []anthropic.AnthropicBeta{"compact-2026-01-12"},
	})
	if err != nil {
		log.Fatal(err)
	}
}
fmt.Println(response)import com.anthropic.models.beta.messages.BetaContextManagementConfig;
import com.anthropic.models.beta.messages.BetaCompact20260112Edit;
import com.anthropic.models.beta.messages.BetaStopReason;
void main() {
    AnthropicClient client = AnthropicOkHttpClient.fromEnv();
    MessageCreateParams params = MessageCreateParams.builder()
        .model(Model.CLAUDE_OPUS_5_5)
        .maxTokens(16000L)
        .addBeta("compact-2026-01-12")
        .addUserMessage("Help me build a website")
        .contextManagement(BetaContextManagementConfig.builder()
            .addEdit(BetaCompact20260112Edit.builder()
                .pauseAfterCompaction(true)
                .build())
            .build())
        .build();
    BetaMessage response = client.beta().messages().create(params);
    // Check if compaction triggered a pause
    if (response.stopReason().isPresent()
            && response.stopReason().get().equals(BetaStopReason.COMPACTION)) {
        // Append the compaction block and continue the request
        // by building a new request with the compacted context
        MessageCreateParams continueParams = MessageCreateParams.builder()
            .model(Model.CLAUDE_OPUS_5_5)
            .maxTokens(16000L)
            .addBeta("compact-2026-01-12")
            .addUserMessage("Help me build a website")
            .addMessage(response)
            .contextManagement(BetaContextManagementConfig.builder()
                .addEdit(BetaCompact20260112Edit.builder().build())
                .build())
            .build();
        response = client.beta().messages().create(continueParams);
    }
    System.out.println(response);
}$client = new Client();
$messages = [['role' => 'user', 'content' => 'Help me build a website']];
$response = $client->beta->messages->create(
    maxTokens: 16000,
    messages: $messages,
    model: Model::CLAUDE_OPUS_5_5,
    betas: ['compact-2026-01-12'],
    contextManagement: [
        'edits' => [
            [
                'type' => 'compact_20260112',
                'pause_after_compaction' => true
            ]
        ]
    ]
);
if ($response->stopReason === 'compaction') {
    $messages[] = [
        'role' => 'assistant',
        'content' => $response->content
    ];
    $response = $client->beta->messages->create(
        maxTokens: 16000,
        messages: $messages,
        model: Model::CLAUDE_OPUS_5_5,
        betas: ['compact-2026-01-12'],
        contextManagement: [
            'edits' => [
                ['type' => 'compact_20260112']
            ]
        ]
    );
}
echo $response;client = Anthropic::Client.new
messages = [{ role: "user", content: "Help me build a website" }]
response = client.beta.messages.create(
  betas: ["compact-2026-01-12"],
  model: Anthropic::Model::CLAUDE_OPUS_5_5,
  max_tokens: 16000,
  messages: messages,
  context_management: {
    edits: [
      {
        type: "compact_20260112",
        pause_after_compaction: true
      }
    ]
  }
)
if response.stop_reason == :compaction
  messages << { role: "assistant", content: response.content }
  response = client.beta.messages.create(
    betas: ["compact-2026-01-12"],
    model: Anthropic::Model::CLAUDE_OPUS_5_5,
    max_tokens: 16000,
    messages: messages,
    context_management: {
      edits: [{ type: "compact_20260112" }]
    }
  )
end
puts responselet client = anthropic::Client::from_env()?;
let edit = BetaCompact20260112Edit::new().pause_after_compaction(true);
let question = BetaMessageParam::user("Help me build a website");
let params = MessageCreateParams::new(Model::ClaudeOpus5_5, [question], 16_000)
    .add_beta(AnthropicBeta::Compact2026_01_12)
    .context_management(BetaContextManagementConfig::new().add_edit(edit));
let mut response = client.beta().messages().create(¶ms).await?;
// Check if compaction triggered a pause
if response.stop_reason == Some(BetaStopReason::Compaction) {
    // Response contains only the compaction block
    let params = params.add_message(response);
    // Continue the request
    let edit = BetaCompact20260112Edit::new();
    let params = params.context_management(BetaContextManagementConfig::new().add_edit(edit));
    response = client.beta().messages().create(params).await?;
}
The API pauses even if it writes no summary. The compaction block’s contentContent is then nullNonenilOptional.empty()"", so keep the original messages when you continue.
The same applies if safeguards block the summary. In that case, the stop reason is refusal, and stop_detailsstopDetailsStopDetails gives the policy category, if there is one. This example tests only for the compaction stop reason, so it misses a refusal. To catch every pause, look for the compaction block, as the example in Keeping recent turns does.
Enforcing a total token budget
When a model works on long tasks with many tool-use iterations, total token consumption can grow significantly. You can combine pause_after_compaction with a compaction counter to estimate cumulative usage and gracefully conclude the task once a budget is reached.
The request combines the trigger from Trigger configuration with pause_after_compaction from Pausing after compaction.
This workflow needs more logic than a single shell command. Use the Anthropic SDK to run it.
client = anthropic.Anthropic()
messages = [{"role": "user", "content": "Help me build a website"}]
TRIGGER_THRESHOLD = 100_000
TOTAL_TOKEN_BUDGET = 3_000_000
n_compactions = 0
response = client.beta.messages.create(
    betas=["compact-2026-01-12"],
    model="claude-opus-5-5",
    max_tokens=16000,
    messages=messages,
    context_management={
        "edits": [
            {
                "type": "compact_20260112",
                "trigger": {"type": "input_tokens", "value": TRIGGER_THRESHOLD},
                "pause_after_compaction": True,
            }
        ]
    },
)
if response.stop_reason == "compaction":
    n_compactions += 1
    messages.append({"role": "assistant", "content": response.content})
    # Estimate total tokens consumed; prompt wrap-up if over budget
    if n_compactions * TRIGGER_THRESHOLD >= TOTAL_TOKEN_BUDGET:
        messages.append(
            {
                "role": "user",
                "content": "Please wrap up your current work and summarize the final state.",
            }
        )const client = new Anthropic();
const messages: Anthropic.Beta.Messages.BetaMessageParam[] = [
  { role: "user", content: "Help me build a website" }
];
const TRIGGER_THRESHOLD = 100_000;
const TOTAL_TOKEN_BUDGET = 3_000_000;
let compactionCount = 0;
const response = await client.beta.messages.create({
  betas: ["compact-2026-01-12"],
  model: "claude-opus-5-5",
  max_tokens: 16000,
  messages,
  context_management: {
    edits: [
      {
        type: "compact_20260112",
        trigger: { type: "input_tokens", value: TRIGGER_THRESHOLD },
        pause_after_compaction: true
      }
    ]
  }
});
if (response.stop_reason === "compaction") {
  compactionCount += 1;
  messages.push({ role: "assistant", content: response.content });
  // Estimate total tokens consumed; prompt wrap-up if over budget
  if (compactionCount * TRIGGER_THRESHOLD >= TOTAL_TOKEN_BUDGET) {
    messages.push({
      role: "user",
      content: "Please wrap up your current work and summarize the final state."
    });
  }
}AnthropicClient client = new();
List<BetaMessageParam> messages = [new BetaUserMessageParam { Content = "Help me build a website" }];
const int TriggerThreshold = 100_000;
const int TotalTokenBudget = 3_000_000;
int compactionCount = 0;
var response = await client.Beta.Messages.Create(new()
{
    Betas = ["compact-2026-01-12"],
    Model = Model.ClaudeOpus5_5,
    MaxTokens = 16000,
    Messages = messages,
    ContextManagement = new BetaContextManagementConfig
    {
        Edits = [new BetaCompact20260112Edit
        {
            Trigger = new BetaInputTokensTrigger(TriggerThreshold),
            PauseAfterCompaction = true
        }]
    }
});
if (response.StopReason == BetaStopReason.Compaction)
{
    compactionCount += 1;
    messages.Add(new BetaAssistantMessageParam
    {
        Content = response.Content.Select(block => new BetaContentBlockParam(block.Json)).ToList()
    });
    // Estimate total tokens consumed; prompt wrap-up if over budget
    if (compactionCount * TriggerThreshold >= TotalTokenBudget)
    {
        messages.Add(new BetaUserMessageParam
        {
            Content = "Please wrap up your current work and summarize the final state."
        });
    }
}
Console.WriteLine(response);client := anthropic.NewClient()
messages := []anthropic.BetaMessageParam{anthropic.NewBetaUserMessage(anthropic.NewBetaTextBlock("Help me build a website"))}
const triggerThreshold = 100_000
const totalTokenBudget = 3_000_000
compactionCount := 0
response, err := client.Beta.Messages.New(context.TODO(), anthropic.BetaMessageNewParams{
	Model:     anthropic.ModelClaudeOpus5_5,
	MaxTokens: 16000,
	Messages:  messages,
	ContextManagement: anthropic.BetaContextManagementConfigParam{
		Edits: []anthropic.BetaContextManagementConfigEditUnionParam{
			{OfCompact20260112: &anthropic.BetaCompact20260112EditParam{
				Trigger:              anthropic.BetaInputTokensTriggerParam{Value: triggerThreshold},
				PauseAfterCompaction: anthropic.Bool(true),
			}},
		},
	},
	Betas: []anthropic.AnthropicBeta{"compact-2026-01-12"},
})
if err != nil {
	log.Fatal(err)
}
if response.StopReason == "compaction" {
	compactionCount++
	messages = append(messages, response.ToParam())
	// Estimate total tokens consumed; prompt wrap-up if over budget
	if compactionCount*triggerThreshold >= totalTokenBudget {
		messages = append(messages, anthropic.NewBetaUserMessage(anthropic.NewBetaTextBlock("Please wrap up your current work and summarize the final state.")))
	}
}
fmt.Println(response)import com.anthropic.models.beta.messages.BetaContextManagementConfig;
import com.anthropic.models.beta.messages.BetaCompact20260112Edit;
import com.anthropic.models.beta.messages.BetaInputTokensTrigger;
import com.anthropic.models.beta.messages.BetaStopReason;
void main() {
    AnthropicClient client = AnthropicOkHttpClient.fromEnv();
    long triggerThreshold = 100_000;
    long totalTokenBudget = 3_000_000;
    int compactionCount = 0;
    List<BetaMessageParam> messages = new ArrayList<>();
    messages.add(BetaMessageParam.ofUser("Help me build a website"));
    MessageCreateParams params = MessageCreateParams.builder()
        .addBeta("compact-2026-01-12")
        .model(Model.CLAUDE_OPUS_5_5)
        .maxTokens(16000L)
        .messages(messages)
        .contextManagement(BetaContextManagementConfig.builder()
            .addEdit(BetaCompact20260112Edit.builder()
                .trigger(BetaInputTokensTrigger.builder()
                    .value(triggerThreshold)
                    .build())
                .pauseAfterCompaction(true)
                .build())
            .build())
        .build();
    BetaMessage response = client.beta().messages().create(params);
    if (response.stopReason().isPresent()
            && response.stopReason().get().equals(BetaStopReason.COMPACTION)) {
        compactionCount += 1;
        messages.add(response.toParam());
        // Estimate total tokens consumed; prompt wrap-up if over budget
        if (compactionCount * triggerThreshold >= totalTokenBudget) {
            messages.add(BetaMessageParam.ofUser(
                "Please wrap up your current work and summarize the final state."));
        }
    }
    System.out.println(response);
}$client = new Client();
$triggerThreshold = 100_000;
$totalTokenBudget = 3_000_000;
$compactionCount = 0;
$messages = [['role' => 'user', 'content' => 'Help me build a website']];
$response = $client->beta->messages->create(
    maxTokens: 16000,
    messages: $messages,
    model: Model::CLAUDE_OPUS_5_5,
    betas: ['compact-2026-01-12'],
    contextManagement: [
        'edits' => [
            [
                'type' => 'compact_20260112',
                'trigger' => ['type' => 'input_tokens', 'value' => $triggerThreshold],
                'pause_after_compaction' => true
            ]
        ]
    ]
);
if ($response->stopReason === 'compaction') {
    $compactionCount += 1;
    $messages[] = ['role' => 'assistant', 'content' => $response->content];
    // Estimate total tokens consumed; prompt wrap-up if over budget
    if ($compactionCount * $triggerThreshold >= $totalTokenBudget) {
        $messages[] = [
            'role' => 'user',
            'content' => 'Please wrap up your current work and summarize the final state.'
        ];
    }
}client = Anthropic::Client.new
messages = [{ role: "user", content: "Help me build a website" }]
TRIGGER_THRESHOLD = 100_000
TOTAL_TOKEN_BUDGET = 3_000_000
compaction_count = 0
response = client.beta.messages.create(
  betas: ["compact-2026-01-12"],
  model: Anthropic::Model::CLAUDE_OPUS_5_5,
  max_tokens: 16000,
  messages: messages,
  context_management: {
    edits: [
      {
        type: "compact_20260112",
        trigger: { type: "input_tokens", value: TRIGGER_THRESHOLD },
        pause_after_compaction: true
      }
    ]
  }
)
if response.stop_reason == :compaction
  compaction_count += 1
  messages << { role: "assistant", content: response.content }
  # Estimate total tokens consumed; prompt wrap-up if over budget
  if compaction_count * TRIGGER_THRESHOLD >= TOTAL_TOKEN_BUDGET
    messages << {
      role: "user",
      content: "Please wrap up your current work and summarize the final state."
    }
  end
endlet client = anthropic::Client::from_env()?;
const TRIGGER_THRESHOLD: i64 = 100_000;
const TOTAL_TOKEN_BUDGET: i64 = 3_000_000;
let mut compactions = 0;
let edit = BetaCompact20260112Edit::new()
    .trigger(BetaInputTokensTrigger::new(TRIGGER_THRESHOLD))
    .pause_after_compaction(true);
let question = BetaMessageParam::user("Help me build a website");
let mut params = MessageCreateParams::new(Model::ClaudeOpus5_5, [question], 16_000)
    .add_beta(AnthropicBeta::Compact2026_01_12)
    .context_management(BetaContextManagementConfig::new().add_edit(edit));
let response = client.beta().messages().create(¶ms).await?;
if response.stop_reason == Some(BetaStopReason::Compaction) {
    compactions += 1;
    params = params.add_message(response);
    // Estimate total tokens consumed; prompt wrap-up if over budget
    if compactions * TRIGGER_THRESHOLD >= TOTAL_TOKEN_BUDGET {
        params = params.add_message(BetaMessageParam::user(
            "Please wrap up your current work and summarize the final state.",
        ));
    }
}
Working with compaction blocks
When compaction is triggered, the API returns a compaction block at the start of the assistant response.
A long-running conversation might result in multiple compactions. The last compaction block reflects the final state of the prompt, replacing content prior to it with the generated summary.
{
  "content": [
    {
      "type": "compaction",
      "content": "Summary of the conversation: The user requested help building a web scraper..."
    },
    {
      "type": "text",
      "text": "Based on our conversation so far..."
    }
  ]
}
Passing compaction blocks back
You must pass the compaction block back to the API on subsequent requests to continue the conversation with the shortened prompt. The simplest approach is to append the entire response content to your messages:
This workflow needs more logic than a single shell command. Use the Anthropic SDK to run it.
client = anthropic.Anthropic()
messages = [{"role": "user", "content": "Help me build a website"}]
response = client.beta.messages.create(
    betas=["compact-2026-01-12"],
    model="claude-opus-5-5",
    max_tokens=16000,
    messages=messages,
    context_management={"edits": [{"type": "compact_20260112"}]},
)
# After receiving a response with a compaction block
messages.append({"role": "assistant", "content": response.content})
# Continue the conversation
messages.append({"role": "user", "content": "Now add error handling"})
response = client.beta.messages.create(
    betas=["compact-2026-01-12"],
    model="claude-opus-5-5",
    max_tokens=16000,
    messages=messages,
    context_management={"edits": [{"type": "compact_20260112"}]},
)
In Python, use client.beta.messages, as the samples on this page do. If you call client.messages and serialize blocks yourself, a plain model_dump() adds text: null and citations: null to the compaction block. The API then rejects the request with a 400 error (Extra inputs are not permitted). Use to_dict() or model_dump(exclude_none=True) instead.
const client = new Anthropic();
const messages: Anthropic.Beta.Messages.BetaMessageParam[] = [
  { role: "user", content: "Help me build a website" }
];
const response = await client.beta.messages.create({
  betas: ["compact-2026-01-12"],
  model: "claude-opus-5-5",
  max_tokens: 16000,
  messages,
  context_management: {
    edits: [{ type: "compact_20260112" }]
  }
});
// After receiving a response with a compaction block
messages.push({
  role: "assistant",
  content: response.content
});
// Continue the conversation
messages.push({ role: "user", content: "Now add error handling" });
const nextResponse = await client.beta.messages.create({
  betas: ["compact-2026-01-12"],
  model: "claude-opus-5-5",
  max_tokens: 16000,
  messages,
  context_management: {
    edits: [{ type: "compact_20260112" }]
  }
});AnthropicClient client = new();
var messages = new List<BetaMessageParam>
{
    new BetaUserMessageParam { Content = "Help me build a web scraper" }
};
var response = await client.Beta.Messages.Create(new()
{
    Betas = ["compact-2026-01-12"],
    Model = Model.ClaudeOpus5_5,
    MaxTokens = 16000,
    Messages = messages,
    ContextManagement = new BetaContextManagementConfig
    {
        Edits = [new BetaCompact20260112Edit()]
    }
});
messages.Add(new BetaAssistantMessageParam
{
    Content = response.Content.Select(block => new BetaContentBlockParam(block.Json)).ToList()
});
messages.Add(new BetaUserMessageParam { Content = "Now add error handling" });
var nextResponse = await client.Beta.Messages.Create(new()
{
    Betas = ["compact-2026-01-12"],
    Model = Model.ClaudeOpus5_5,
    MaxTokens = 16000,
    Messages = messages,
    ContextManagement = new BetaContextManagementConfig
    {
        Edits = [new BetaCompact20260112Edit()]
    }
});
Console.WriteLine(nextResponse);client := anthropic.NewClient()
messages := []anthropic.BetaMessageParam{
	anthropic.NewBetaUserMessage(anthropic.NewBetaTextBlock("Help me build a web scraper")),
}
compactEdit := anthropic.BetaContextManagementConfigParam{
	Edits: []anthropic.BetaContextManagementConfigEditUnionParam{
		{OfCompact20260112: &anthropic.BetaCompact20260112EditParam{}},
	},
}
response, err := client.Beta.Messages.New(context.TODO(), anthropic.BetaMessageNewParams{
	Model:             anthropic.ModelClaudeOpus5_5,
	MaxTokens:         16000,
	Messages:          messages,
	ContextManagement: compactEdit,
	Betas:             []anthropic.AnthropicBeta{"compact-2026-01-12"},
})
if err != nil {
	log.Fatal(err)
}
messages = append(messages, response.ToParam())
messages = append(messages, anthropic.NewBetaUserMessage(anthropic.NewBetaTextBlock("Now add error handling")))
nextResponse, err := client.Beta.Messages.New(context.TODO(), anthropic.BetaMessageNewParams{
	Model:             anthropic.ModelClaudeOpus5_5,
	MaxTokens:         16000,
	Messages:          messages,
	ContextManagement: compactEdit,
	Betas:             []anthropic.AnthropicBeta{"compact-2026-01-12"},
})
if err != nil {
	log.Fatal(err)
}
fmt.Println(nextResponse)import com.anthropic.models.beta.messages.BetaContextManagementConfig;
import com.anthropic.models.beta.messages.BetaCompact20260112Edit;
void main() {
    AnthropicClient client = AnthropicOkHttpClient.fromEnv();
    // First request
    BetaMessage response = client.beta().messages().create(
        MessageCreateParams.builder()
            .addBeta("compact-2026-01-12")
            .model(Model.CLAUDE_OPUS_5_5)
            .maxTokens(16000L)
            .addUserMessage("Help me build a web scraper")
            .contextManagement(BetaContextManagementConfig.builder()
                .addEdit(BetaCompact20260112Edit.builder().build())
                .build())
            .build());
    // After receiving a response with a compaction block, append the full
    // content (including compaction blocks) and continue the conversation
    BetaMessage nextResponse = client.beta().messages().create(
        MessageCreateParams.builder()
            .addBeta("compact-2026-01-12")
            .model(Model.CLAUDE_OPUS_5_5)
            .maxTokens(16000L)
            .addUserMessage("Help me build a web scraper")
            .addMessage(response)
            .addUserMessage("Now add error handling")
            .contextManagement(BetaContextManagementConfig.builder()
                .addEdit(BetaCompact20260112Edit.builder().build())
                .build())
            .build());
    System.out.println(nextResponse);
}$client = new Client();
$messages = [
    ['role' => 'user', 'content' => 'Help me build a web scraper']
];
$response = $client->beta->messages->create(
    maxTokens: 16000,
    messages: $messages,
    model: Model::CLAUDE_OPUS_5_5,
    betas: ['compact-2026-01-12'],
    contextManagement: [
        'edits' => [['type' => 'compact_20260112']]
    ]
);
$messages[] = ['role' => 'assistant', 'content' => $response->content];
$messages[] = ['role' => 'user', 'content' => 'Now add error handling'];
$nextResponse = $client->beta->messages->create(
    maxTokens: 16000,
    messages: $messages,
    model: Model::CLAUDE_OPUS_5_5,
    betas: ['compact-2026-01-12'],
    contextManagement: [
        'edits' => [['type' => 'compact_20260112']]
    ]
);
echo json_encode($nextResponse, JSON_PRETTY_PRINT), PHP_EOL;client = Anthropic::Client.new
messages = [
  { role: "user", content: "Help me build a web scraper" }
]
response = client.beta.messages.create(
  betas: ["compact-2026-01-12"],
  model: Anthropic::Model::CLAUDE_OPUS_5_5,
  max_tokens: 16000,
  messages: messages,
  context_management: {
    edits: [{ type: "compact_20260112" }]
  }
)
messages << { role: "assistant", content: response.content }
messages << { role: "user", content: "Now add error handling" }
next_response = client.beta.messages.create(
  betas: ["compact-2026-01-12"],
  model: Anthropic::Model::CLAUDE_OPUS_5_5,
  max_tokens: 16000,
  messages: messages,
  context_management: {
    edits: [{ type: "compact_20260112" }]
  }
)
puts next_response.contentlet client = anthropic::Client::from_env()?;
let edit = BetaCompact20260112Edit::new();
let question = BetaMessageParam::user("Help me build a website");
let params = MessageCreateParams::new(Model::ClaudeOpus5_5, [question], 16_000)
    .add_beta(AnthropicBeta::Compact2026_01_12)
    .context_management(BetaContextManagementConfig::new().add_edit(edit));
let response = client.beta().messages().create(¶ms).await?;
// After receiving a response with a compaction block
let params = params.add_message(response);
// Continue the conversation
let params = params.add_message(BetaMessageParam::user("Now add error handling"));
let response = client.beta().messages().create(params).await?;
When the API receives a compaction block, all content blocks before it are ignored. You can either:
- Keep the original messages in your list and let the API handle removing the compacted content
- Manually drop the compacted messages and only include the compaction block onward
With async tools, only the first option is always safe because a tool call can still be running at the compaction block. Before you drop messages, see When an async tool call is still running.
If no summary is generated, the block’s content is null and the API ignores the block. Nothing is compacted, so keep the original messages.
Thinking blocks from before a compaction block aren’t carried forward, so the summary is all the model has of that earlier work. If you write your own instructions, tell the model what the summary must retain; see Tell the model what to preserve in compaction summaries.
Streaming
The compaction block streams differently from text blocks. You receive a content_block_start event, followed by a single content_block_delta with the complete summary content (no intermediate streaming), and then a content_block_stop event.
curl https://api.anthropic.com/v1/messages \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: compact-2026-01-12" \
  -H "content-type: application/json" \
  -d '{
    "model": "claude-opus-5-5",
    "max_tokens": 16000,
    "stream": true,
    "messages": [
      {
        "role": "user",
        "content": "Help me build a website"
      }
    ],
    "context_management": {
      "edits": [
        {
          "type": "compact_20260112"
        }
      ]
    }
  }'ant beta:messages create \
  --stream \
  --beta compact-2026-01-12 \
  --format jsonl <<'YAML'
model: claude-opus-5-5
max_tokens: 16000
messages:
  - role: user
    content: Help me build a website
context_management:
  edits:
    - type: compact_20260112
YAMLclient = anthropic.Anthropic()
messages = [{"role": "user", "content": "Help me build a website"}]
with client.beta.messages.stream(
    betas=["compact-2026-01-12"],
    model="claude-opus-5-5",
    max_tokens=16000,
    messages=messages,
    context_management={"edits": [{"type": "compact_20260112"}]},
) as stream:
    for event in stream:
        match event.type:
            case "content_block_start":
                block = event.content_block
                match block.type:
                    case "compaction":
                        print("Compaction started...")
                    case "text":
                        print("Text response started...")
            case "content_block_delta":
                delta = event.delta
                match delta.type:
                    case "compaction_delta":
                        print(f"Compaction complete: {len(delta.content or '')} chars")
                    case "text_delta":
                        print(delta.text, end="", flush=True)
    # Get the final accumulated message
    message = stream.get_final_message()
    messages.append({"role": "assistant", "content": message.content})const client = new Anthropic();
const messages: Anthropic.Beta.Messages.BetaMessageParam[] = [
  { role: "user", content: "Help me build a website" }
];
const stream = await client.beta.messages.stream({
  betas: ["compact-2026-01-12"],
  model: "claude-opus-5-5",
  max_tokens: 16000,
  messages,
  context_management: {
    edits: [{ type: "compact_20260112" }]
  }
});
for await (const event of stream) {
  switch (event.type) {
    case "content_block_start":
      switch (event.content_block.type) {
        case "compaction":
          console.log("Compaction started...");
          break;
        case "text":
          console.log("Text response started...");
          break;
      }
      break;
    case "content_block_delta":
      switch (event.delta.type) {
        case "compaction_delta":
          console.log(`Compaction complete: ${event.delta.content?.length ?? 0} chars`);
          break;
        case "text_delta":
          process.stdout.write(event.delta.text);
          break;
      }
      break;
  }
}
// Get the final accumulated message
const message = await stream.finalMessage();
messages.push({
  role: "assistant",
  content: message.content
});var client = new AnthropicClient();
List<BetaMessageParam> messages = [new BetaUserMessageParam { Content = "Help me build a website" }];
var parameters = new MessageCreateParams
{
    Betas = ["compact-2026-01-12"],
    Model = Model.ClaudeOpus5_5,
    MaxTokens = 16000,
    Messages = messages,
    ContextManagement = new BetaContextManagementConfig
    {
        Edits = [new BetaCompact20260112Edit()]
    }
};
await foreach (var streamEvent in client.Beta.Messages.CreateStreaming(parameters))
{
    if (streamEvent.TryPickContentBlockStart(out var startEvent))
    {
        if (startEvent.ContentBlock.TryPickBetaCompaction(out _))
        {
            Console.WriteLine("Compaction started...");
        }
        else if (startEvent.ContentBlock.TryPickBetaText(out _))
        {
            Console.WriteLine("Text response started...");
        }
    }
    else if (streamEvent.TryPickContentBlockDelta(out var deltaEvent))
    {
        if (deltaEvent.Delta.TryPickCompaction(out var compactionDelta))
        {
            Console.WriteLine($"Compaction complete: {compactionDelta.Content?.Length ?? 0} chars");
        }
        else if (deltaEvent.Delta.TryPickText(out var textDelta))
        {
            Console.Write(textDelta.Text);
        }
    }
}client := anthropic.NewClient()
messages := []anthropic.BetaMessageParam{anthropic.NewBetaUserMessage(anthropic.NewBetaTextBlock("Help me build a website"))}
stream := client.Beta.Messages.NewStreaming(context.TODO(), anthropic.BetaMessageNewParams{
	Model:     anthropic.ModelClaudeOpus5_5,
	MaxTokens: 16000,
	Messages:  messages,
	ContextManagement: anthropic.BetaContextManagementConfigParam{
		Edits: []anthropic.BetaContextManagementConfigEditUnionParam{
			{OfCompact20260112: &anthropic.BetaCompact20260112EditParam{}},
		},
	},
	Betas: []anthropic.AnthropicBeta{"compact-2026-01-12"},
})
for stream.Next() {
	event := stream.Current()
	switch eventVariant := event.AsAny().(type) {
	case anthropic.BetaRawContentBlockStartEvent:
		switch eventVariant.ContentBlock.AsAny().(type) {
		case anthropic.BetaCompactionBlock:
			fmt.Println("Compaction started...")
		case anthropic.BetaTextBlock:
			fmt.Println("Text response started...")
		}
	case anthropic.BetaRawContentBlockDeltaEvent:
		switch deltaVariant := eventVariant.Delta.AsAny().(type) {
		case anthropic.BetaCompactionContentBlockDelta:
			fmt.Printf("Compaction complete: %d chars\n", len(deltaVariant.Content))
		case anthropic.BetaTextDelta:
			fmt.Print(deltaVariant.Text)
		}
	}
}
if err := stream.Err(); err != nil {
	log.Fatal(err)
}import com.anthropic.models.beta.messages.BetaContextManagementConfig;
import com.anthropic.models.beta.messages.BetaCompact20260112Edit;
void main() {
    AnthropicClient client = AnthropicOkHttpClient.fromEnv();
    MessageCreateParams params = MessageCreateParams.builder()
        .model(Model.CLAUDE_OPUS_5_5)
        .maxTokens(16000L)
        .addBeta("compact-2026-01-12")
        .addUserMessage("Help me build a website")
        .contextManagement(BetaContextManagementConfig.builder()
            .addEdit(BetaCompact20260112Edit.builder().build())
            .build())
        .build();
    try (var streamResponse = client.beta().messages().createStreaming(params)) {
        streamResponse.stream().forEach(event -> {
            switch (event.type().value()) {
                case CONTENT_BLOCK_START -> {
                    var block = event.asContentBlockStart().contentBlock();
                    switch (block.type().value()) {
                        case COMPACTION -> System.out.println("Compaction started...");
                        case TEXT -> System.out.println("Text response started...");
                        default -> {}
                    }
                }
                case CONTENT_BLOCK_DELTA -> {
                    var delta = event.asContentBlockDelta().delta();
                    switch (delta.type().value()) {
                        case COMPACTION_DELTA -> System.out.println("Compaction complete: " + delta.asCompaction().content().map(String::length).orElse(0) + " chars");
                        case TEXT_DELTA -> System.out.print(delta.asText().text());
                        default -> {}
                    }
                }
                default -> {}
            }
        });
    }
}use Anthropic\Beta\Messages\BetaCompactionBlock;
use Anthropic\Beta\Messages\BetaCompactionContentBlockDelta;
use Anthropic\Beta\Messages\BetaRawContentBlockDeltaEvent;
use Anthropic\Beta\Messages\BetaRawContentBlockStartEvent;
use Anthropic\Beta\Messages\BetaTextBlock;
use Anthropic\Beta\Messages\BetaTextDelta;
use Anthropic\Messages\Model;
$client = new Client();
$messages = [['role' => 'user', 'content' => 'Help me build a website']];
$stream = $client->beta->messages->createStream(
    maxTokens: 16000,
    messages: $messages,
    model: Model::CLAUDE_OPUS_5_5,
    betas: ['compact-2026-01-12'],
    contextManagement: [
        'edits' => [
            ['type' => 'compact_20260112']
        ]
    ]
);
foreach ($stream as $event) {
    switch (true) {
        case $event instanceof BetaRawContentBlockStartEvent:
            switch (true) {
                case $event->contentBlock instanceof BetaCompactionBlock:
                    echo "Compaction started...\n";
                    break;
                case $event->contentBlock instanceof BetaTextBlock:
                    echo "Text response started...\n";
                    break;
            }
            break;
        case $event instanceof BetaRawContentBlockDeltaEvent:
            switch (true) {
                case $event->delta instanceof BetaCompactionContentBlockDelta:
                    echo 'Compaction complete: ' . strlen($event->delta->content ?? '') . " chars\n";
                    break;
                case $event->delta instanceof BetaTextDelta:
                    echo $event->delta->text;
                    break;
            }
            break;
    }
}client = Anthropic::Client.new
messages = [{ role: "user", content: "Help me build a website" }]
stream = client.beta.messages.stream(
  betas: ["compact-2026-01-12"],
  model: Anthropic::Model::CLAUDE_OPUS_5_5,
  max_tokens: 16000,
  messages: messages,
  context_management: {
    edits: [{ type: "compact_20260112" }]
  }
)
stream.each do |event|
  case event
  when Anthropic::Models::BetaRawContentBlockStartEvent
    case event.content_block
    when Anthropic::Models::BetaCompactionBlock
      puts "Compaction started..."
    when Anthropic::Models::BetaTextBlock
      puts "Text response started..."
    end
  when Anthropic::Models::BetaRawContentBlockDeltaEvent
    delta = event.delta
    case delta
    when Anthropic::Models::BetaCompactionContentBlockDelta
      puts "Compaction complete: #{(delta.content || "").length} chars"
    when Anthropic::Models::BetaTextDelta
      print delta.text
    end
  end
endlet client = anthropic::Client::from_env()?;
let edit = BetaCompact20260112Edit::new();
let question = BetaMessageParam::user("Help me build a website");
let params = MessageCreateParams::new(Model::ClaudeOpus5_5, [question], 16_000)
    .add_beta(AnthropicBeta::Compact2026_01_12)
    .context_management(BetaContextManagementConfig::new().add_edit(edit));
let call = client.beta().messages().create_stream(¶ms);
let mut stream = call.accumulate().await?;
while let Some(event) = stream.try_next().await? {
    match event {
        BetaMessageStreamEvent::ContentBlockStart(event) => match event.content_block {
            BetaContentBlockStartEventContentBlock::Compaction(_) => {
                println!("Compaction started...")
            }
            BetaContentBlockStartEventContentBlock::Text(_) => {
                println!("Text response started...")
            }
            _ => {}
        },
        BetaMessageStreamEvent::ContentBlockDelta(event) => match event.delta {
            BetaContentBlockDelta::Compaction(delta) => {
                let summary = delta.content.unwrap_or_default();
                println!("Compaction complete: {} chars", summary.chars().count());
            }
            BetaContentBlockDelta::Text(delta) => {
                print!("{}", delta.text);
                stdout().flush()?;
            }
            _ => {}
        },
        _ => {}
    }
}
// Get the final accumulated message
let message = stream.final_message().await?;
let params = params.add_message(message);
Prompt caching
Compaction works well with prompt caching. You can add a cache_control breakpoint on compaction blocks to cache the summarized content.
{
  "role": "assistant",
  "content": [
    {
      "type": "compaction",
      "content": "[summary text]",
      "cache_control": { "type": "ephemeral" }
    },
    {
      "type": "text",
      "text": "Based on our conversation..."
    }
  ]
}
Maximizing cache hits with system prompts
When compaction occurs, the summary becomes new content that needs to be written to the cache. Without additional cache breakpoints, this would also invalidate any cached system prompt, requiring it to be re-cached along with the compaction summary.
To maximize cache hit rates, add a cache_control breakpoint at the end of your system prompt. This keeps the system prompt cached separately from the conversation, so when compaction occurs:
- The system prompt cache remains valid and is read from cache
- Only the compaction summary needs to be written as a new cache entry
curl https://api.anthropic.com/v1/messages \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: compact-2026-01-12" \
  -H "content-type: application/json" \
  -d '{
    "model": "claude-opus-5-5",
    "max_tokens": 16000,
    "system": [
      {
        "type": "text",
        "text": "You are a helpful coding assistant...",
        "cache_control": {
          "type": "ephemeral"
        }
      }
    ],
    "messages": [
      {
        "role": "user",
        "content": "Help me build a website"
      }
    ],
    "context_management": {
      "edits": [
        {
          "type": "compact_20260112"
        }
      ]
    }
  }'ant beta:messages create --beta compact-2026-01-12 <<'YAML'
model: claude-opus-5-5
max_tokens: 16000
system:
  - type: text
    text: You are a helpful coding assistant...
    cache_control:
      type: ephemeral
messages:
  - role: user
    content: Help me build a website
context_management:
  edits:
    - type: compact_20260112
YAMLclient = anthropic.Anthropic()
messages = [{"role": "user", "content": "Help me build a website"}]
response = client.beta.messages.create(
    betas=["compact-2026-01-12"],
    model="claude-opus-5-5",
    max_tokens=16000,
    system=[
        {
            "type": "text",
            "text": "You are a helpful coding assistant...",
            "cache_control": {
                "type": "ephemeral"
            },  # Cache the system prompt separately
        }
    ],
    messages=messages,
    context_management={"edits": [{"type": "compact_20260112"}]},
)const client = new Anthropic();
const messages: Anthropic.Beta.Messages.BetaMessageParam[] = [
  { role: "user", content: "Help me build a website" }
];
const response = await client.beta.messages.create({
  betas: ["compact-2026-01-12"],
  model: "claude-opus-5-5",
  max_tokens: 16000,
  system: [
    {
      type: "text",
      text: "You are a helpful coding assistant...",
      cache_control: { type: "ephemeral" } // Cache the system prompt separately
    }
  ],
  messages,
  context_management: {
    edits: [{ type: "compact_20260112" }]
  }
});var client = new AnthropicClient();
var parameters = new MessageCreateParams
{
    Betas = ["compact-2026-01-12"],
    Model = Model.ClaudeOpus5_5,
    MaxTokens = 16000,
    System = new List<BetaTextBlockParam>
    {
        new()
        {
            Text = "You are a helpful coding assistant...",
            CacheControl = new BetaCacheControlEphemeral()
        }
    },
    Messages = [new BetaUserMessageParam { Content = "Help me build a website" }],
    ContextManagement = new BetaContextManagementConfig
    {
        Edits = [new BetaCompact20260112Edit()]
    }
};
var response = await client.Beta.Messages.Create(parameters);
Console.WriteLine(response);client := anthropic.NewClient()
response, err := client.Beta.Messages.New(context.TODO(), anthropic.BetaMessageNewParams{
	Model:     anthropic.ModelClaudeOpus5_5,
	MaxTokens: 16000,
	System: []anthropic.BetaTextBlockParam{
		{
			Text:         "You are a helpful coding assistant...",
			CacheControl: anthropic.NewBetaCacheControlEphemeralParam(),
		},
	},
	Messages: []anthropic.BetaMessageParam{anthropic.NewBetaUserMessage(anthropic.NewBetaTextBlock("Help me build a website"))},
	ContextManagement: anthropic.BetaContextManagementConfigParam{
		Edits: []anthropic.BetaContextManagementConfigEditUnionParam{
			{OfCompact20260112: &anthropic.BetaCompact20260112EditParam{}},
		},
	},
	Betas: []anthropic.AnthropicBeta{"compact-2026-01-12"},
})
if err != nil {
	log.Fatal(err)
}
fmt.Println(response)import com.anthropic.models.beta.messages.BetaContextManagementConfig;
import com.anthropic.models.beta.messages.BetaCompact20260112Edit;
import com.anthropic.models.beta.messages.BetaCacheControlEphemeral;
void main() {
    AnthropicClient client = AnthropicOkHttpClient.fromEnv();
    MessageCreateParams params = MessageCreateParams.builder()
        .model(Model.CLAUDE_OPUS_5_5)
        .maxTokens(16000L)
        .addBeta("compact-2026-01-12")
        .systemOfBetaTextBlockParams(List.of(
            BetaTextBlockParam.builder()
                .text("You are a helpful coding assistant...")
                .cacheControl(BetaCacheControlEphemeral.builder().build())
                .build()
        ))
        .addUserMessage("Help me build a website")
        .contextManagement(BetaContextManagementConfig.builder()
            .addEdit(BetaCompact20260112Edit.builder().build())
            .build())
        .build();
    BetaMessage response = client.beta().messages().create(params);
    System.out.println(response);
}$client = new Client();
$response = $client->beta->messages->create(
    maxTokens: 16000,
    messages: [['role' => 'user', 'content' => 'Help me build a website']],
    model: Model::CLAUDE_OPUS_5_5,
    betas: ['compact-2026-01-12'],
    system: [
        [
            'type' => 'text',
            'text' => 'You are a helpful coding assistant...',
            'cache_control' => [
                'type' => 'ephemeral'
            ]
        ]
    ],
    contextManagement: [
        'edits' => [
            ['type' => 'compact_20260112']
        ]
    ]
);
echo json_encode($response, JSON_PRETTY_PRINT), PHP_EOL;client = Anthropic::Client.new
response = client.beta.messages.create(
  betas: ["compact-2026-01-12"],
  model: Anthropic::Model::CLAUDE_OPUS_5_5,
  max_tokens: 16000,
  system: [
    {
      type: "text",
      text: "You are a helpful coding assistant...",
      cache_control: {
        type: "ephemeral"
      }
    }
  ],
  messages: [{ role: "user", content: "Help me build a website" }],
  context_management: {
    edits: [{ type: "compact_20260112" }]
  }
)
puts responselet client = anthropic::Client::from_env()?;
// Cache the system prompt separately
let system = BetaTextBlockParam::new("You are a helpful coding assistant...")
    .cache_control(BetaCacheControl::ephemeral());
let edit = BetaCompact20260112Edit::new();
let question = BetaMessageParam::user("Help me build a website");
let params = MessageCreateParams::new(Model::ClaudeOpus5_5, [question], 16_000)
    .system([system])
    .add_beta(AnthropicBeta::Compact2026_01_12)
    .context_management(BetaContextManagementConfig::new().add_edit(edit));
let response = client.beta().messages().create(params).await?;
This keeps long system prompts cached across multiple compaction events throughout a conversation.
Understanding usage
Compaction requires an additional sampling step, which contributes to rate limits and billing. The API returns detailed usage information in the response:
{
  "usage": {
    "input_tokens": 23000,
    "output_tokens": 1000,
    "iterations": [
      {
        "type": "compaction",
        "input_tokens": 180000,
        "output_tokens": 3500
      },
      {
        "type": "message",
        "input_tokens": 23000,
        "output_tokens": 1000
      }
    ]
  }
}
The iterations array shows usage for each sampling iteration. When compaction occurs, you’ll see a compaction iteration followed by the main message iteration. The top-level input_tokens and output_tokens match the message iteration exactly in this example because there is only one non-compaction iteration. The final iteration’s token counts reflect the effective context size after compaction.
Combining with other features
Server tools
When using server tools (such as web search), the compaction trigger is checked at the start of each sampling iteration. Compaction might occur multiple times within a single request depending on your trigger threshold and the amount of output generated.
Message threads
A message thread accepts the compact_20260112 edit in one form: pause_after_compaction set to true and no instructions. You can set trigger. This form is available on the Claude API, Claude Platform on AWS, and Claude in Microsoft Foundry. Any other form returns a 400 error.
A thread is append-only, so you can’t replace its earlier turns with a summary. The API doesn’t store the response that contains the compaction block, so you can’t append that response and continue the thread. Instead, start a new thread from the summary. For create requests, continue requests, and replay, see How message threads work.
With async tools, a new thread from the summary can’t accept the later results of a tool call that’s still running. Before you follow these steps, see When an async tool call is still running.
To compact a thread, follow these steps:
- Send the edit and the beta headers message-threads-2026-08-12 and compact-2026-01-12 on every request of the thread, starting with the create request. They are fixed fields, so keep them the same, trigger included (see What to send on each request). Below the trigger, the thread works as usual.
- Look for a compaction block in each response. When the input tokens reach the trigger, the API writes the summary and stops. The response contains a compaction block, and stop_reason is "compaction". It might contain other blocks too, for example those of server tools. The API doesn’t store this response or the request’s messages, so a continue request from this response’s id returns a 404 error.
- Check the block’s content. If it is null, there is no summary. Stop here and see When a thread gets no summary.
- Send a create request with system, tools, the edit (still with pause_after_compaction set to true), and the same beta headers. Make its first message an assistant message that contains only the compaction block. Leave out the other blocks of that response and every message from before the block. The summary covers the whole conversation, including the new messages of the request that reached the trigger, such as your tool_result blocks. You don’t need to send those messages again.
- Continue the new thread from its first response id. Your copy of the conversation now starts at the assistant message that contains the block: replay from there after a 404 error.
The following example shows the body of the create request in step 4:
{
  "model": "claude-opus-5-5",
  "max_tokens": 16000,
  "cache_control": { "type": "ephemeral" },
  "system": "You are a support agent for Acme. Keep replies short.",
  "thread": { "type": "create" },
  "context_management": {
    "edits": [{ "type": "compact_20260112", "pause_after_compaction": true }]
  },
  "messages": [
    {
      "role": "assistant",
      "content": [
        {
          "type": "compaction",
          "content": "Summary of the conversation: the user asked about a late order. The agent confirmed that it shipped on Monday. The user then asked how long standard shipping usually takes."
        }
      ]
    }
  ]
}
That request starts the new thread from the summary alone. To also keep recent turns word for word, add them after the assistant message and end with a user message. On models with preserved thinking, leave the thinking and redacted_thinking blocks out of the turns that you add.
These limits apply to any thread that uses threshold compaction:
- Put the block in an assistant message, with no messages before it, and don’t end the request with an assistant message that contains anything besides the block. Otherwise, the API might serve the request but not store it, and the next continue request returns a 404 error.
- Don’t send the task-budgets-2026-03-13 beta header for task budgets on a thread that uses this edit. With that header, the block might contain a value in encrypted_content, and the API serves but doesn’t store a create request with such a block. If you need task budgets, send the conversation without thread.
- Send the edit on every request that contains a compaction block. Without it, the request returns a 400 error.
- Use a model that supports threshold compaction. Claude Opus 4.5, Claude Sonnet 4.5, and Claude Haiku 4.5 don’t, and a request with the edit returns a 400 error on them. See API support for threshold compaction.
When a thread gets no summary
The API stops at the trigger even if it writes no summary. The block’s content is then null, and stop_reason is "compaction", or "refusal" if safeguards blocked the summary. So look for the block, and don’t test stop_reason alone. The API stored nothing from the request that reached the trigger, so After a refusal doesn’t apply.
Don’t start a thread from a block whose content is null. The API ignores such a block and returns no error, so the new thread holds none of the conversation. With the compact-2026-09-04 beta header, the request returns a 400 error instead.
Do one of the following:
- Send the same request again. For a continue request, keep the same previous_message_id. The API makes another summary call, which might fail again, for example when the request has tools (see Current limitations). If stop_reason is "refusal", the same request might be refused again, so prefer the other two options.
- Write your own summary (see Compact a conversation). With async tools, don’t use this option while a tool call is running: see When an async tool call is still running.
- Send the full conversation without thread. That request accepts instructions.
When an async tool call is still running
With async tools, a tool call can still be running at the compaction block. An async call can have several tool_result blocks, and it’s running while the latest one before the compaction block has status: "running".
In that case, pass the block back as usual and keep all the original messages before it. Keep them even after the call ends. The call then accepts its later results as usual with or without a summary in the block. Claude still receives the call and its latest result. Of those messages, only that call and that result count toward input tokens if the block has a summary. Without those messages, the API can’t pair the call’s later tool_result blocks with the call, and the request returns the unexpected tool_use_id error.
If a later compaction block has a summary and no call was running at it, you can drop all the messages before that later block. That also undoes any tool_addition or tool_removal block among them.
On a message thread
Each time a response contains a compaction block, do the following after step 3 and before step 4 of Message threads:
- Look for a tool call whose latest tool_result block has status: "running". Search your own copy of every message that you sent on the thread, including the request that reached the trigger.
- If you find one, skip steps 4 and 5. Send the full conversation without thread but still with the edit: keep the messages before the block and pass the block back after them. Go on without thread until a later compaction block has a summary and no call is running at it. Then, take steps 4 and 5 from that block. Async tools on a message thread has the other rules for threads.
A new thread that starts from the block can’t accept such a call’s later results even if you add the call’s turns after the block. Such a thread keeps no record of running calls. If the block has a summary, the API serves a create request that keeps the messages before the block. But it doesn’t store that request as a thread, and the response doesn’t say so. Each continue request after it returns a 404 error.
If the block has no summary (see When a thread gets no summary), don’t write your own while a call is running. A thread that starts from your summary doesn’t contain the call, so the call’s later results have no call to answer. Sending the same request again or sending the full conversation without thread keeps the call. If stop_reason is "refusal", send the full conversation without thread.
When you keep only the last messages
The second example in Examples replaces your message list with the block and the last
