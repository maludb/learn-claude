# Domain 5: Context Management & Reliability — Question Bank

### Q d5-01-q01
topic: d5-01
scenario: Customer Support Resolution Agent
**Stem:** A developer building the support agent notices that at turn 25 the agent no longer knows the order number the customer gave at turn 2, even though the previous API call "went fine." They ask why the API "forgot." What is the accurate explanation?
- A) The API retains conversation state server-side for about five minutes, and this conversation exceeded that retention window
- B) The system prompt persists between calls but user turns do not, so early user-provided details are dropped automatically
- C) The Messages API is stateless, so the application must be sending a truncated history
- D) Conversation state is stored per API key, and a key rotation during the session cleared the stored history
**Answer:** C
**Explanation:** The API is stateless: each request carries its own complete history, so a missing fact means the application stopped sending it. A confuses prompt caching's ~5-minute prefix reuse with server-side memory, which does not exist. B is wrong because nothing persists automatically between calls, not even the system prompt. D invents per-key session storage that the API does not provide.

### Q d5-01-q02
topic: d5-01
scenario: Customer Support Resolution Agent
**Stem:** To control token growth, a support agent summarizes older turns every ten exchanges. After three summarization passes, the agent tells a customer "a refund was discussed" but can no longer state the exact refund amount or the promised delivery date. What change best prevents this class of loss?
- A) Extract durable transactional facts into a structured case-facts block kept outside the summarized history and injected into every request
- B) Increase the target length of each summary so that more of the original detail survives every summarization pass
- C) Add an instruction to the summarization prompt telling the model to be extra careful with numbers, then re-summarize from the original transcript
- D) Reduce summarization frequency to every twenty exchanges so fewer lossy passes occur over the conversation's lifetime
**Answer:** A
**Explanation:** A case-facts block keeps hard facts out of the lossy summarization path entirely and pins them at an attention-reliable position. B still passes exact values through repeated lossy compression, only more slowly. C relies on prompt-level care to fix a structural loss mechanism, and precision still erodes across passes. D merely delays the erosion; the numbers and dates still eventually blur.

### Q d5-01-q03
topic: d5-01
scenario: Multi-Agent Research System
**Stem:** A coordinator concatenates ten subagents' verbose outputs into one long synthesis prompt. Reviewers notice the final report consistently omits findings from subagents whose output landed in the middle of that prompt, while findings near the start and end are covered well. What is the best structural fix?
- A) Randomize the order of subagent outputs on every synthesis call so no single subagent is systematically disadvantaged
- B) Add an instruction to the synthesis prompt telling the model to give equal weight to every section of the input
- C) Switch to a model with a larger advertised context window so the middle of the input falls under less pressure
- D) Put a key-findings summary at the start of the aggregated input and require trimmed, structured subagent output
**Answer:** D
**Explanation:** Lost-in-the-middle is positional: putting critical findings at an attention-reliable position and shrinking the noise volume addresses the mechanism directly. A just rotates which findings get lost rather than preventing loss. B asks the model to override an attention characteristic that instructions do not reliably fix. C misunderstands the effect — attention quality does not scale with window size, so a bigger window keeps the same middle-zone weakness.

### Q d5-01-q04
topic: d5-01
scenario: Customer Support Resolution Agent
**Stem:** The support agent's `lookup_order` tool returns roughly 40 fields per call, and multi-issue conversations involve several lookups. By turn 30, tool results dominate the context and the agent starts missing customer-stated details. What is the best remedy?
- A) Delete all tool results from history immediately after each turn so they never accumulate
- B) Trim each tool result to the handful of fields relevant to the current issue before it enters the conversation history
- C) Set a `cache_control` breakpoint over the tool results so their token cost is reduced on subsequent calls
- D) Summarize the entire conversation, including the tool results, more frequently as the token count grows
**Answer:** B
**Explanation:** Tool results consume tokens out of proportion to their usefulness; trimming to relevant fields keeps needed facts while removing the bulk that buries them. A discards data the agent may still need for follow-up questions in the same case. C is the wrong layer — caching reduces price on a stable prefix, not the attention burden or token footprint inside the window. D applies lossy summarization to exactly the transactional details that summaries blur first.

### Q d5-01-q05
topic: d5-01
scenario: Multi-Agent Research System
**Stem:** A research coordinator sends the same 8,000-token system prompt and few-shot examples on every subagent call, followed by a task instruction that differs per call. The team wants to cut input costs with prompt caching. Which approach uses the feature correctly?
- A) Place a `cache_control` breakpoint after the stable system prompt and few-shot examples
- B) Cache the entire prompt including the final task instruction so every token in every call is discounted
- C) Warm the cache once each morning, since cached prefixes persist for the rest of the day once written
- D) Enable caching to expand the effective context window, allowing longer subagent outputs at the same attention quality
**Answer:** A
**Explanation:** Caching pays off on a byte-identical stable prefix reused within the ~5-minute window — exactly the system prompt plus few-shot block — cutting the cached portion to roughly one tenth of the input price. B fails because the changing final instruction breaks prefix identity, so those tokens never hit cache. C is wrong on lifetime — the cache lasts roughly five minutes, not a day. D confuses cost reduction with capacity: caching changes price, not window size or attention behavior.

### Q d5-02-q01
topic: d5-02
scenario: Customer Support Resolution Agent
**Stem:** A team is writing the escalation section of their support agent's system prompt and wants to list only conditions that genuinely warrant a handoff to a human. Which of the following is a valid escalation trigger?
- A) The customer's messages show strongly negative sentiment across two consecutive turns
- B) The model reports its own confidence in the proposed resolution as below 60%
- C) The conversation has exceeded fifteen turns without the customer confirming resolution
- D) The documented policy is silent on the customer's situation, so resolving it would require the agent to invent policy
**Answer:** D
**Explanation:** A policy gap is one of the three canonical triggers — an agent must never fill a policy silence with its own judgment. A fails because sentiment does not track case complexity; a furious customer with a simple in-policy issue should get an acknowledgment and a resolution. B fails because self-reported confidence is poorly calibrated, and worst on exactly the hard cases. C is an arbitrary length proxy — long conversations can be making steady progress, and short ones can be stuck.

### Q d5-02-q02
topic: d5-02
scenario: Customer Support Resolution Agent
**Stem:** Three turns in, a customer writes "just get me a real person." The agent has already identified the issue as a duplicate charge that its `process_refund` tool can fix within policy in under a minute. What should the agent do?
- A) Explain that the issue is simple, process the refund, and then offer a human follow-up if the customer is still unsatisfied
- B) Transfer immediately, passing the human a structured handoff with the customer ID, root cause, and recommended action
- C) Ask the customer why they want a human, in case the underlying concern is something the agent can address directly
- D) Attempt the refund first and transfer only if the tool call fails, since first-contact resolution is the team's primary metric
**Answer:** B
**Explanation:** An explicit request for a human is honored immediately — investigating or fixing first disrespects the request — and the handoff should carry structured context so the human does not cold-start. A and D both make the customer wait through an attempted resolution they explicitly declined. C interrogates the request instead of honoring it, which delays the transfer and adds friction.

### Q d5-02-q03
topic: d5-02
scenario: Customer Support Resolution Agent
**Stem:** A deployed support agent achieves 55% first-contact resolution against an 80% target. Transcript review shows it transfers routine password resets to humans while attempting to resolve complex policy-exception refunds on its own. What is the best fix?
- A) Add a self-reported confidence score to each response and escalate whenever the score falls below a tuned threshold
- B) Train a lightweight sentiment classifier on past transcripts and escalate conversations the classifier flags as difficult
- C) Add explicit escalation criteria to the system prompt, with few-shot examples of cases to escalate and cases to resolve
- D) Route every refund-related case to humans and keep only informational queries with the agent until resolution rates improve
**Answer:** C
**Explanation:** The failure is miscalibrated escalation judgment, and the graded fix is explicit criteria plus contrasting examples in the system prompt. A relies on self-reported confidence, which is poorly calibrated and most overconfident on hard cases. B uses sentiment as a proxy for difficulty, and sentiment does not correlate with case complexity. D abandons a large in-policy workload the agent can handle, moving the system further from the 80% target.

### Q d5-02-q04
topic: d5-02
scenario: Customer Support Resolution Agent
**Stem:** During identity verification, `get_customer` returns two records matching the caller's name and postal code. The agent needs to look up an order and possibly issue a refund. How should it proceed?
- A) Ask the customer for an additional identifier, such as the email address or order number on the account, and re-query
- B) Select the record with the most recent account activity, since the caller is most likely the active account holder
- C) Escalate to a human immediately, because ambiguous identity resolution is outside the agent's competence
- D) Continue with both records in parallel and let the order lookup disambiguate which account the caller means
**Answer:** A
**Explanation:** With multiple matches the rule is never guess — request another identifier and resolve the ambiguity before acting. B is heuristic selection, which risks operating on (and refunding to) the wrong person's account. C over-escalates a situation the agent can resolve with one clarifying question. D proceeds on unverified identity and could expose one customer's order details to another.

### Q d5-02-q05
topic: d5-02
scenario: Customer Support Resolution Agent
**Stem:** A customer opens with an angry message about a late package. The order lookup shows a straightforward in-policy remedy: reship at no charge. The agent's escalation instructions list the standard triggers. Which response best balances customer experience against escalation discipline?
- A) Escalate to a human, since visible anger this early predicts a difficult interaction the agent should not attempt
- B) Offer a goodwill credit above the documented remedy to defuse the anger before processing the reshipment
- C) Process the reshipment silently and keep the reply brief, since engaging with the emotion may escalate it
- D) Acknowledge the frustration explicitly, then resolve the issue with the in-policy reshipment in the same reply
**Answer:** D
**Explanation:** Sentiment is not an escalation trigger; the correct pattern for a frustrated customer with a simple in-policy issue is acknowledge-and-resolve. A escalates on sentiment, an unreliable proxy that wastes human capacity on an easy case. B invents compensation beyond documented policy, which is exactly the policy-gap behavior an agent must avoid. C resolves the mechanics but ignores the customer's stated frustration, degrading the experience the acknowledgment step exists to protect.

### Q d5-03-q01
topic: d5-03
scenario: Multi-Agent Research System
**Stem:** A web-search subagent in a research pipeline hits a provider timeout partway through its assignment after collecting some results. What should it return to the coordinator?
- A) An empty result set with a success status, so the pipeline continues without interruption
- B) A structured error report with the failure type, query attempted, partial results, and suggested alternatives
- C) A concise status string such as "search unavailable" so the coordinator's parsing logic stays simple
- D) Nothing — it should raise the exception so the whole run halts and an operator can inspect the failure state directly
**Answer:** B
**Explanation:** The four-part structured error context is what lets the coordinator retry differently, switch sources, or proceed with partials while annotating the gap. A silently suppresses the failure, shipping a report with invisible holes. C hides everything the coordinator needs to choose a recovery path behind a generic status. D turns one recoverable failure into loss of the entire run.

### Q d5-03-q02
topic: d5-03
scenario: Multi-Agent Research System
**Stem:** A search subagent completes normally but finds zero documents matching its assigned query about a niche regulation. The coordinator's error handler is about to classify this as a failure and schedule a retry with modified parameters. Why is that classification wrong?
- A) Retries should always be handled inside the subagent, so the coordinator classifying anything is a layering violation
- B) Zero results should be escalated to a human researcher rather than retried, since automation cannot judge relevance
- C) A search that succeeds and finds zero matches is a legitimate result, not an error
- D) The subagent should have broadened its own query until it found at least one match before reporting back
**Answer:** C
**Explanation:** The access-failure-versus-empty-result distinction is central: zero matches from a successful search is a valid answer, and mislabeling it as an error causes endless retries. A overstates the layering rule — subagents retry transient failures locally, but the coordinator legitimately makes recovery decisions for propagated errors. B escalates a normal outcome that needs no human. D pressures the subagent to manufacture matches, distorting the finding that nothing relevant exists.

### Q d5-03-q03
topic: d5-03
scenario: Customer Support Resolution Agent
**Stem:** A support coordinator decomposes a multi-issue complaint and spawns three parallel subagents: one processes a refund, one updates the shipping address, and one drafts a goodwill message. The address-update subagent fails on an unresolvable API error; the refund subagent has already completed its `process_refund` call. What is the correct recovery?
- A) Rerun all three subagents from the top so the workflow state is guaranteed consistent
- B) Abort the whole workflow and hand the customer to a human with the raw transcript
- C) Skip the address update and finish the case, since two of three tasks succeeded
- D) Retry only the failed address-update subagent, leaving the completed siblings untouched
**Answer:** D
**Explanation:** Targeted retry of only the failed subagent is required because successful siblings have committed side effects — rerunning them would issue a second refund. A repeats the refund, a concrete duplicated side effect. B discards recoverable work and violates structured-handoff practice by passing a raw transcript. C silently drops a task the customer asked for, leaving the address wrong without anyone knowing.

### Q d5-03-q04
topic: d5-03
scenario: Multi-Agent Research System
**Stem:** An architect is deciding where retry logic for transient network timeouts should live in a coordinator/subagent research system. Which placement follows the correct error-handling layering?
- A) Subagents retry transient failures like timeouts locally and propagate upward only the errors they cannot resolve themselves
- B) All errors, including transient timeouts, propagate to the coordinator so recovery decisions are centralized and observable in one place
- C) A dedicated error-handling subagent receives every failure from its siblings and decides the recovery strategy for each
- D) Subagents absorb all errors silently and return whatever partial data they have, keeping the coordinator's logic simple
**Answer:** A
**Explanation:** The layering rule is local recovery for transient failures, propagation only for unresolvable ones — the coordinator should not be interrupted for a retryable blip. B floods the coordinator with noise it cannot act on better than the subagent that hit the timeout. C adds a peer-to-peer error channel, breaking hub-and-spoke routing through the coordinator. D is silent suppression, which converts failures into invisible data gaps.

### Q d5-03-q05
topic: d5-03
scenario: Multi-Agent Research System
**Stem:** Two of five research subagents have failed permanently after local retries, and the stakeholder deadline for the synthesized report is in an hour. The other three returned solid findings. What should the coordinator do?
- A) Rerun the full five-subagent pipeline once more, since a clean run may still complete before the deadline
- B) Deliver the report built from the three successful streams, presented as complete so stakeholders are not distracted by pipeline internals
- C) Synthesize the three successful streams now, with coverage annotations marking where evidence is missing
- D) Hold the report until the two failed streams can be repaired, since an incomplete analysis is worse than a late one
**Answer:** C
**Explanation:** Honest partial delivery — proceed with what succeeded and annotate coverage gaps explicitly — beats both false completeness and total delay. A repeats work in the three healthy streams and gambles the deadline on an unchanged failure cause. B ships silent holes; readers will treat missing areas as investigated and empty. D turns a recoverable partial outcome into a missed deadline when annotated partials would serve the decision.

### Q d5-04-q01
topic: d5-04
scenario: Code Generation with Claude Code
**Stem:** Three hours into a refactoring session across a large monorepo, Claude Code starts describing how "repository classes typically handle caching" instead of citing the actual `CacheRepository` implementation it read earlier, and its answers about the same module contradict each other. What does this symptom indicate, and what is the right response?
- A) The model is hallucinating due to sampling randomness — set temperature to zero and re-ask the questions
- B) The context has degraded under accumulated file reads and dead ends — the fix is architectural: delegate, compact, or reseed a fresh session
- C) The codebase exceeds what the model can reason about — read every relevant file again at the start of each new question
- D) The session needs a larger context window — switch to a model with a bigger window and continue in place, since extra capacity restores recall of earlier reads
**Answer:** B
**Explanation:** Generic-pattern answers plus inconsistency is the signature of context degradation, and the graded fixes are structural (subagent delegation, scratchpads, /compact, or a summary-seeded fresh session). A misattributes a context problem to sampling; determinism does not restore blurred specifics. C re-floods the window with reads, accelerating the same degradation. D assumes window size fixes attention quality, which it does not.

### Q d5-04-q02
topic: d5-04
scenario: Code Generation with Claude Code
**Stem:** On Friday an engineer ended a long Claude Code session full of file reads and greps mid-migration. Over the weekend, teammates merged forty commits touching the same modules. Monday morning, how should the engineer continue the work?
- A) Resume the Friday session with `--resume` so none of the accumulated understanding is lost
- B) Run `/compact` on the resumed session first, then continue, since compaction removes the outdated portions
- C) Resume the session but instruct the agent to re-read any file before editing it, keeping the old context as background
- D) Start a fresh session seeded with a dense structured summary of Friday's findings, letting current file reads rebuild the details
**Answer:** D
**Explanation:** Most of the accumulated context is now stale, and resumed stale tool results are how agents confidently edit line numbers that no longer exist — a fresh session seeded with a structured summary is the reliable move. A carries forty commits' worth of wrong file contents forward as trusted context. B misunderstands /compact, which strips verbosity but cannot tell current reads from outdated ones. C keeps contradictory old reads in context, inviting the model to mix Friday's code with Monday's.

### Q d5-04-q03
topic: d5-04
scenario: Multi-Agent Research System
**Stem:** A coordinator has finished phase one of a codebase investigation and holds a rich picture of the module boundaries. For phase two it will spawn several analysis subagents. How should the phase-one knowledge reach them?
- A) Summarize the key phase-one findings and inject that summary into each subagent's initial prompt
- B) No transfer step is needed — subagents spawned by the coordinator inherit its conversation history automatically
- C) Let each subagent rediscover the codebase independently so its conclusions are not biased by the coordinator's framing
- D) Paste the coordinator's full phase-one transcript, including every file read, into each subagent's prompt for maximum fidelity
**Answer:** A
**Explanation:** Subagents start blank — context must be explicitly passed — and a deliberate findings summary is the efficient seed. B is false: there is no automatic inheritance or shared memory between coordinator and subagents. C burns each subagent's window on redundant rediscovery the coordinator already paid for. D transfers the noise along with the signal, front-loading each subagent with the verbose reads that degrade context in the first place.

### Q d5-04-q04
topic: d5-04
scenario: Code Generation with Claude Code
**Stem:** A team runs a multi-agent overnight job that explores and annotates a large legacy codebase. Twice this month the container crashed at around 3 a.m. and the entire night's exploration was lost. What practice prevents that loss?
- A) Commit the working tree to git after each agent action so the repository always reflects the latest exploration
- B) Keep each agent's findings in its own context window and extend the job timeout so crashes become less likely
- C) Have each agent periodically export structured state to a manifest that the coordinator loads on resume
- D) Rely on session resumption after restart, since the harness can reopen each agent's previous conversation
**Answer:** C
**Explanation:** Periodic structured-state manifests turn a crash into a minutes-long resume instead of a lost run. A captures code changes but not the exploration findings — signatures, mappings, notes — which live outside the working tree. B leaves all state in volatile context, which is exactly what a crash destroys. D depends on the crashed process's sessions surviving intact and still leaves no coordinator-readable record of overall progress.

### Q d5-04-q05
topic: d5-04
scenario: Code Generation with Claude Code
**Stem:** Mid-session, a Claude Code context is nearly full — mostly verbose grep output and file listings from earlier discovery — but every finding still reflects the current state of the repository and the agent is actively mid-task. What is the best next step?
- A) Start a fresh session immediately, since a nearly full context is unreliable regardless of freshness
- B) Run `/compact` to strip the verbose discovery logs while keeping the live thread and its current findings
- C) Manually delete the oldest half of the conversation, since age is the best proxy for irrelevance
- D) Continue without intervention — the window has not actually overflowed yet, so nothing is lost
**Answer:** B
**Explanation:** When accumulated context is bulky but still current, /compact is the fitted tool: it reduces usage by stripping verbosity without abandoning the in-flight thread. A applies the fresh-session remedy meant for stale context, paying an unnecessary reseeding cost mid-task. C deletes by age rather than relevance, risking the early findings the task still depends on. D lets the session run into the degradation zone near the limit, where attention quality falls before the hard cutoff.

### Q d5-05-q01
topic: d5-05
scenario: Structured Data Extraction
**Stem:** An invoice-extraction pipeline reports 97% overall accuracy on the validation run, and the product owner wants to auto-approve everything above a confidence cutoff starting Monday. What must the team verify first?
- A) Accuracy broken down by document type and by field, since an aggregate figure can hide a segment performing far worse than the average
- B) That the few-shot examples in the extraction prompt cover every field, since better prompting will lift the 97% before launch
- C) That the confidence cutoff is at least 99%, since a stricter threshold guarantees the automated lane is safe
- D) That the model version is pinned, since accuracy figures are only meaningful against a frozen model
**Answer:** A
**Explanation:** The aggregate-metric hazard is the tested point: 97% overall can coexist with 60% on a rare, business-critical document type, so segment-level validation must precede automation. B improves the pipeline but does not answer whether any segment is failing behind the average. C assumes uncalibrated raw scores map to safety, which they do not. D is sound hygiene but irrelevant to whether the current figure conceals a weak segment.

### Q d5-05-q02
topic: d5-05
scenario: Structured Data Extraction
**Stem:** Six months after launch, only low-confidence extractions get human review; the high-confidence lane flows straight to the database. An auditor asks how the team would notice if the model developed a new pattern of confident but wrong extractions. What is the correct mechanism?
- A) It is unnecessary — high confidence means the calibration already performed at launch continues to guarantee low error
- B) Compare the outputs of two different models and flag disagreements, since independent agreement implies correctness
- C) Tighten the review threshold so more borderline extractions receive human eyes
- D) Continuously pull a stratified random sample from the high-confidence stream and measure its real error rate against human review
**Answer:** D
**Explanation:** Errors in an unreviewed lane are invisible by construction, and ongoing stratified random sampling is the only mechanism that detects a new class of confident hallucination after it appears. A assumes launch-time calibration holds forever, which drift defeats. B adds cost and still misses correlated errors both models share, and it is not the graded audit mechanism. C reviews more borderline cases but never touches the high-confidence lane where the hypothesized failure lives.

### Q d5-05-q03
topic: d5-05
scenario: Structured Data Extraction
**Stem:** A contract-extraction system emits one confidence score per document. A twenty-field contract scores 0.96 and skips review, yet its single hardest field — the liability cap — was extracted wrong. The nineteen trivial fields dominated the score. What is the structural fix?
- A) Lower the document-level review threshold to 0.98 so documents like this one fall into the review queue
- B) Run the extraction twice and only auto-approve documents where both passes agree on every field
- C) Have the model output field-level confidence scores and route individual low-confidence fields to review
- D) Send every contract to human review, since legal documents are too high-stakes for confidence-based routing
**Answer:** C
**Explanation:** The granularity is the flaw: a document score averages away the one field that matters, and field-level confidence lets routing catch it directly. A still averages, so easy fields keep masking the hard one at any document-level threshold. B doubles cost and self-consistent errors pass both times, so agreement is not correctness. D abandons routing entirely, spending scarce reviewer attention uniformly instead of where risk concentrates.

### Q d5-05-q04
topic: d5-05
scenario: Structured Data Extraction
**Stem:** A team is choosing the confidence threshold below which extractions go to human review. One engineer proposes 0.8 "because that is what everyone uses." What makes a threshold actually meaningful?
- A) Setting it so the resulting review volume exactly matches the reviewer headcount available each day
- B) Calibrating it against a labeled validation set, so each score band maps to a measured error rate on data with known answers
- C) Asking the model to justify each score in prose, then trusting scores whose justifications read as sound
- D) Adopting the industry-standard 0.8 as proposed, since consistency with common practice eases audits
**Answer:** B
**Explanation:** A raw score is meaningless until you have measured what error rate each band corresponds to on labeled data — calibration is what turns a number into a routing decision. A sizes the queue to staffing rather than to accuracy, silently accepting whatever error rate falls outside capacity. C substitutes persuasive-sounding text for measurement; fluent justifications are not calibration. D imports a number with no relationship to this model, this document mix, or this error tolerance.

### Q d5-05-q05
topic: d5-05
scenario: Structured Data Extraction
**Stem:** After calibration, a document pipeline has two reviewers for thousands of daily extractions. The team debates how to spend that scarce attention. Which allocation gives the most reliability per reviewer-hour?
- A) Spread reviews uniformly at random across all extractions so that every document type and every confidence band has an equal chance of inspection
- B) Assign reviewers exclusively to the newest document types, since mature types have already proven themselves
- C) Review every low-confidence extraction and nothing else, since that is where the model itself signals doubt
- D) Focus on weak fields and document types, contradictions, and low-confidence cases, plus a small random audit of the high-confidence lane
**Answer:** D
**Explanation:** Reviewer attention should be prioritized where errors historically concentrate — weak fields, weak document types, contradictions — while a random audit slice keeps the automated lane honest. A spends most hours on documents that are almost always right, buying little error detection. B ignores that mature types can regress and that known-weak segments still need coverage. C leaves the high-confidence lane entirely unaudited, so confident errors remain invisible.

### Q d5-06-q01
topic: d5-06
scenario: Multi-Agent Research System
**Stem:** In a research pipeline, search subagents cite sources in their prose, but after two summarization hops the final report contains claims nobody can trace back to a document. What is the structural fix?
- A) Require subagents to emit structured claim-source mappings and require downstream agents to preserve and merge them
- B) Instruct the synthesis agent to append a bibliography of every source any subagent consulted at the end of the report
- C) Add a post-processing pass in which a citation agent rereads the finished report and attaches the most likely source to each claim
- D) Keep every subagent's full transcript in the coordinator's context so the original citations are always available for reference
**Answer:** A
**Explanation:** Provenance survives only if the hand-off format forces it: structured claim-source mappings — each claim paired with its source URL or document name, a relevant excerpt, and the publication date — preserved at every hop keep each claim attached to its origin. B lists sources without binding any claim to any of them, so "says who?" still has no answer. C guesses attribution after the link has already been destroyed, which invents rather than preserves provenance. D bloats the coordinator's context with raw transcripts and still leaves the summarization hops free to drop citations.

### Q d5-06-q02
topic: d5-06
scenario: Multi-Agent Research System
**Stem:** An analysis subagent finds that two credible industry reports state materially different market-share figures for the same company in the same year. Its output feeds the synthesis agent. What should the subagent do?
- A) Report the figure from the report with the stronger reputation, noting internally that the other was considered
- B) Include both figures with their attributions, annotate the conflict, and leave reconciliation downstream
- C) Report the midpoint of the two figures so the synthesis is not skewed toward either source
- D) Omit both figures and mark market share as unavailable, since conflicting data cannot support a reliable claim
**Answer:** B
**Explanation:** The graded behavior for credible-source disagreement is both values, both attributions, an explicit conflict annotation, and deferred reconciliation. A arbitrarily selects a winner, hiding a real disagreement behind one agent's credibility heuristic. C invents a number neither source published, which is fabrication dressed as neutrality. D discards usable evidence entirely when an annotated conflict would inform the decision better than a gap.

### Q d5-06-q03
topic: d5-06
scenario: Structured Data Extraction
**Stem:** A synthesis stage flags a "contradiction": one extracted document says a compliance fine cap is $2M, another says $10M. A human check shows the first document is from 2021 and the second from 2024 — the cap was raised. The dates had been stripped during an earlier summarization step. What prevents this failure class?
- A) Instruct the synthesis agent to prefer whichever figure comes from the document with the larger sample or scope
- B) Escalate every detected numeric conflict to a human reviewer so hallucinated inconsistencies are caught manually
- C) Make publication or data-collection dates a required field in the structured outputs passed between stages
- D) Re-run the extraction on both documents whenever a conflict is detected, since a second pass usually resolves the discrepancy
**Answer:** C
**Explanation:** Figures from different years are a trend, not a contradiction — but only if dates survive the pipeline, which is why they are required metadata, not optional. A applies a credibility heuristic to what is not actually a conflict. B catches the symptom at human expense on every numeric difference instead of removing the cause. D re-extracts the same date-stripped values and rediscovers the same false conflict.

### Q d5-06-q04
topic: d5-06
scenario: Multi-Agent Research System
**Stem:** A coordinator is designing the final report format for a research system whose findings vary widely in evidential support — some claims are corroborated by many sources, others rest on a single thin one. How should the report communicate this?
- A) With explicit sections that structurally separate well-established findings from contested or thinly-supported ones
- B) In a single uniform narrative with a consistent confident tone, since hedging language undermines reader trust in the whole report
- C) By excluding thinly-supported findings entirely, so everything in the report meets the same evidentiary bar
- D) By appending a numeric confidence percentage to every individual sentence in the report
**Answer:** A
**Explanation:** Report-level honesty is structural: separating well-supported from contested findings makes the certainty distinction visible to readers. B presents weak and strong claims with equal confidence, exactly the undifferentiated-section trap. C hides potentially decision-relevant leads instead of presenting them with an honest support label. D drowns readers in per-sentence pseudo-precision that the underlying evidence cannot justify and readers cannot act on.

### Q d5-06-q05
topic: d5-06
scenario: Structured Data Extraction
**Stem:** A pipeline extracts financial tables, narrative risk discussion, and technical configuration details from filings, then a synthesis agent merges everything into flowing paragraphs "for a consistent voice." Downstream analysts complain the numbers are now hard to verify and the configurations hard to apply. What should change?
- A) Keep the uniform prose but add an appendix that restates the key numbers, preserving the consistent voice for the main body
- B) Convert the entire synthesis output to JSON, since a single machine-readable format serves every consumer
- C) Render everything as tables, since tables are the most verifiable format for extracted data
- D) Render each content type natively — tables for financial data, prose for narrative, lists for technical details
**Answer:** D
**Explanation:** Format is part of fidelity: each content type keeps its usable structure only when rendered natively, and uniform flattening is the named anti-pattern. A leaves the primary output degraded and forks the numbers into two places that can drift apart. B forces narrative discussion into a structure that strips its meaning for human readers. C does the same in the other direction, mangling prose findings into cells that misrepresent them.
