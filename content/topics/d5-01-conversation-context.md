---
id: d5-01
domain: 5
domain-name: Context Management & Reliability
weight: 15
title: Conversation Context in Long Interactions
task-statement: "5.1 Manage conversation context to preserve critical information across long interactions"
scenarios: [1, 3]
---

## Lesson

The Messages API is stateless: nothing carries over between calls unless your application includes it in the next request. In a long-running interaction — a support conversation at turn 40, a research pipeline aggregating many subagent outputs — what survives is entirely determined by how you manage the history you send. Two failure mechanisms dominate the exam.

The first is progressive summarization. Each summarization pass looks reasonable in isolation, but hard facts erode: an exact refund amount becomes "a refund was discussed," an order number and promised date disappear entirely. Numbers, percentages, dates, and customer-stated expectations are precisely the details summaries blur first.

The second is the lost-in-the-middle effect. Models attend reliably to the beginning and end of a long input but process the middle poorly. Tool results make this worse because they accumulate out of proportion to their usefulness — a lookup returning 40 fields when the agent needs 2, repeated several times, buries the facts that matter in the fuzzy middle zone.

The signature fix is a case-facts block: extract durable transactional facts (IDs, amounts, dates, constraints) into a small structured block that lives outside the summarized history and is programmatically injected into every request at an attention-reliable position (the very top or very end — never the middle). The broader hybrid pattern combines three layers: structured extraction of critical data, a summary of general back-and-forth, and recent exchanges kept verbatim. Complement this by trimming verbose tool outputs to relevant fields before they enter history, placing key-findings summaries at the start of aggregated inputs, and requiring upstream agents to return structured data with metadata instead of verbose prose.

Context is also a cost surface. Prompt caching lets you set a `cache_control` breakpoint after a stable prefix (system prompt, few-shot examples); calls reusing that exact prefix within roughly five minutes pay about one tenth of the input price on the cached portion. Cache what repeats; the final user turn changes every call and is not worth caching.

## Key facts

- The API is stateless — the complete conversation history must be passed in each subsequent request, and only what you send exists for the model.
- Progressive summarization condenses numerical values, percentages, dates, and customer-stated expectations into vague summaries; each pass loses precision.
- Lost in the middle: models reliably process the beginning and end of long inputs but may omit information positioned in the middle.
- Tool results accumulate in context and consume tokens disproportionately to their relevance; trim them to relevant fields before they enter history.
- Case-facts block: extract transactional facts into a persistent structured block injected into every prompt, immune to summarization loss and middle-of-context decay.
- Hybrid preservation pattern: structured extraction of critical data + summarized general discussion + recent exchanges retained verbatim.
- Place key-findings summaries at the beginning of aggregated inputs; require subagents to include metadata (dates, source locations) in structured outputs.
- Prompt caching: a `cache_control` breakpoint caches a reusable prefix for ~5 minutes; reuse pays roughly 1/10 of the input price on the cached portion.
- Cache stable sections (system prompt, few-shot examples); do not cache the always-changing final user turn.
- Usable context is smaller than the advertised window: tool definitions and the system prompt consume budget, and attention degrades near the absolute limit.

## Exam traps

- "Summarize the whole conversation" offered as the fix for a forgotten account number or amount — summarization is lossy and silently drops IDs and numbers; the graded answer extracts durable facts into a case block.
- A pure sliding window that keeps only recent turns — it deletes critical facts stated early (the turn-1 allergy, the original order number).
- Assuming a bigger context window solves reliability — attention quality does not scale with window size, and documents near the limit still degrade.
- Options implying the API remembers prior calls — every request must carry its own history.
