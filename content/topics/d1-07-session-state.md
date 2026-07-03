---
id: d1-07
domain: 1
domain-name: Agentic Architecture & Orchestration
weight: 27
title: Session State, Resumption & Forking
task-statement: "1.7 Manage session state, resumption, and forking"
scenarios: [3, 4]
---

## Lesson

Agent sessions accumulate state — conversation history, tool results, discovered facts — and this task statement tests the three ways to manage it across work boundaries: resume, fork, or start fresh.

Resumption picks an existing session back up with its full context intact, via `--resume <session-name>`. It is the right call when the prior context is still mostly valid: the agent keeps everything it learned and continues without re-exploration. When resuming after changes, tell the agent explicitly which files or facts changed so it re-analyzes only those targets instead of trusting everything wholesale.

Forking, via `fork_session`, branches a new session off an existing one so you can explore divergent approaches from a shared baseline. The pattern: run one expensive shared analysis once, then fork the session per alternative — each branch inherits the baseline and diverges independently, and no branch pollutes the others. Comparing two migration strategies from one codebase analysis is the canonical use; re-computing the baseline per alternative is the wasteful distractor.

The third option is deliberately *not* resuming. Session state goes stale: a session's history is full of file reads, schemas, and tool results that were true when captured. If the underlying reality has changed — the codebase was refactored over the weekend — a resumed agent reasons confidently from outdated data, hallucinating line numbers and editing code that no longer exists. The tested judgment: when prior tool results are largely stale, prefer starting a fresh session seeded with a structured summary of the prior findings over resuming the cluttered session. The summary carries forward the durable conclusions; the fresh session re-reads reality as it is now. Choosing between "resume, fork, or fresh-with-summary" based on how valid the old context still is — that is the exam question.

## Key facts

- Sessions persist state — conversation history, tool results, findings — and can be resumed rather than rebuilt.
- Resumption uses `--resume <session-name>` and is appropriate when prior context remains mostly valid.
- When resuming after changes, explicitly identify what changed so the agent performs targeted re-analysis instead of trusting stale results.
- `fork_session` branches divergent explorations from a shared baseline, so expensive shared analysis is computed once and inherited by every branch.
- Forked branches are independent — exploring alternative approaches in parallel without cross-contamination or re-computing the baseline.
- Stale tool results are the key hazard of resumption: old file reads and schemas make the agent reason confidently about a reality that no longer exists.
- When prior tool results are largely stale, prefer a fresh session seeded with a structured summary of prior findings over resuming the old session.

## Exam traps

- Resuming a session whose tool results are stale because "the context is valuable" — the graded answer is a fresh session seeded with a structured summary of the findings.
- Re-running the expensive shared analysis for each alternative approach instead of computing it once and using `fork_session` to branch.
- Treating fork and resume as interchangeable: resume continues one timeline; fork creates divergent branches from a shared baseline.
- Assuming a resumed agent automatically detects that the environment changed — stale results are trusted unless you explicitly direct re-analysis or start fresh.
