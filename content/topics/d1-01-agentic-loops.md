---
id: d1-01
domain: 1
domain-name: Agentic Architecture & Orchestration
weight: 27
title: Agentic Loops
task-statement: "1.1 Design and implement agentic loops for autonomous task execution"
scenarios: [1, 3, 4]
---

## Lesson

Claude itself is stateless: it does not remember previous API calls, does not run loops on Anthropic's side, and does not execute tools. An agent exists because *your code* wraps the Messages API in a loop. Each cycle works the same way: you send the conversation history (plus a `tools` list), the model responds, and your code inspects the `stop_reason` field on the response. That single field drives all control flow. If `stop_reason` is `"tool_use"`, the model is asking you to run a tool — you pull the tool name and arguments off the response, execute the tool locally, append the result to the conversation history as a tool result message, and call the API again with the updated history. If `stop_reason` is `"end_turn"`, the model has finished and the loop exits.

Appending tool results back into history is what makes the loop work. The model has no memory outside the conversation, so if you execute a tool but never return the result, the model cannot learn what happened and will typically retry the same call. Equally important: what the agent does *next* is decided by the model reasoning over the updated conversation — not by a pre-configured decision tree or hardcoded routing in your application code. That model-driven decision-making is the defining property of an agentic loop.

The exam cares because this loop underlies every Claude surface — the Agent SDK, Claude Code, and anything you build on the raw API — and because the official guide names specific termination anti-patterns. Expect questions showing a loop with one step missing (inspect, execute, or append) and asking you to name the broken step, and questions offering tempting but wrong ways to decide when the agent is done.

## Key facts

- Loop lifecycle: send request → inspect `stop_reason` → execute requested tools → return results into the conversation → repeat.
- `stop_reason: "tool_use"` means the model is requesting tool execution; `stop_reason: "end_turn"` means the model is finished and the loop should exit.
- Tool results must be appended to the conversation history so the model can reason about its next action; the model is stateless between API calls.
- If you skip the inspect step, the agent goes silent after one tool call; if you skip the append step, the model never sees the result and retries the same tool.
- The next action is chosen by model-driven decision-making over the accumulated context, not by pre-configured decision trees or hardcoded routes.
- The model can emit conversational text *alongside* a `tool_use` stop reason — the presence of assistant text is never a completion signal.
- A hard iteration cap is acceptable only as a fail-safe against runaway loops; it must never be the primary stop mechanism.
- Official anti-patterns: parsing natural-language phrases ("I'm done", "task complete") for termination; arbitrary iteration caps as the primary stop; checking assistant text as a completion indicator.

## Exam traps

- Any option that terminates the loop by regex/string-matching the assistant's text ("task complete") is wrong — the model may say "finished step one, moving to step two" and the loop breaks mid-task.
- "Stop after N iterations" offered as the loop's control mechanism is wrong; `end_turn` drives control flow, caps are only a safety net.
- Options where a decision tree or hardcoded route determines the next tool call are wrong — the correct answer is that tool results enter the conversation and the model reasons about what to do next.
- Code-snippet questions with one loop step missing: name the dropped step (inspect `stop_reason`, execute the tool, or append the result) rather than a plausible-sounding unrelated fix.
