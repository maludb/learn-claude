---
id: d4-03
domain: 4
domain-name: Prompt Engineering & Structured Output
weight: 20
title: Structured Output via Tool Use & JSON Schemas
task-statement: "4.3 Enforce structured output using tool use and JSON schemas"
scenarios: [5, 6]
---

## Lesson

Writing "respond only with valid JSON" in a prompt is the naive approach, and it fails in production: the model usually complies, then occasionally prepends "Sure, here is your JSON" or wraps the payload in markdown fences, and the parser explodes. The reliable approach is tool use. Define a tool whose input schema *is* your desired output shape, pass it in the request, and make the model call it. The tool does not need to do anything — the model filling in the tool's arguments is the structured output, and the API enforces conformance to the schema. Claude is trained heavily against tool schemas, so compliance is far higher than any free-text format instruction can achieve.

Controlling the call is the `tool_choice` parameter, and the exam tests all three modes. With `"auto"` the model decides — it may still answer in plain text, so this does not guarantee structure. With `"any"` the model must call *some* tool from the list; use it when structured output must be guaranteed but the right schema depends on the input, such as a pipeline receiving unknown document types with one extraction tool per type. Forcing a specific tool — `tool_choice: {"type": "tool", "name": "extract_metadata"}` — guarantees that exact tool runs, which is how you ensure a particular extraction happens first before loosening back to `"auto"`.

Know the limit: strict schemas eliminate *syntax* errors — unbalanced brackets, trailing commas, conversational wrappers — but not *semantic* errors. An order total can still land in the wrong field, and line items can still fail to sum. Those require validation (topic 4.4).

Schema design itself prevents hallucination. A required field forces the model to write something even when the source contains nothing, so it fabricates a value to satisfy the schema; fields the source may legitimately lack must be optional or nullable. Give enums an "unclear" value for ambiguous cases and an "other" value paired with a free-text detail field for categories you did not anticipate. Finally, put normalization rules (date formats, currency handling) in the prompt alongside the schema — the schema constrains shape, not conventions.

## Key facts

- Tool use with JSON schemas is the most reliable approach for guaranteed schema-compliant structured output; plain-text JSON requests get conversational preambles and markdown wrapping.
- `tool_choice: "auto"` — the model may return plain text; `"any"` — the model must call some tool; forced — the model must call the named tool.
- Use `"any"` to guarantee structured output when the correct schema depends on the input (e.g., unknown document types).
- Force a specific tool with `tool_choice: {"type": "tool", "name": "extract_metadata"}` to ensure a particular extraction runs first.
- Strict schemas via tool use eliminate syntax errors but do not prevent semantic errors (wrong values, sums that do not reconcile).
- Required fields force fabrication when the source lacks the data — design fields as optional/nullable when documents may not contain them.
- Extensible enums: include "unclear" for ambiguous cases and "other" plus a free-text detail field for unanticipated categories.
- Include format normalization rules in the prompt alongside the strict output schema.

## Exam traps

- "Add 'respond only with valid JSON' to the prompt" offered as the most reliable approach — tool use with a schema is the credited answer.
- Assuming schema enforcement guarantees correct values — semantic errors survive; only syntax errors are eliminated.
- Marking every field required "for completeness" — required fields on absent data cause fabricated values.
- Confusing `"any"` with forced selection — `"any"` guarantees a tool call but not *which* tool; only forced selection pins the specific tool.
