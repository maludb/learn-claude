---
id: d2-03
domain: 2
domain-name: Tool Design & MCP Integration
weight: 18
title: Tool Distribution & tool_choice
task-statement: "2.3 Distribute tools appropriately across agents and configure tool choice"
scenarios: [1, 3]
---

## Lesson

More tools do not make an agent more capable — past a small set, they make it less reliable. The exam's canonical figure: an agent with 18 tools selects among them measurably worse than one with a focused 4–5, because every added tool increases decision complexity. There is a second failure mode too: agents holding tools outside their specialization tend to misuse them. A synthesis agent handed a web-search tool starts searching instead of synthesizing. The remedy is least privilege for tools — each subagent gets only the tools its role requires, and generic tools are replaced with constrained, purpose-built alternatives.

Scoped access does not mean zero flexibility. When a subagent has a genuine high-frequency need that crosses role boundaries, the right design is a narrow, scoped tool rather than the full-powered generic one. The flagship example: a synthesis agent that constantly needs small fact checks — most of them simple — gets a scoped `verify_fact` tool, while the complex minority of verifications still route through the coordinator. Otherwise, out-of-scope needs are delegated back to the coordinator rather than solved by widening the agent's toolbox.

The other half of this task statement is the `tool_choice` parameter, and the exam expects all three modes. With `"auto"`, tool use is optional — the model may answer in plain text. With `"any"`, the model must call some tool from the list, which is how you guarantee a tool call (and therefore structured output) in an automated pipeline. Forced selection — specifying a particular tool by name — makes the model call exactly that tool, which is the mechanism for guaranteeing a specific step runs first: force the prerequisite tool, then switch back to `"auto"` for subsequent turns.

In the support-agent and research-system scenarios, watch for the recurring theme that rules which must always hold belong in tool code or configuration, not in prompt wording.

## Key facts

- Giving an agent too many tools (e.g., 18 instead of a focused 4–5) degrades tool selection reliability.
- Agents holding tools outside their specialization tend to misuse them (attention drift into out-of-role work).
- Scoped tool access is least privilege applied to tools: restrict each subagent's tool set to what its role needs.
- Replace generic tools with constrained, purpose-specific alternatives rather than sharing one broad tool everywhere.
- For high-frequency cross-role needs, provide a narrow scoped tool (e.g., a scoped `verify_fact` for a synthesis agent) and route the complex remainder through the coordinator.
- `tool_choice: "auto"` — tool use optional; the model may return plain text.
- `tool_choice: "any"` — the model must call some tool from the list; guarantees a tool call in pipelines.
- Forced tool selection (naming a specific tool) guarantees that exact tool is called — used to ensure a prerequisite step runs first, then switch to `"auto"`.
- Business rules should be enforced in tool code, not in prompt instructions — structural fixes beat prompt fixes.

## Exam traps

- "Give the subagent the full tool set so it never gets blocked" — wrong; broad access degrades selection and invites misuse. Scoped tools plus coordinator delegation is the graded pattern.
- Relying on `tool_choice: "auto"` when the scenario requires a guaranteed tool call — `"auto"` permits a plain-text reply; use `"any"` or forced selection.
- Enforcing a required tool ordering through system-prompt instructions instead of forcing the first tool via `tool_choice` — prompt wording cannot guarantee sequencing.
- Routing every small verification through the coordinator when the stem describes a high-frequency, mostly-simple need — the scoped cross-role tool is the intended answer.
