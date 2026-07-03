---
id: d5-04
domain: 5
domain-name: Context Management & Reliability
weight: 15
title: Context in Large Codebase Exploration
task-statement: "5.4 Manage context effectively in large codebase exploration"
scenarios: [2, 3]
---

## Lesson

Long exploration sessions over a big codebase have a recognizable failure signature: the agent starts giving inconsistent answers and describing "typical patterns" of how such code usually works instead of the actual classes it read an hour ago. That symptom means the working memory of your specific code has degraded under accumulated file reads, greps, and dead ends — and the fixes are architectural, not "try asking again."

The first lever is delegation. Spawn subagents to investigate specific questions — each gets its own isolated context, does the noisy reading, and returns only a compact summary — while the main agent preserves its coordination context. Because subagents start blank, seed them deliberately: summarize the key findings from one exploration phase and inject that summary into each new subagent's initial context rather than letting them rediscover everything.

The second lever is persistence outside the context window. Scratchpad files on disk record key findings — function signatures, mapping rules, dependency notes — as they are discovered; the agent (or a fresh subagent) rereads the scratchpad when a later question touches that ground, recovering high-fidelity detail that would otherwise have blurred. The same idea scales up to crash recovery: have each agent periodically export structured state (completed items, active findings) to a known location as a manifest the coordinator loads on resume, so a crash costs minutes rather than the whole run.

Within a live session, the `/compact` command reduces context usage by stripping verbose discovery logs while keeping the thread going. But when most of the accumulated context is stale — file reads from before a weekend of commits, abandoned approaches — the reliable move is to start a fresh session seeded with a dense structured summary of prior findings rather than resuming a cluttered one. Resumed stale tool results are how agents come to confidently edit line numbers that no longer exist.

## Key facts

- Context degradation symptom: in extended sessions the model gives inconsistent answers and references "typical patterns" instead of the actual code it read.
- Spawn subagents to investigate specific questions so verbose exploration output stays isolated while the main agent preserves coordination context.
- Subagents start with empty context — summarize key findings from earlier phases and inject the summary into each subagent's initial context.
- Scratchpad files persist key findings (signatures, mappings, notes) across context boundaries; agents reference them for subsequent questions.
- Structured state persistence enables crash recovery: each agent exports state to a known location as a manifest the coordinator loads on resume.
- Use `/compact` to strip verbose discovery logs and reduce context usage during extended exploration sessions.
- When prior context is largely stale, a fresh session seeded with a dense structured summary beats resuming a cluttered session — stale tool results cause hallucinated edits.
- Don't read every file upfront: build understanding incrementally so exploration output doesn't exhaust the window before analysis begins.

## Exam traps

- "Just continue in the same session" (or "use a bigger context window") when the agent has begun answering from generic patterns — the graded fixes are delegation, scratchpads, `/compact`, or a summary-seeded fresh session.
- Resuming a stale session after the codebase changed and trusting Friday's file reads — hallucinated line numbers follow; reseed a fresh session instead.
- Having subagents rediscover the codebase from scratch when the coordinator already holds phase findings — inject a findings summary into their initial context.
- Keeping all state in-context with no exported manifests, so one crash loses the entire exploration.
