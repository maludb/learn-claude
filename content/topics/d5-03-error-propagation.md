---
id: d5-03
domain: 5
domain-name: Context Management & Reliability
weight: 15
title: Error Propagation in Multi-Agent Systems
task-statement: "5.3 Implement error propagation strategies across multi-agent systems"
scenarios: [1, 3]
---

## Lesson

In a coordinator/subagent system, what a failing subagent reports upward decides whether the coordinator can recover intelligently or is left blind. The exam's model answer, taken from a scenario where a web-search subagent times out: return structured error context containing the failure type, the exact query that was attempted, any partial results already gathered, and alternative approaches worth trying. With that package the coordinator can retry with a different query, switch sources, or proceed with partial data while honestly annotating the gap.

Three anti-patterns bracket the correct behavior. A generic status like "search unavailable" hides everything the coordinator needs to choose a recovery path. Silently suppressing the error — returning empty results marked as success — is worse: the workflow continues and the final report ships with invisible holes. And letting a raw exception propagate and kill the entire run turns one recoverable failure into total loss. Between "hide it" and "crash everything" sits the graded answer: report it, structured.

Recovery should also happen at the right layer. Subagents handle transient failures (a network timeout) locally with a retry, without involving the coordinator; only errors they cannot resolve get propagated. This layering depends on a distinction Domain 5 tests repeatedly: an access failure (a timeout, requiring a retry decision) is not the same thing as a valid empty result. A search that succeeds and finds zero matches is a legitimate answer — labeling it an error triggers pointless retry loops, while labeling a real failure as "no results" creates silent data gaps.

Finally, honesty must survive synthesis. When some inputs failed or were partial, the synthesis output should carry coverage annotations distinguishing well-supported findings from areas where evidence is missing. When one subagent among several fails midway, the correct recovery is a targeted retry of only the failed subagent — siblings may already have committed side effects that must not be repeated. Honest uncertainty beats false completeness.

## Key facts

- Structured error context — failure type, attempted query, partial results, and alternative approaches — enables intelligent coordinator recovery.
- Generic error statuses ("operation failed", "search unavailable") hide the context the coordinator needs to choose a recovery path.
- Silently suppressing errors and terminating the whole workflow on a single failure are both anti-patterns; report the failure in structured form instead.
- Subagents implement local recovery for transient failures only (e.g., retrying a timeout) and propagate only errors they cannot resolve.
- Distinguish access failures (timeouts needing retry decisions) from valid empty results — zero matches from a successful search is a result, not an error.
- Conflating empty results with errors causes endless retries; conflating errors with empty results causes silent data gaps in the final output.
- Synthesis output should include coverage annotations marking which findings are well supported and where the gaps are.
- When one subagent fails partway, retry only the failed subagent — successful siblings may have side effects that must not be repeated.

## Exam traps

- A subagent returning a bare "search failed" or empty success — the graded answer always names the four-part structured error context (failure type, what was attempted, partial results, alternatives).
- Treating zero search results as a failure to retry with new parameters — a valid empty result is not an error.
- Rerunning every subagent after one fails — the blanket retry repeats side effects; retry only the failed one.
- Halting the entire workflow (or shipping the report silently incomplete) after a single recoverable subagent failure — proceed with partials and annotate coverage honestly.
