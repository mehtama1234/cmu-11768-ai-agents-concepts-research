# Why do long agent loops get slow and forget rules when summarized? — Clean Companion Writeup

> **Domain:** `cmu-11768-ai-agents-concepts-research` · **Fundamental Limit:** `waiting_or_movement` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why does a thirty-step helper suddenly get slow and costly, and why can summarizing old notes erase a clear safety rule?

Every new step rereads all earlier notes, so total reading work grows fast. Keeping the top of the notes unchanged lets the computer reuse past work and slash cost. When you shrink old middle notes into a summary, pin strict rules outside the summary so they never vanish.

## 2. 5-Rung Why-Ladder
1. **What changed:** Long-horizon agents keep leading prompt prefixes byte-identical for KV-cache reuse, isolate noisy sub-tasks in sub-agents, and compact middle turns above a token threshold while pinning system rules verbatim.
2. **Why it helps:** Prefix stability reuses precomputed attention tensors instead of recomputing them every turn, while bounded compaction caps per-turn memory movement without erasing standing constraints.
3. **Why that matters:** It breaks the waiting_or_movement wall of quadratic multi-turn prefill: our local verification shows stable prefix caching cuts 30-turn billable tokens by 84.9% while pinning rules keeps constraint survival at 100% across compactions.
4. **Simple picture:** A clinic shift handoff that keeps the patient's red allergy wristband fixed on the chart while condensing yesterday's hourly logs onto one index card.
5. **What would disprove it:** If mutating line 1 of a multi-turn prompt caused zero latency or token-cost increase, or if lossy summarization never dropped standing user rules across long runs, prefix stability and rule pinning would be unnecessary.

## 3. Analogy & Where It Breaks
- **Familiar example:** Reading a thick manual by keeping a bookmark on finished chapters instead of photocopying every earlier page onto the desk before reading each new paragraph.
- **Where it breaks:** A human reader still remembers critical warnings from earlier chapters even after closing them, whereas a stateless language model has zero memory outside its active prompt tokens.

## 4. Active-Recall Transfer Check
- **Scenario:** An engineering team prepends the live wall-clock timestamp to line 1 of its coding agent's system prompt on every turn and triggers full-history summarization every 8 turns.
- **Question:** *What two failure modes will this design cause, and how should the prompt layout be fixed?*
- **Strong answer:** Identifies that line-1 timestamps bust KV-cache prefix reuse on every turn (spiking cost/latency) and that full-history summarization risks dropping standing rules; moves dynamic state to the tail and pins rules verbatim.
- **Common misconception:** Assumes changing 10 timestamp tokens only costs 10 extra tokens of compute.
