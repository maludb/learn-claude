---
id: d2-01
domain: 2
domain-name: Tool Design & MCP Integration
weight: 18
title: Tool Descriptions & Interface Boundaries
task-statement: "2.1 Design effective tool interfaces with clear descriptions and boundaries"
scenarios: [1, 3, 4]
---

## Lesson

When Claude decides which tool to call, it has exactly one source of information: each tool's name, description, and input schema. There is no hidden routing layer. The description *is* the interface, which is why the exam treats a misrouted tool call as a design defect in the tool definition, not as a model failure.

A minimal description like "Retrieves customer information" invites trouble the moment a second tool covers nearby territory. If `get_customer` and `lookup_order` both carry one-line descriptions, the model chooses between them close to randomly, because their semantic footprints overlap. A strong description states the tool's purpose, its expected input formats, at least one example query, known edge cases, and — critically — an explicit boundary that names the sibling tool: something to the effect of "for a specific purchase, use the order-lookup tool; this tool holds no order data."

The exam expects you to know a remediation ladder, ordered by effort. First, enrich the descriptions: add input formats, example invocations, edge cases, and boundary statements. Second, rename tools whose names sit too close together — `analyze_content` versus `analyze_document` is a coin flip to the model no matter how they are described. Third, split a generic do-everything tool into purpose-specific tools, each with a rigid input/output contract. Fourth, audit the system prompt for keyword-sensitive instructions that collide with tool descriptions: a prompt telling the agent to "always verify external documentation" can push it toward a web-search tool even when a local search tool is the right choice, so prompts and descriptions must be reviewed together.

This topic appears constantly in the customer-support and research-system scenarios, where an agent picks the wrong one of several MCP tools. The graded answer is almost always the lowest-effort root-cause fix: improve the descriptions first, before reaching for renames, splits, or any additional machinery.

## Key facts

- Tool descriptions are the primary mechanism the model uses for tool selection; minimal descriptions lead to unreliable selection.
- Good descriptions include input formats, example queries, edge cases, and explicit boundary statements distinguishing the tool from similar alternatives.
- Ambiguous or overlapping descriptions (and near-identical names) cause misrouting between tools that cover similar ground.
- The first-step fix for tool confusion is expanding each tool's description — a low-effort, root-cause remedy.
- Renaming tools to eliminate functional overlap is the next escalation when enriched descriptions are not enough.
- Generic multi-purpose tools should be split into purpose-specific tools with defined contracts.
- System prompt wording affects tool selection: keyword-sensitive instructions can override well-written descriptions, so review prompts and descriptions together.
- A useful description template: what the tool does, when to use it over its siblings, an example invocation with realistic arguments, and the error conditions it can return.

## Exam traps

- Adding few-shot examples or building a routing classifier to fix tool confusion — both are over-engineered distractors; the root-cause fix is better descriptions.
- Assuming the model uses anything beyond name, description, and input schema to choose a tool — there is no other selection signal.
- Fixing only the tool descriptions while ignoring a system prompt whose keywords steer the agent toward the wrong tool.
- Jumping straight to splitting or renaming tools when the question asks for the best *first* step — description enrichment comes before structural changes.
