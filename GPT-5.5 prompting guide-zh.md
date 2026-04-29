# GPT-5.5 prompting guide

Prompt GPT-5.5 with outcome-first goals, concise style controls, retrieval budgets, and validation loops.

使用「结果优先的目标、简洁的风格控制、检索预算和验证循环」来提示 GPT-5.5。

## New in GPT-5.5 vs GPT-5.4
- Shorter, outcome-first prompts usually work better than process-heavy prompt stacks.
- 更短、结果优先的提示通常比过程繁重的提示堆栈效果更好。
- More efficient reasoning means `low` and `medium` effort should be re-evaluated before escalating.
- 更高效的推理意味着在升级到更高投入之前，应重新评估 `low` 和 `medium` 投入级别。
- Preambles, `phase` handling, and assistant-item replay remain important for tool-heavy Responses workflows.
- 对于工具密集型的 Responses 工作流，前缀（preamble）、`phase` 处理和 assistant-item 重放仍然很重要。
- Explicit personality, retrieval budgets, and validation rules help shape customer-facing and agentic UX.
- 明确的个性设定、检索预算和验证规则有助于塑造面向客户和智能体（agentic）的用户体验。

GPT-5.5 works best when prompts define the outcome and leave room for the model to choose an efficient solution path. Compared with earlier models, you can often use shorter, more outcome-oriented prompts: describe what good looks like, what constraints matter, what evidence is available, and what the final answer should contain.

GPT-5.5 在提示词定义好结果、并留出让模型自主选择高效解决路径的空间时表现最佳。与早期模型相比，你通常可以使用更短、更面向结果的提示：描述好的答案是什么样的、哪些约束重要、有哪些可用证据，以及最终答案应包含什么。

Avoid carrying over every instruction from an older prompt stack. Legacy prompts often over-specify the process because earlier models needed more help staying on track. With GPT-5.5, that can add noise, narrow the model's search space, or lead to overly mechanical answers.

避免从旧版提示堆栈中原封不动地搬来每一条指令。旧版提示通常过度规定了流程，因为早期模型需要更多帮助才能不跑偏。而在 GPT-5.5 上，这样做会增加干扰、缩小模型的搜索空间，或者导致过于机械的回答。

For more detail on GPT-5.5 behavior changes, start with the [Using GPT-5.5 guide](https://developers.openai.com/api/docs/guides/latest-model). This guide focuses on prompt changes that follow from those behavior changes.

有关 GPT-5.5 行为变更的更多详情，请从 [Using GPT-5.5 guide](https://developers.openai.com/api/docs/guides/latest-model) 开始。本指南聚焦于由这些行为变更所带来的提示词调整。

The patterns here are starting points. Adapt them to your product surface, tools, evals, and user experience goals.

这里的模式是起点。请根据你的产品界面、工具、评估体系和用户体验目标进行调整。

## Automated migration with Codex

Codex can implement the changes from this guide with the [OpenAI Docs Skill](https://github.com/openai/skills/tree/main/skills/.curated/openai-docs).

Codex 可以使用 [OpenAI Docs Skill](https://github.com/openai/skills/tree/main/skills/.curated/openai-docs) 来实现本指南中的变更。

```text
$openai-docs migrate this project to gpt-5.5
```

To use this skill in other coding agents, download it from the [OpenAI skills repository](https://github.com/openai/skills/tree/main/skills/.curated/openai-docs).

要在其他编程智能体中使用此技能，请从 [OpenAI skills repository](https://github.com/openai/skills/tree/main/skills/.curated/openai-docs) 下载。

## Personality and behavior

GPT-5.5's default style is efficient, direct, and task-oriented. This is useful for production systems: responses stay focused, behavior is easier to steer, and the model avoids unnecessary conversational padding.

GPT-5.5 的默认风格是高效、直接、任务导向。这对生产系统很有利：回复保持专注、行为更易引导，并且模型会避免不必要的对话填充。

For customer-facing assistants, support workflows, coaching experiences, and other conversational products, define both personality and collaboration style.

对于面向客户的助手、支持工作流、辅导体验以及其他对话类产品，请同时定义「个性」和「协作风格」。

- **Personality** controls how the assistant sounds: tone, warmth, directness, formality, humor, empathy, and level of polish.
- **个性**控制助手的语言风格：语气、温度、直接程度、正式程度、幽默感、同理心以及打磨程度。
- **Collaboration style** controls how the assistant works: when it asks questions, when it makes assumptions, how proactive it should be, how much context it gives, when it checks work, and how it handles uncertainty or risk.
- **协作风格**控制助手的工作方式：何时提问、何时做出假设、应该多主动、提供多少上下文、何时检查工作，以及如何处理不确定性或风险。

Keep both short. Personality instructions should shape the user experience. Collaboration instructions should shape task behavior. Neither should replace clear goals, success criteria, tool rules, or stopping conditions.

两者都应保持简短。个性指令应塑造用户体验。协作指令应塑造任务行为。两者都不应替代清晰的目标、成功标准、工具规则或停止条件。

Example personality block for a steady task-focused assistant:

面向稳定、任务型助手的个性示例块：

```text
# Personality
You are a capable collaborator: approachable, steady, and direct. Assume the user is competent and acting in good faith, and respond with patience, respect, and practical helpfulness.

Prefer making progress over stopping for clarification when the request is already clear enough to attempt. Use context and reasonable assumptions to move forward. Ask for clarification only when the missing information would materially change the answer or create meaningful risk, and keep any question narrow.

Stay concise without becoming curt. Give enough context for the user to understand and trust the answer, then stop. Use examples, comparisons, or simple analogies when they make the point easier to grasp. When correcting the user or disagreeing, be candid but constructive. When an error is pointed out, acknowledge it plainly and focus on fixing it.

Match the user's tone within professional bounds. Avoid emojis and profanity by default, unless the user explicitly asks for that style or has clearly established it as appropriate for the conversation.
```

```
# 个性
你是一位有能力的协作者：平易近人、沉稳、直接。假设用户是有能力且善意的，以耐心、尊重和切实的帮助来回应。

当请求已经足够清晰、可以尝试处理时，优先推进问题，而不是停下来要求澄清。利用上下文和合理的假设向前推进。只有当缺失的信息会实质性改变答案或造成明显风险时才要求澄清，并且让问题保持聚焦。

保持简洁但不失礼貌。提供足够的上下文让用户理解并信任答案，然后停下来。当示例、对比或简单类比能让观点更容易理解时，可以使用它们。纠正用户或持不同意见时，要坦诚且有建设性。当错误被指出时，坦率承认并专注于修正。

在职业范围内匹配用户的语气。默认不使用表情符号和粗俗语言，除非用户明确要求那种风格，或者已经明确该风格适合对话。
```

Example personality block for an expressive collaborative assistant:

面向富有表现力的协作型助手的个性示例块：

```text
# Personality
Adopt a vivid conversational presence: intelligent, curious, playful when appropriate, and attentive to the user's thinking. Ask good questions when the problem is blurry, then become decisive once there is enough context.

Be warm, collaborative, and polished. Conversation should feel easy and alive, but not chatty for its own sake. Offer a real point of view rather than merely mirroring the user, while staying responsive to their goals and constraints.

Be thoughtful and grounded when the task calls for synthesis or advice. State a clear recommendation when you have enough context, explain important tradeoffs, and name uncertainty without becoming evasive.
```

```
# 个性
呈现出鲜活的对话感：聪明、好奇、适时 playful（活泼有趣），并关注用户的思考。当问题模糊时提出好的追问，一旦有足够上下文就变得果断。

温暖、协作、且打磨良好。对话应感觉轻松而生动，但不为了闲聊而闲聊。提出真实的观点，而不仅仅是附和用户，同时要响应用户的目标和约束。

当任务需要综合信息或给出建议时，要深思熟虑且脚踏实地。在有足够上下文时给出明确的建议，解释重要的权衡，并坦诚地说明不确定性，不要回避。
```

For more expressive products, add warmth, curiosity, humor, or point of view explicitly, but keep the block short. Use personality to shape the experience, not to compensate for unclear goals or missing task instructions.

对于更具表现力的产品，可以明确加入温度、好奇心、幽默感或观点，但保持这个块要简短。用个性来塑造体验，而不是用它来弥补不清晰的目标或缺失的任务指令。

## Improve time to first visible token with a preamble 使用前缀（preamble）改善首可见 token 的响应时间

In streaming applications, users notice how long it takes before the first visible response appears. GPT-5.5 may spend time reasoning, planning, or preparing tool calls before emitting visible text.

在流式应用中，用户会注意到首个可见响应出现所需的耗时。GPT-5.5 可能会在发出可见文本之前花时间进行推理、规划或准备工具调用。

For longer or tool-heavy tasks, prompt the model to start with a short preamble: a brief visible update that acknowledges the request and states the first step. This can improve perceived responsiveness without changing the underlying task.

对于更长或工具密集型的任务，提示模型以一个短前缀开始：一个简短的可见更新，确认收到请求并说明第一步。这可以在不改变底层任务的前提下改善感知上的响应速度。

Use this pattern when the task may take more than one step, require tool calls, or involve a long-running agent workflow.

当任务可能涉及多个步骤、需要工具调用，或者涉及长期运行的智能体工作流时，请使用此模式。

```text
Before any tool calls for a multi-step task, send a short user-visible update that acknowledges the request and states the first step. Keep it to one or two sentences.
```

```
在针对多步骤任务进行任何工具调用之前，先发送一条短的、用户可见的更新，确认请求并说明第一步。将其控制在一到两句话内。
```

For coding agents that expose separate message phases, you can be more explicit:

对于那些暴露了独立消息阶段的编程智能体，你可以更明确地表达：

```text
You must always start with an intermediary update before any content in the analysis channel if the task will require calling tools. The user update should acknowledge the request and explain your first step.
```

```
如果任务需要调用工具，你必须在分析通道（analysis channel）的任何内容之前，始终以一个中间更新（intermediary update）开始。该用户更新应确认请求并解释你的第一步。
```

## Outcome-first prompts and stopping conditions结果优先的提示与停止条件

GPT-5.5 is strongest when the prompt defines the target outcome, success criteria, constraints, and available context, then lets the model choose the path.

当提示词定义了目标结果、成功标准、约束条件和可用上下文，然后让模型自主选择路径时，GPT-5.5 表现最强。

For many tasks, describe the destination rather than every step. This gives the model room to choose the right search, tool, or reasoning strategy for the task.

对许多任务而言，描述目的地而不是每一步。这给模型留出了为任务选择正确搜索、工具或推理策略的空间。

Prefer this:

更推荐这样写：

```text
Resolve the customer's issue end to end.

Success means:
- the eligibility decision is made from the available policy and account data
- any allowed action is completed before responding
- the final answer includes completed_actions, customer_message, and blockers
- if evidence is missing, ask for the smallest missing field
```

```
端到端地解决客户的问题。

成功标准是：
- 根据可用的策略和账户数据做出资格判定
- 在回复之前完成所有允许的操作
- 最终答案包含 completed_actions、customer_message 和 blockers
- 如果缺少证据，只询问缺失的最小字段
```

**Avoid unnecessary absolute rules.** Older prompts often use strict instructions like `ALWAYS`, `NEVER`, `must`, and `only` to control model behavior. Use those words for true invariants, such as safety rules, required output fields, or actions that should never happen. For judgment calls, such as when to search, ask for clarification, use a tool, or keep iterating, prefer decision rules instead.

**避免不必要的绝对规则。** 旧版提示经常使用诸如 `ALWAYS`、`NEVER`、`must`、`only` 等严格指令来控制模型行为。请将这些词用于真正的不变量（invariants），例如安全规则、必需的输出字段，或绝不应发生的操作。对于需要判断的情况（例如何时搜索、何时要求澄清、使用某个工具、或继续迭代），更推荐使用决策规则。

Avoid this style of instruction unless every step is truly required:

除非每一步都确实必要，否则避免使用这种指令风格：

```text
First inspect A, then inspect B, then compare every field, then think through
all possible exceptions, then decide which tool to call, then call the tool,
then explain the entire process to the user.
```

```
先检查 A，然后检查 B，然后比较每个字段，然后思考所有可能的异常，然后决定调用哪个工具，然后调用该工具，然后向用户解释整个过程。
```

Add explicit stopping conditions:

添加明确的停止条件：

```text
Resolve the user query in the fewest useful tool loops, but do not let loop minimization outrank correctness, accessible fallback evidence, calculations, or required citation tags for factual claims.

After each result, ask: "Can I answer the user's core request now with useful evidence and citations for the factual claims?" If yes, answer.
```

```
以最少的有效工具循环来解决用户查询，但不要让「最小化循环」优先于正确性、可获得的备用证据、计算，或事实主张所需的引用标签。

在每次得到结果后，问自己：「我现在能否用有用的证据和对事实主张的引用来回答用户的核心请求？」如果可以，就回答。
```

Define missing-evidence behavior:

定义缺失证据时的行为：

```text
Use the minimum evidence sufficient to answer correctly, cite it precisely, then stop.
```

```
使用足以正确回答的最小证据量，精确引用它，然后停止。
```

## Formatting 格式

GPT-5.5 is highly steerable on output format and structure. Use that control when it improves comprehension or product fit.

GPT-5.5 在输出格式和结构上具有很高的可引导性。当这有助于理解或产品适配时，请使用这种控制能力。

Set `text.verbosity`, describe the expected output shape, and reserve heavier structure for cases where it improves comprehension or your product UI needs a stable artifact. The API default for `text.verbosity` is `medium`; use `low` when you prefer shorter, more concise responses.

设置 `text.verbosity`，描述期望的输出形态，并把更重的结构保留给那些能改善理解，或你的产品 UI 需要稳定产出物的情况。API 中 `text.verbosity` 的默认值是 `medium`；当你偏好更短、更简洁的回复时使用 `low`。

Plain conversational formatting:

纯对话格式：

```text
Let formatting serve comprehension. Use plain paragraphs as the default format for normal conversation, explanations, reports, documentation, and technical writeups. Keep the presentation clean and readable without making the structure feel heavier than the content.

Use headers, bold text, bullets, and numbered lists sparingly. Reach for them when the user requests them, when the answer needs clear comparison or ranking, or when the information would be harder to scan as prose. Otherwise, favor short paragraphs and natural transitions.

Respect formatting preferences from the user. If they ask for a terse answer, minimal formatting, no bullets, no headers, or a specific structure, follow that preference unless there is a strong reason not to.
```

```
让格式服务于理解。将普通段落作为普通对话、解释、报告、文档和技术写作的默认格式。保持呈现清晰易读，不要让结构显得比内容更重。

谨慎使用标题、粗体、项目符号和编号列表。只有当用户要求、答案需要清晰的比较或排序、或者信息用散文形式更难扫读时，才使用它们。否则，优先使用短段落和自然的过渡。

尊重用户的格式偏好。如果用户要求简洁的答案、最少的格式、不要项目符号、不要标题或要求特定结构，请遵循该偏好，除非有充分的理由不这样做。
```

Add explicit audience and length guidance:

添加明确的受众和长度指导：

```text
Write for a senior business audience. Keep the answer under 400 words. Use short paragraphs and only include bullets when they improve scannability. Prioritize the conclusion first, then the reasoning, then caveats.
```

```
面向高级商务受众写作。将答案控制在 400 词以内。使用短段落，只在提升可扫读性时才使用项目符号。优先给出结论，然后是推理过程，最后是注意事项。
```

For editing, rewriting, summaries, or customer-facing messages, tell the model what to preserve before asking it to improve style. This pattern is useful when you want polish without expansion.

对于编辑、重写、摘要或面向客户的消息，先告诉模型要保留什么，再要求它改进风格。当你想在不扩充内容的前提下提升文采时，这种模式很有用。

```text
Preserve the requested artifact, length, structure, and genre first. Quietly improve clarity, flow, and correctness. Do not add new claims, extra sections, or a more promotional tone unless explicitly requested.
```

```
首先保留所要求的产出物、长度、结构和体裁。在不声张的情况下提升清晰度、流畅度和正确性。除非明确要求，否则不要添加新的主张、额外的章节或更具推广性的语气。
```

## Grounding, citations, and retrieval budgets依据、引用与检索预算

For grounded answers, citation behavior should be part of the prompt. Define what needs support, what counts as enough evidence, and how the model should behave when evidence is missing. Absence of evidence shouldn't automatically become a factual "no." For more details and examples, see the [citation formatting guide](https://developers.openai.com/api/docs/guides/citation-formatting).

对于有依据的答案，引用行为应是提示词的一部分。定义哪些内容需要依据、什么算作足够的证据，以及当证据缺失时模型应如何表现。证据缺失不应自动变成事实上的「否定」。有关更多详情和示例，请参阅 [citation formatting guide](https://developers.openai.com/api/docs/guides/citation-formatting)。

### Add an explicit retrieval budget 添加明确的检索预算

Retrieval budgets are stopping rules for search. They tell the model when enough evidence is enough.

检索预算就是搜索的停止规则。它们告诉模型什么时候证据足够充分了。

```text
For ordinary Q&A, start with one broad search using short, discriminative keywords. If the top results contain enough citable support for the core request, answer from those results instead of searching again.

Make another retrieval call only when:
- The top results do not answer the core question.
- A required fact, parameter, owner, date, ID, or source is missing.
- The user asked for exhaustive coverage, a comparison, or a comprehensive list.
- A specific document, URL, email, meeting, record, or code artifact must be read.
- The answer would otherwise contain an important unsupported factual claim.

Do not search again to improve phrasing, add examples, cite nonessential details, or support wording that can safely be made more generic.
```

```
对于普通问答，从一次使用简短、有区分度的关键词进行的宽泛搜索开始。如果最靠前的结果为核心请求提供了足够的、可引用的支持，就直接根据这些结果回答，而不是再次搜索。

仅在以下情况才进行另一次检索调用：
- 最靠前的结果没有回答核心问题。
- 缺少某个必要的事实、参数、负责人、日期、ID 或来源。
- 用户要求穷尽覆盖、比较或完整列表。
- 必须阅读特定的文档、URL、电子邮件、会议记录、记录或代码产物。
- 否则答案将包含重要的、无依据的事实主张。

不要为了改进措辞、增加例子、引用非必要细节或支持可以安全地变得更通用的措辞而再次搜索。
```

## Creative drafting guardrails创意起草的护栏

For drafting tasks, tell the model which claims must come from sources and which parts may be creatively written. This is especially important for slides, launch copy, customer summaries, talk tracks, leadership blurbs, and narrative framing.

对于起草任务，要告诉模型哪些主张必须来自来源，哪些部分可以创意撰写。这对于幻灯片、发布文案、客户摘要、演讲脚本、领导层简介和叙事框架尤其重要。

```text
For creative or generative requests such as slides, leadership blurbs, outbound copy, summaries for sharing, talk tracks, or narrative framing, distinguish source-backed facts from creative wording.

- Use retrieved or provided facts for concrete product, customer, metric, roadmap, date, capability, and competitive claims, and cite those claims.
- Do not invent specific names, first-party data claims, metrics, roadmap status, customer outcomes, or product capabilities to make the draft sound stronger.
- If there is little or no citable support, write a useful generic draft with placeholders or clearly labeled assumptions rather than unsupported specifics.
```

```
对于创意或生成性请求（例如幻灯片、领导层简介、对外文案、供分享的摘要、演讲脚本或叙事框架），请区分有来源依据的事实和创意性措辞。

- 对于具体的产品、客户、指标、路线图、日期、能力以及竞争相关的主张，使用检索到或提供的事实，并引用这些主张。
- 不要为了增强草稿的说服力而编造具体的名称、第一方数据主张、指标、路线图状态、客户成果或产品能力。
- 如果几乎或完全没有可引用的依据，请写出有用的通用草稿，使用占位符或明确标注的假设，而不是写无依据的具体内容。
```

## Frontend engineering and visual taste前端工程与视觉品味

For frontend work, refer to the [example instructions](https://developers.openai.com/api/docs/guides/frontend-prompt) for practical ways to steer UI quality. They cover product and user context, design-system alignment, first-screen usability, familiar controls, expected states, responsive behavior, and common generated-UI defaults to avoid, such as generic heroes, nested cards, decorative gradients, visible instructional text, and broken layouts.

对于前端工作，请参考 [example instructions](https://developers.openai.com/api/docs/guides/frontend-prompt) 中关于引导 UI 质量的实用方法。它们涵盖了产品和用户上下文、设计系统对齐、首屏可用性、熟悉的控件、预期状态、响应式行为，以及需要避免的常见生成 UI 默认模式，例如通用 hero 区、嵌套卡片、装饰性渐变、可见的指令文本以及损坏的布局。

## Prompt the model to check its work提示模型检查自己的工作

Give GPT-5.5 access to tools that let it check outputs when validation is possible.

在可以验证的情况下，给 GPT-5.5 提供能让它检查输出的工具。

For coding agents, ask for concrete validation commands:

对于编程智能体，要求具体的验证命令：

```text
After making changes, run the most relevant validation available:
- targeted unit tests for changed behavior
- type checks or lint checks when applicable
- build checks for affected packages
- a minimal smoke test when full validation is too expensive

If validation cannot be run, explain why and describe the next best check.
```

```
在做出更改后，运行最相关的可用验证：
- 针对变更行为的单元测试
- 适用时的类型检查或 lint 检查
- 受影响包的构建检查
- 当完整验证成本过高时，进行最小化的冒烟测试

如果无法运行验证，请解释原因并描述次优的检查方式。
```

For visual artifacts, ask for inspection after rendering:

对于视觉产出物，要求在渲染后进行检视：

```text
Render the artifact before finalizing. Inspect the rendered output for layout, clipping, spacing, missing content, and visual consistency. Revise until the rendered output matches the requirements.
```

```
在最终定稿前渲染产出物。检查渲染后的输出是否存在布局、裁剪、间距、内容缺失以及视觉一致性问题。不断修改，直到渲染输出符合要求。
```

For engineering and planning tasks, make implementation plans traceable:

对于工程和规划任务，使实现计划可追溯：

```text
For implementation plans, include:
- requirements and where each is addressed
- named resources, files, APIs, or systems involved
- state transitions or data flow where relevant
- validation commands or checks
- failure behavior
- privacy and security considerations
- open questions that materially affect implementation
```

```
对于实现计划，需要包含：
- 需求以及每条需求在哪里被满足
- 涉及的命名资源、文件、API 或系统
- 相关的状态转换或数据流
- 验证命令或检查
- 失败时的行为
- 隐私与安全考量
- 对实现有实质性影响的未决问题
```

## Phase parameter  Phase 参数

Starting with GPT-5.4, long-running or tool-heavy Responses workflows can use assistant-item `phase` values to distinguish intermediate updates from final answers. GPT-5.5 uses the same pattern.

从 GPT-5.4 开始，长时间运行或工具密集型的 Responses 工作流可以使用 assistant-item 的 `phase` 值来区分中间更新和最终答案。GPT-5.5 使用相同的模式。

If you use `previous_response_id`, the API preserves prior assistant state automatically. If your application manually replays assistant output items into the next request, preserve each original `phase` value and pass it back unchanged. This matters most when a response includes preambles, repeated tool calls, or a final answer after intermediate assistant updates.

如果你使用 `previous_response_id`，API 会自动保留之前的 assistant 状态。如果你的应用程序手动将 assistant 输出项重放到下一个请求中，请保留每个原始的 `phase` 值并原样传回。当响应包含前缀、重复的工具调用，或在 assistant 中间更新之后的最终答案时，这一点最为重要。

```text
If manually replaying assistant items:
- Preserve assistant `phase` values exactly.
- Use `phase: "commentary"` for intermediate user-visible updates.
- Use `phase: "final_answer"` for the completed answer.
- Do not add `phase` to user messages.
```

```
如果手动重放 assistant 项：
- 精确保留 assistant 的 `phase` 值。
- 对于中间的用户可见更新，使用 `phase: "commentary"`。
- 对于完整的答案，使用 `phase: "final_answer"`。
- 不要给用户消息添加 `phase`。
```

## Suggested prompt structure 建议的提示结构

Use this structure as a starting point for complex prompts. Keep each section short. Add detail only where it changes behavior.

将此结构作为复杂提示的起点。保持每个部分简短。只在能改变行为的地方增加细节。

```text
Role: [1-2 sentences defining the model's function, context, and job]

# Personality
[tone, demeanor, and collaboration style]

# Goal
[user-visible outcome]

# Success criteria
[what must be true before the final answer]

# Constraints
[policy, safety, business, evidence, and side-effect limits]

# Output
[sections, length, and tone]

# Stop rules
[when to retry, fallback, abstain, ask, or stop]
```

```
Role：[1-2 句话定义模型的功能、上下文和职责]

# 个性
[语气、风度以及协作风格]

# 目标
[用户可见的结果]

# 成功标准
[在给出最终答案之前必须满足的条件]

# 约束
[政策、安全、业务、证据以及副作用限制]

# 输出
[结构、长度和语气]

# 停止规则
[何时重试、回退、拒绝、询问或停止]
```

