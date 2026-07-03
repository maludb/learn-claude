---
id: d2-02
domain: 2
domain-name: Tool Design & MCP Integration
weight: 18
title: Structured Error Responses for MCP Tools
task-statement: "2.2 Implement structured error responses for MCP tools"
scenarios: [1, 3]
---

## Lesson

When a tool fails, the agent has to decide what to do next: retry, fix its input, explain a policy to the user, or escalate. A bare "operation failed" string makes that decision impossible — every failure looks identical, so the agent either gives up or burns turns retrying something that can never succeed. Worse, a plain-text error tends to make the model assume *it* made a mistake, so it loops on the same doomed call with slightly different arguments.

The fix is structured error metadata. MCP signals tool failure through the `isError` flag on the tool result, and a well-designed tool pairs that flag with an error category, an `isRetryable` boolean, and a human-readable description. The exam expects you to distinguish four error classes: transient errors (network timeout, 503) are retryable and a subagent should recover from them locally without escalating; validation errors (malformed ID) mean the input must be fixed before retrying; business errors (refund outside the return window) are never retryable — return `retriable: false` plus a customer-friendly explanation so the agent stops retrying and explains the policy instead; permission errors call for escalation.

MCP also draws a protocol-level line you must know. A malformed request — say, a missing required parameter — means the tool never actually ran, and it is reported as a JSON-RPC protocol error. A failure that occurs *after* successful invocation, like an external API returning 404 or 503, is returned as a tool result with `is_error: true` so the model can see it and react.

Finally, an error is not the same thing as an empty answer. A search that runs successfully and finds zero matches is a valid empty result. Reporting it as a failure triggers pointless retries with new parameters; conflating the two the other way hides real access failures and produces silent data gaps. This distinction shows up hard in the support-agent and research-system scenarios.

## Key facts

- MCP communicates tool failure to the agent via the `isError` flag pattern on tool results.
- Structured error metadata should include an `errorCategory`, an `isRetryable` boolean, and a human-readable description.
- Four error classes: transient (retryable), validation (fix the input), business (not retryable), permission (escalate).
- Business rule violations should return a `retriable: false` flag plus a customer-friendly explanation, so the agent explains the policy rather than looping.
- Uniform, undifferentiated error responses prevent the agent from making appropriate recovery decisions.
- Subagents should recover locally from transient failures rather than escalating every timeout to the coordinator.
- A malformed request (tool never ran) is a JSON-RPC protocol error; a post-invocation external failure (404, 503) is a tool result with `is_error: true`.
- Zero results from a successful query is a valid empty result, not an access failure — the two must be reported distinguishably.

## Exam traps

- Options that return plain-text or generic error messages ("operation failed") — they hide the retry/abandon/escalate signal and cause wasted retry turns.
- Treating a business error as retryable: the agent wastes multiple turns retrying a policy violation that can never succeed; the graded fix is `retriable: false` with an explanation.
- Reporting a malformed request as an `is_error` tool result (or a downstream 404/503 as a protocol error) — the JSON-RPC vs. tool-result boundary is whether the tool actually executed.
- Flagging an empty search result as an error (causes endless retries) or, inversely, marking an access failure as a successful empty result (causes silent data gaps).
