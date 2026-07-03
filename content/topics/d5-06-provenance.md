---
id: d5-06
domain: 5
domain-name: Context Management & Reliability
weight: 15
title: Provenance & Uncertainty in Multi-Source Synthesis
task-statement: "5.6 Preserve information provenance and handle uncertainty in multi-source synthesis"
scenarios: [3, 6]
---

## Lesson

In a multi-agent research system, findings flow from search agents through summarization into a final synthesized report — and every compression step is a place where attribution can quietly die. A claim that entered the pipeline attached to a specific document leaves it as an unattributed assertion, and by the time a reader asks "says who?", nobody can answer. The exam's structural fix: require subagents to emit structured claim-source mappings — each claim paired with its source URL or document name, a relevant excerpt, and the publication date — and require every downstream agent to preserve and merge those mappings rather than flattening them into prose. Provenance survives only if the hand-off format forces it to.

The second tested skill is handling disagreement honestly. When two credible sources state conflicting statistics, the wrong moves are arbitrarily selecting one, averaging them, or dropping the inconvenient value. The graded behavior is to complete the analysis with both values included and the conflict explicitly annotated with source attribution, leaving reconciliation to the coordinator or a human. At the report level, the same honesty becomes structure: explicit sections separating well-established findings from contested or thinly-supported ones, so certainty claims are visible rather than implied.

Temporal context is the classic trap inside this topic. A figure from 2021 and a different figure from 2024 are not a contradiction — they are a trend. But if publication or data-collection dates were stripped during summarization, the synthesis agent sees two "conflicting" numbers and may flag a hallucinated inconsistency or discard a correct value. That is why dates are a required field in subagent structured outputs, not optional metadata.

Finally, format is part of fidelity. Financial data and schemas should be rendered as tables or structured JSON, narrative findings as prose, technical results as lists — flattening every content type into uniform paragraphs destroys the structure that made the information usable.

## Key facts

- Source attribution is lost during summarization steps when findings are compressed; unstructured hand-offs are where provenance dies.
- Subagents should output structured claim-source mappings (source URL or document name, relevant excerpt, publication date) that downstream agents must preserve.
- Conflicting statistics from credible sources are annotated with both values and both attributions — never arbitrarily selected, averaged, or silently dropped.
- Document analysis should be completed with conflicting values included and explicitly annotated, deferring reconciliation to the coordinator or a human.
- Reports should structurally separate well-established findings from contested or weakly-supported ones.
- Publication or data-collection dates are required in structured outputs; temporal differences otherwise get misread as contradictions.
- A 2021 statistic differing from a 2024 statistic is temporal progression, not a conflict to resolve.
- Render each content type natively in synthesis output (tables or JSON for data/schemas, prose for narrative, lists for technical findings) instead of uniform flattened prose.

## Exam traps

- "Pick the more credible source" or "use the average" when two credible sources disagree — the graded answer annotates the conflict with both values and attributions.
- Flagging a contradiction between figures from different years — check dates first; it's likely a trend, and the fix is requiring dates in structured outputs.
- Passing raw summarized text between agents and expecting citations to survive — only enforced claim-source mapping structures preserve attribution.
- Presenting contested and well-established findings with equal confidence in one undifferentiated report section.
