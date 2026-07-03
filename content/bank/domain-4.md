# Domain 4: Prompt Engineering & Structured Output — Question Bank

### Q d4-01-q01
topic: d4-01
scenario: Claude Code for Continuous Integration
**Stem:** Your CI review bot posts eight findings per pull request, and developers report that most are stylistic opinions rather than real defects. The current prompt says "review the diff carefully and report only important, high-confidence issues." What change is most likely to actually raise precision?
- A) Strengthen the prompt wording to "be extremely conservative and only ever report issues that you are completely certain about"
- B) Replace the qualifiers with categorical rules that enumerate exactly which issue types to report and which to skip
- C) Ask the model to attach a confidence score to each finding and drop everything below 0.8
- D) Run the review twice and post only the findings that appear in both runs
**Answer:** B
**Explanation:** Vague qualifiers like "important" and "high-confidence" are re-interpreted differently on every run; explicit, yes-or-no criteria for what to report versus skip are the fix the exam credits. A just swaps one subjective adjective for another and barely moves precision. C relies on self-reported confidence, which is poorly calibrated and does not address the root cause. D adds cost and can still agree on the same stylistic noise twice, since both runs share the same vague prompt.

### Q d4-01-q02
topic: d4-01
scenario: Claude Code for Continuous Integration
**Stem:** One category of your automated review — "misleading variable names" — has generated false positives on nearly every PR for two weeks, and developers have started ignoring the bot entirely, including its accurate security findings. You need to rebuild trust while you rework the prompt. What should you do with the noisy category right now?
- A) Keep it running so you can collect more failure examples while you tune the wording
- B) Downgrade its findings from "warning" to "info" so they look less alarming
- C) Add "only flag names that are truly misleading" to the category's instructions
- D) Temporarily disable the category entirely until you have rewritten it with explicit criteria
**Answer:** D
**Explanation:** One noisy category undermines confidence in every accurate one, and the recognized remediation is to pull it offline while its criteria are rewritten — a quieter reviewer that is right rebuilds trust faster than a chatty one that is sometimes right. A keeps eroding trust on every PR while you tune, which the exam treats as the wrong tradeoff. B still shows developers noise, just with a smaller label, so the skimming habit persists. C is the vague-adjective trap; "truly misleading" is no more testable than the original wording.

### Q d4-01-q03
topic: d4-01
scenario: Claude Code for Continuous Integration
**Stem:** You are drafting the criteria section of a code-review prompt for your pipeline. Which of the following is the best example of a well-formed review criterion?
- A) "Flag a code comment only when the behavior it claims contradicts what the code actually does"
- B) "Flag comments that seem out of date or potentially confusing to future maintainers"
- C) "Use professional judgment to decide whether each comment still adds value"
- D) "Flag comments unless you have low confidence that they are a problem"
**Answer:** A
**Explanation:** A is a categorical rule with a yes-or-no answer — the claimed behavior either contradicts the code or it does not — which makes it mechanically checkable, the defining property of good criteria. B rests on "seem" and "potentially," subjective terms the model interprets differently on each run. C delegates the decision back to unstated judgment, which is exactly what explicit criteria exist to replace. D routes the decision through self-assessed confidence, which is poorly calibrated and not testable.

### Q d4-01-q04
topic: d4-01
scenario: Claude Code for Continuous Integration
**Stem:** Your team wants the review step to block merges when it finds serious problems. The bot's output schema includes named categories like `security_violation` and `breaking_api_change`, plus a free-form `general_concerns` text field. How should the pipeline decide when to fail the build?
- A) Fail whenever any finding is present, since every finding passed the review prompt's filters
- B) Fail when the `general_concerns` field is non-empty, because prose concerns capture issues the categories miss
- C) Fail only when findings appear in explicitly named categories such as `security_violation`, never on free-form concerns
- D) Fail when the total finding count exceeds a threshold tuned from the last month of PRs
**Answer:** C
**Explanation:** CI gating should key off explicitly named finding categories in the schema, never vague free-form concerns — blocking on noise teaches developers to ignore the gate, and an ignored review is worse than no review. A blocks merges on stylistic and informational findings, guaranteeing false-positive build failures. B gates on the least precise output the bot produces, inverting the principle. D treats finding volume as severity, so three nitpicks can block a merge while one real vulnerability under the threshold passes.

### Q d4-01-q05
topic: d4-01
scenario: Claude Code for Continuous Integration
**Stem:** Developers complain that your reviewer labels unused imports "critical" while a genuine injection risk last week came through as "minor." The severity field is currently populated by the instruction "assign an appropriate severity to each finding." What is the strongest fix?
- A) Instruct the model to "reserve critical for issues that truly endanger production"
- B) Define each severity level with explicit criteria and include a concrete code example for every level
- C) Add a second reviewing instance that votes on each finding's severity and take the higher of the two
- D) Have the pipeline re-sort findings by the model's self-reported confidence before posting
**Answer:** B
**Explanation:** Severity mislabeling is an explicit-criteria problem: define each level categorically and anchor it with a concrete code example so the model pattern-matches against demonstrations instead of guessing at intent. A replaces one subjective phrase with another; "truly endanger" is untestable. C is over-engineering that adds a second run without giving either instance criteria to judge by. D reshuffles the display order but leaves the mislabeled severities — and the trust damage — in place.

### Q d4-02-q01
topic: d4-02
scenario: Structured Data Extraction
**Stem:** Your invoice-extraction pipeline returns dates as "March 3, 2026" in one run, "2026-03-03" in the next, and "03/03/26" in a third — despite a paragraph of formatting instructions in the prompt. The schema accepts all three as strings. What is the most effective fix?
- A) Add two to four worked example pairs showing invoices mapped to the exact desired date format
- B) Lower the temperature to 0 so the model stops varying its formatting choices
- C) Expand the formatting paragraph into a longer, more precise, and more emphatic specification of the required date format
- D) Switch to a larger model that follows detailed instructions more faithfully
**Answer:** A
**Explanation:** Inconsistent formatting despite detailed prose is the classic few-shot cue: a small set of worked examples demonstrating the exact output beats a page of instructions, because the model learns the pattern instead of re-interpreting text each run. B treats a pattern problem as a sampling problem; temperature does not teach a format. C adds more prose, which is exactly what is already failing — instructions get re-read differently on every run. D swaps models without addressing the missing demonstrations, so the drift follows.

### Q d4-02-q02
topic: d4-02
scenario: Structured Data Extraction
**Stem:** A colleague setting up a contract-extraction prompt asks how many worked examples to include, reasoning that if examples help, thirty must help more. What guidance matches best practice?
- A) Include at least ten so every clause type appears at least once
- B) One canonical example is optimal; more than that causes the model to copy verbatim
- C) Roughly two to four targeted examples; returns diminish and can turn negative beyond about six
- D) As many as fit in the context window, since unused context is wasted capacity
**Answer:** C
**Explanation:** The recommended count is small — about 2–4 targeted examples — with diminishing and eventually negative returns past roughly six, so piling on thirty over-prompts and can degrade output. A sets a floor well past the point of diminishing returns. B understates it; a single example cannot demonstrate edge-case handling or structural variety. D treats context capacity as a reason to add examples, but more examples is not strictly better and double-digit counts hurt.

### Q d4-02-q03
topic: d4-02
scenario: Claude Code for Continuous Integration
**Stem:** Your review bot keeps flagging a decade-old callback-heavy module as a defect on every PR that touches it, even though the team has declared that pattern accepted and load-bearing. Meanwhile it correctly flags genuinely dangerous code elsewhere. How do you teach it the difference?
- A) Add an instruction such as "do not flag legacy patterns or idioms the team has already reviewed and accepted as load-bearing"
- B) Exclude the legacy module from review entirely so the noise disappears
- C) Maintain a list of file paths whose findings the pipeline silently discards
- D) Add a contrast pair: the accepted legacy pattern left unflagged beside a genuine issue flagged, with reasoning for each
**Answer:** D
**Explanation:** Contrast examples — an alarming-looking accepted pattern left unflagged beside a real issue that is flagged, with reasoning spelled out — teach judgment the model can generalize to novel patterns, which is exactly what this failure needs. A is prose the model must re-interpret every run, and "accepted legacy patterns" is undefined without a demonstration. B removes real review coverage from a module that still receives changes. C suppresses symptoms downstream while the model keeps wasting output on findings nobody sees.

### Q d4-02-q04
topic: d4-02
scenario: Structured Data Extraction
**Stem:** Your pipeline extracts a `payment_terms` field from purchase orders. About a fifth of the documents never mention payment terms, and for those the model confidently outputs "Net 30" — a plausible invention. The prompt already says "never fabricate values." What is the most effective addition?
- A) Repeat the anti-fabrication instruction at both the start and end of the prompt for emphasis
- B) Add a worked example of a document with no payment terms whose output shows the field as null
- C) Post-process the output by cross-checking "Net 30" values against a list of known suppliers
- D) Raise the stakes in the prompt by stating that fabricated values will corrupt downstream accounting
**Answer:** B
**Explanation:** One demonstrated null case outperforms any paragraph instructing the model not to make things up — showing what to do when information is genuinely absent is the single most valuable behavior an example can teach. A duplicates prose that is already failing. C only catches one specific fabricated value and fires after the bad data exists rather than preventing it. D is still an instruction, and dramatic phrasing does not change how instructions get re-interpreted run to run.

### Q d4-02-q05
topic: d4-02
scenario: Structured Data Extraction
**Stem:** You have room in the prompt for three worked examples for a form-extraction task. Your test corpus contains clean single-page forms, scanned forms with fields relocated by different vendors, and forms where two fields are easily confused. A teammate proposes using three clean, obviously correct forms so the examples are "unambiguous." What is the better selection, and why?
- A) Include the vendor-variant and confusable-field cases with their reasoning, since easy cases teach the model little
- B) Use the three clean forms as proposed, because ambiguous or tricky examples risk teaching the model to produce ambiguous output
- C) Use one clean form and duplicate it three times so the target format is reinforced
- D) Skip examples entirely and describe the edge cases in prose to save tokens for the document
**Answer:** A
**Explanation:** The value of examples is concentrated in ambiguous and edge cases resolved with visible reasoning — showing varied document structures mapping to the same output stops structural variation from causing drift, and easy cases add almost nothing. B trains on cases the model already gets right, leaving the actual failure modes undemonstrated. C repeats one data point three times, teaching nothing about variation. D falls back to prose descriptions, which are precisely what worked examples outperform.

### Q d4-03-q01
topic: d4-03
scenario: Structured Data Extraction
**Stem:** Your extraction service prompts Claude with "Respond only with valid JSON matching this structure" and parses the reply. It works in testing, but in production roughly one response in forty arrives wrapped in markdown fences or prefixed with "Here is the extracted data:", crashing the parser. What is the most reliable fix?
- A) Add a post-processing step that strips markdown fences and any leading conversational prose with regexes before parsing
- B) Add "do not include any text before or after the JSON" to the prompt
- C) Define a tool whose input schema is the desired output shape and require the model to call it
- D) Retry any unparseable response until a clean JSON reply comes back
**Answer:** C
**Explanation:** Tool use is the reliable mechanism: the tool's input schema is the output contract, the API enforces conformance, and Claude's training against tool schemas gives far higher compliance than any free-text instruction. A patches known wrapper variants but new ones keep appearing; it treats symptoms. B is still a prose format request, the naive approach that intermittently fails in exactly this way. D burns tokens re-rolling the dice on an approach that is structurally unreliable.

### Q d4-03-q02
topic: d4-03
scenario: Structured Data Extraction
**Stem:** Your pipeline receives a mixed stream of invoices, receipts, and shipping manifests, with a separate extraction tool defined for each type. Every response must be structured — plain text is never acceptable — but the correct schema depends on which document type arrives. Which `tool_choice` setting fits?
- A) `"auto"`, so the model can pick the right tool for each document
- B) `"any"`, so the model must call some tool but chooses which schema fits the input
- C) A forced choice naming the invoice tool, since invoices are the most common type
- D) `"auto"` with a system-prompt instruction that a tool must always be used
**Answer:** B
**Explanation:** `"any"` is designed for exactly this case — it guarantees the model calls some tool from the list, ensuring structured output, while leaving schema selection to the model based on the document. A permits plain-text answers, so structure is not guaranteed. C forces the invoice schema onto receipts and manifests, producing garbage for two-thirds of the stream. D still relies on a prose instruction to close the gap `"auto"` leaves open, which is not a guarantee.

### Q d4-03-q03
topic: d4-03
scenario: Structured Data Extraction
**Stem:** After migrating to forced tool use with a strict JSON schema, your team lead declares the extraction pipeline "fully validated" and proposes deleting the downstream reconciliation checks. Which error class does schema enforcement actually eliminate, and which survives?
- A) It eliminates both syntax and semantic errors, so the checks are safely removable
- B) It eliminates semantic errors such as misfiled values, but syntax errors like trailing commas and unbalanced brackets can still occur
- C) It eliminates neither; tool use only affects how the response is transported
- D) It eliminates syntax errors, but semantic errors like a total in the wrong field survive
**Answer:** D
**Explanation:** Strict schemas via tool use remove syntax failures (conversational preambles, fences, malformed JSON) but cannot stop a valid-shaped document from carrying wrong values — totals in the wrong field or line items that do not sum still pass, so the reconciliation checks must stay. A overstates the guarantee; value correctness is out of schema scope. B inverts the two error classes. C understates it — schema conformance is genuinely enforced, which is precisely why syntax errors disappear.

### Q d4-03-q04
topic: d4-03
scenario: Structured Data Extraction
**Stem:** Your purchase-order schema marks every field required "for completeness," and category is a closed enum of five values. In production, orders missing a delivery date come back with invented dates, and unusual product categories get shoehorned into the nearest enum value. What schema redesign addresses both problems?
- A) Make legitimately absent fields nullable, and add "unclear" and "other" values to the enum
- B) Keep all fields required but add a prompt instruction to leave unknown fields blank
- C) Replace the enum with a free-text category field so the model is never forced into a wrong value
- D) Add a second extraction pass that scans the first pass's output and overwrites suspicious dates and categories with null
**Answer:** A
**Explanation:** Required fields force the model to write something even when the source contains nothing — fabrication to satisfy the schema — so absent-capable fields must be optional or nullable, and extensible enums need "unclear" for ambiguity plus "other" with a detail field for unanticipated categories. B leaves the structural pressure in place and papers over it with prose; the schema still demands a value. C discards the categorical constraint entirely, trading fabrication for uncontrolled vocabulary. D detects damage after the fact instead of removing the schema design that causes it.

### Q d4-03-q05
topic: d4-03
scenario: Claude Code for Continuous Integration
**Stem:** Your CI review job gives Claude several tools — `post_findings`, `fetch_diff_context`, and `summarize_pr` — but the pipeline requires that a `post_findings` call happen first so downstream gating always has structured findings, after which the model may use the other tools freely. How do you guarantee that first call?
- A) Set `tool_choice: "any"` on the first request so a tool call is guaranteed
- B) List `post_findings` first in the tools array so the model prefers it
- C) Add a firm system-prompt instruction, repeated at the end of the prompt, that the model must always begin by calling `post_findings`
- D) Set `tool_choice: {"type": "tool", "name": "post_findings"}` on the first request, then loosen to `"auto"` for subsequent turns
**Answer:** D
**Explanation:** Forcing the named tool is the only mode that guarantees that exact tool runs — the documented pattern is to force the specific call first, then relax to `"auto"` once the required structured step has happened. A guarantees some tool is called but not which; the model could call `summarize_pr` first. B relies on ordering as a soft preference the API does not treat as a constraint. C is a prose instruction the model usually follows but the pipeline cannot rely on it as a guarantee.

### Q d4-04-q01
topic: d4-04
scenario: Structured Data Extraction
**Stem:** Your invoice pipeline validates parsed output in application code and finds a failure: the extraction reports revenue of $0 while the document plainly states $4.2M. The JSON itself is schema-perfect. What should the retry request contain?
- A) The original prompt again, unchanged, since a fresh sample will likely land differently
- B) The original document, the failed extraction, and the validation error naming the broken field
- C) The original prompt plus an emphatic instruction to "double-check every numeric field very carefully this time before responding"
- D) Only the failed JSON, with an instruction to find and fix whatever is wrong with it
**Answer:** B
**Explanation:** Retry-with-error-feedback is the credited pattern: with its own failed output and the exact discrepancy in context — including the value the document actually states — the model's second-attempt correction rate exceeds 90%. A is a blind retry — rerunning the identical prompt just rolls the dice again. C adds a vague carefulness instruction without telling the model what actually failed. D withholds the source document, so the model has nothing authoritative to correct against.

### Q d4-04-q02
topic: d4-04
scenario: Structured Data Extraction
**Stem:** A teammate argues that retrying failed extractions is pointless: "If the model got it wrong once, it'll get it wrong again." Under the feedback-loop pattern, why is a well-constructed second attempt actually very likely to succeed?
- A) Seeing its own failed output alongside the specific validation error concentrates the model on the exact broken field
- B) The API automatically detects the repeated document and raises its reasoning effort on any request that resubmits a previously failed task
- C) The second request is routed to a fresh model instance whose weights have not seen the failure
- D) Validation errors reset the context window, removing the noise that caused the mistake
**Answer:** A
**Explanation:** The mechanism is contextual, not mystical: the follow-up carries the original document, the failed extraction, and the precise error, so the model corrects a named defect rather than re-attempting the whole task — better than 90% of such retries succeed. B invents an automatic effort escalation the API does not perform. C misunderstands inference; there is no per-instance weight state to escape. D describes a context-reset behavior that does not exist and would discard the very feedback that makes the retry work.

### Q d4-04-q03
topic: d4-04
scenario: Structured Data Extraction
**Stem:** Your contract pipeline requires a `termination_notice_days` field. One batch of older contracts simply never specifies a notice period. Logs show the retry loop hammering these documents five times each; by the fourth attempt the model starts returning "30", which appears nowhere in the text. What should the pipeline do instead?
- A) Increase the retry limit to ten so the model has more chances to locate the clause
- B) Rephrase the retry prompt more forcefully each attempt until a value is produced
- C) Recognize that retries cannot recover information absent from the source, and fail gracefully or escalate after one or two attempts
- D) Accept the "30" once it appears in two consecutive attempts, treating agreement as evidence
**Answer:** C
**Explanation:** Retries fix format, structure, and arithmetic — they can never conjure data the source does not contain, and persistent pressure is exactly what pushes the model into hallucinating a value to end the loop. A doubles down on a futile loop and multiplies both cost and hallucination pressure. B increases the pressure that manufactured the fake "30" in the first place. D launders a hallucination into the dataset; repeated fabrication under identical pressure is not corroboration.

### Q d4-04-q04
topic: d4-04
scenario: Structured Data Extraction
**Stem:** You want arithmetic discrepancies in expense-report extraction to surface during generation rather than only in downstream checks. Which schema design accomplishes this?
- A) Add a required `is_accurate` boolean the model sets after reviewing its own output
- B) Require the model to output every numeric field twice in two separate schema sections and compare the copies for agreement
- C) Add a post-generation prompt asking the model whether its previous answer was correct
- D) Require both a `calculated_total` from the line items and the document's `stated_total`, plus a conflict flag
**Answer:** D
**Explanation:** The self-correction schema pattern makes discrepancies flag themselves: requiring both the stated total and a total calculated from the line items, with a conflict flag, forces the reconciliation to happen during generation. A collects an unanchored self-assessment with nothing concrete to check against. B duplicates fields within one generation pass, so both copies inherit the same error. C is self-review after the fact, which lacks the structural comparison that makes the pattern work.

### Q d4-04-q05
topic: d4-04
scenario: Claude Code for Continuous Integration
**Stem:** Developers dismiss about a third of your review bot's findings, but nobody can say which kinds of findings are the problem — dismissals are just clicks in the PR UI. You want to turn those dismissals into systematic prompt improvements. What should you add?
- A) A weekly meeting where developers recall which findings annoyed them most
- B) A dismissal-rate alert that disables the bot when the rate crosses 40%
- C) A `detected_pattern` field on every finding recording which code construct triggered it
- D) A free-text `reasoning` paragraph on each finding so an engineer can read through the dismissals one by one, case by case
**Answer:** C
**Explanation:** Recording the triggering construct in a structured `detected_pattern` field turns each dismissal into a data point — you can systematically identify which patterns generate false positives and refine the criteria or examples for exactly those. A substitutes memory and anecdote for data. B reacts to aggregate noise without identifying what is noisy, and turning the bot off discards the accurate categories too. D produces prose that must be read individually and cannot be aggregated by pattern.

### Q d4-05-q01
topic: d4-05
scenario: Structured Data Extraction
**Stem:** You are costing out a job to extract structured metadata from a 200,000-document archive with no interactive consumers. A colleague asks what the Message Batches API actually promises before you commit. Which characterization is accurate?
- A) 50% cost savings with results guaranteed within one hour for most batches
- B) Same cost as real-time calls, but with higher rate limits for bulk submission
- C) 50% cost savings with a guaranteed four-hour turnaround SLA
- D) 50% cost savings, results within a window of up to 24 hours, and no guaranteed latency SLA
**Answer:** D
**Explanation:** The three numbers to memorize: half the cost of real-time calls, a processing window of up to 24 hours, and no latency SLA — a profile built for latency-tolerant work like this archive. A invents a one-hour guarantee; batches are often faster than 24 hours but nothing is promised. B misses the entire economic point, which is the 50% discount. C invents an SLA that does not exist, and designing around it would break the first time a batch runs long.

### Q d4-05-q02
topic: d4-05
scenario: Claude Code for Continuous Integration
**Stem:** Finance wants your team's Claude spend cut, and someone proposes moving both workloads to the Batch API: the nightly technical-debt report, and the pre-merge review check that developers wait on before merging. Batch jobs in your testing usually finish within 20 minutes. What is the right split?
- A) Move both — 20-minute typical turnaround is well within a developer's working session
- B) Batch the nightly report; keep the pre-merge check on the synchronous API because a human is blocked on it and batch has no latency SLA
- C) Keep both real-time, since review outputs are too important to delay
- D) Batch both, but poll aggressively and fall back to a synchronous call if results take over an hour
**Answer:** B
**Explanation:** Route by urgency: the overnight report is non-blocking and pockets the 50% savings, while the pre-merge check has a developer waiting at the keyboard — "usually fast" is worthless without an SLA, and a 24-hour worst case is disqualifying. A bets a human-blocking workflow on typical-case behavior the API does not guarantee. C forfeits the easy, risk-free savings on the report. D pays for batch and a synchronous fallback while still leaving developers waiting up to an hour before the fallback fires.

### Q d4-05-q03
topic: d4-05
scenario: Structured Data Extraction
**Stem:** Your overnight extraction design has each batch request call a `lookup_vendor` tool mid-processing to resolve vendor IDs against your database before producing the final JSON. During implementation you discover this cannot work. Why, and what is the fix?
- A) Batch requests are single-turn with no multi-turn tool calling, so vendor data must be pre-fetched into each prompt
- B) Batch requests allow at most one tool call each, so the lookup must be merged into the extraction tool
- C) Tools are unsupported in batch requests entirely, so extraction must return free-form text parsed downstream
- D) The batch runner caches tool results across all requests in the batch, so mid-processing lookups would return stale vendor data
**Answer:** A
**Explanation:** A batch request is one turn — prompt in, final answer out — with no way for the model to pause and call back into your environment, so anything it needs (schemas, reference data, dependencies) must be pre-fetched into the prompt. B invents a one-call allowance; the constraint is no callback round-trips at all. C overcorrects — the lesson's constraint is specifically no multi-turn tool-calling round-trips, not a blanket tool ban. D describes a caching behavior that is not the actual limitation.

### Q d4-05-q04
topic: d4-05
scenario: Structured Data Extraction
**Stem:** Your 10,000-document overnight batch completes with 240 failures, most of them oversized filings that blew past the context limit. The rest of the batch extracted cleanly. What is the correct recovery procedure?
- A) Resubmit the full 10,000-request batch with a larger context configuration
- B) Immediately rerun all 240 failed documents, unchanged, one at a time through the real-time API to get results back as fast as possible
- C) Identify the failed items by `custom_id`, chunk the oversized filings, and resubmit only those items as a new batch
- D) Log the 240 failures and accept 97.6% coverage, since partial failure is expected at this scale
**Answer:** C
**Explanation:** The `custom_id` on each request exists to correlate asynchronous request/response pairs, and the credited failure-handling pattern is to isolate failed items by `custom_id`, repair the cause (chunk the oversized documents), and resubmit only those — never the whole batch. A reprocesses 9,760 already-successful documents, paying double for no benefit. B's decisive flaw is that the failures were context-limit blowouts — rerunning the documents unrepaired hits the same limit on any endpoint, so C's chunking is what actually makes recovery possible; paying the 2x real-time rate for work nothing is blocking on overnight is a secondary objection. D abandons recoverable documents when a programmatic fix exists.

### Q d4-05-q05
topic: d4-05
scenario: Structured Data Extraction
**Stem:** Your contract with a data provider requires every submitted document to be processed within 30 hours of arrival. Documents arrive continuously and you submit them to the Batch API in periodic batches, where processing can take up to the full 24-hour window. What is the longest safe interval between batch submissions?
- A) Every 6 hours
- B) Every 24 hours, matching the processing window
- C) Every 30 hours, matching the contractual deadline
- D) Every 12 hours, submitting twice per day for safety margin
**Answer:** A
**Explanation:** The worst-case document arrives immediately after a submission, waits the full interval, then takes the full 24-hour window: interval + 24 must stay within 30 hours, so the longest safe interval is the 6-hour slack. B leaves a worst case of 24 + 24 = 48 hours, blowing the deadline. C ignores processing time entirely, allowing up to 54 hours. D also breaches the deadline: 12 + 24 = 36 hours, which exceeds the 30-hour contract, so a 12-hour interval is not safe in the worst case.

### Q d4-06-q01
topic: d4-06
scenario: Claude Code for Continuous Integration
**Stem:** Your CI job has Claude generate a bug fix and then, in the same session, evaluates its own patch with the instruction "critically review the code above for defects before approving." The step confidently approves patches that later fail in staging. Why does this happen, and what fixes it?
- A) The review instruction is too vague; specifying defect categories to check will restore rigor
- B) The session's context is too full after generation; summarizing before the review step will fix it
- C) The session's own reasoning context biases it toward validating its logic — route the patch to a separate instance without that context
- D) The model needs an explicit adversarial persona; instructing it to "act as a hostile reviewer" during the self-check will restore the missing rigor
**Answer:** C
**Explanation:** Self-review is structurally weak because the same reasoning that produced the logic tends to validate it — no prompt wording overcomes that, and the architectural fix is a fresh instance with no stake in the prior decisions. A tunes the instruction while leaving the biased reviewer in place. B misdiagnoses a reasoning-context bias as a capacity problem. D is still the same session grading its own homework, persona or not.

### Q d4-06-q02
topic: d4-06
scenario: Claude Code for Continuous Integration
**Stem:** A fourteen-file PR reviewed in a single pass yields findings that contradict each other — one finding says a variable is unused while another discusses its downstream effect — and results vary wildly between runs. What review architecture addresses the root cause?
- A) Rerun the single-pass review three times and merge the outputs into one report
- B) Sort the files by size and review the largest ones first while attention is freshest
- C) Ask the model to build a full dependency graph of the PR first, then review everything in the same pass with the graph as context
- D) Run focused per-file passes, then a separate integration pass scoped to cross-file data flow and interfaces
**Answer:** D
**Explanation:** The contradictions come from attention dilution — fourteen files competing for attention at once lose variables and hallucinate cross-file connections — and the credited design gives each pass a narrow job: per-file local analysis plus a dedicated cross-file integration pass. A merges several diluted reviews, combining their inconsistencies rather than fixing them. B still puts all fourteen files into one attention-diluted pass. C adds a preparatory step but the review itself still processes everything at once.

### Q d4-06-q03
topic: d4-06
scenario: Claude Code for Continuous Integration
**Stem:** After the contradictory-findings incident, your platform team proposes upgrading the review job to a model tier with a much larger context window, reasoning that the PR will then "fit comfortably." Will this fix the inconsistent multi-file findings?
- A) Yes — the findings were inconsistent because the PR was truncated to fit the window
- B) No — attention dilution is about attention quality, not capacity; more room does not improve how well text is attended to
- C) Yes, provided the fourteen files are concatenated in strict dependency order within the larger window so related code stays adjacent
- D) No — larger context windows disable tool use, which the review job requires
**Answer:** B
**Explanation:** A bigger window increases how much fits, not how well the model attends to it — attention dilution persists at any capacity, which is why the fix is splitting the review into narrow passes rather than buying headroom. A assumes truncation was the cause, but the failure occurs even when everything fits. C reorders the same overloaded single pass. D is a fabricated limitation; context size has no such interaction with tool use.

### Q d4-06-q04
topic: d4-06
scenario: Claude Code for Continuous Integration
**Stem:** Your review pipeline runs each PR five times, and findings differ between runs. An engineer proposes keeping only findings that appear in at least three of the five runs, arguing this filters hallucinations. A serious race condition last month was flagged in exactly one run of five. What is wrong with the proposal?
- A) Consensus voting suppresses rare-but-real catches; route low-frequency findings for triage with self-reported confidence instead
- B) Nothing — a finding that appears once in five runs is by definition unreliable and should be dropped
- C) The threshold is simply too high; requiring two of five runs would keep the race condition
- D) Voting is the right mechanism but should use seven or nine runs, since five is too small a sample for a statistically stable majority
**Answer:** A
**Explanation:** Consensus averaging is specifically called out as wrong because subtle, real issues often surface in only some runs — majority filtering silently deletes exactly the findings that matter most, while confidence self-reporting gives downstream tooling a routing signal without discarding them. B equates infrequency with unreliability, which the race-condition example directly refutes. C keeps the flawed mechanism and would still have dropped this one-in-five catch. D adds runs without fixing the structural problem that voting suppresses intermittent true positives.

### Q d4-06-q05
topic: d4-06
scenario: Claude Code for Continuous Integration
**Stem:** You have implemented the per-file-plus-integration review split, but the integration pass's findings are mostly duplicates of the per-file passes — long-function warnings and naming issues restated — while an interface mismatch between two modules went unmentioned. How should the integration pass be fixed?
- A) Give the integration pass the complete list of per-file findings so it knows which issues are already covered and can skip them
- B) Scope the integration pass to cross-file concerns only — data flow and interface boundaries — excluding single-file issues
- C) Drop the integration pass and deduplicate the per-file findings programmatically instead
- D) Run the integration pass first so the per-file passes become the ones that deduplicate
**Answer:** B
**Explanation:** Each pass must have a narrow job: the integration pass exists for cross-file data flow and interface boundaries, and without that explicit scope it defaults to re-reviewing everything, diluting attention away from exactly the mismatch it missed. A treats the symptom — duplication — while leaving the pass's attention spread over single-file concerns. C removes the only pass capable of catching cross-file defects like the interface mismatch. D reorders the passes without scoping either, so the duplication and the missed mismatch both persist.
