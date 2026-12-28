# cmu-11768-ai-agents-concepts-research — Why do long agent loops get slow and forget rules when summarized?

# Stable Prompt Prefixes and Rule Pinning Cut Multi-Turn Costs Without Dropping Constraints

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Verified Local Sources:**
  - `raw-material/slides/text/lecture-03-long-context.txt` (54 pages — Quadratic input from linear history growth, key-value-cache pricing, context compaction, sub-agent context isolation)
  - `raw-material/slides/text/lecture-01-agents.txt` (OpenClaw unapproved inbox-deletion failure after context compaction dropped a standing user rule)
  - `raw-material/assignments/assignment-1/ASSIGNMENT.md` (Assignment — `compact_context` triggered at `6,000` word-pieces on SWE-bench `django__django-15368`, keeping system/task and latest tool step verbatim)
  - `analysis/why-ladder/kv_cache_prefix_and_context_compaction.json`
  - `experiments/results/summary.json` (`kv_prefix_and_compaction`)
- **Verification Lab:** `labs/lab02_context_economics_and_compaction.py`

## Why Do Multi-Turn Agents Grow Quadratically Expensive and Forget Standing Safety Rules?

Appending every tool output to the prompt across `T` turns forces the model to re-read `O(T^2)` total input word-pieces unless earlier prompt states are cached. Worse, summarizing old turns to stay under context limits can silently erase standing user rules unless those rules are pinned outside the summary.

1. **Quadratic Prefill Economics :** Linear per-turn history growth across `T` turns makes total billed input scale as `O(T^2)` when no prefix cache hits occur.
2. **key-value-Cache Prefix Stability :** Provider prompt caching discounts repeated leading prefixes sharply (~`90%` read discount in standard pricing), but changing even one item near the top of the prompt (such as a live timestamp or dynamic system-prompt edit) invalidates the entire downstream cache.
3. **Compaction & Constraint Survival :** Summarizing old middle turns once context crosses a threshold (`6,000` word-pieces in A1) bounds prompt length, yet lossy summarization risks dropping standing user instructions (the OpenClaw inbox-deletion incident). Pinned system rules, task specs, and the latest tool step must stay verbatim outside the summarized prefix.
4. **Sub-Agent Context Isolation (L1, L3):** Delegating noisy exploration sub-tasks to a sub-agent lets the sub-agent hold bulky intermediate traces and return only a compact summary to the parent context.

## Deterministic Verification Evidence (`labs/lab02_context_economics_and_compaction.py`)
- Over `30` turns (`labs/lab02_context_economics_and_compaction.py`), a broken prefix bills `245,250` word-pieces, whereas a stable cached prefix bills `37,755` (`84.6%` savings) and `6k` compaction brings billable volume to `30,465`.
- Across `3` compaction events, unpinned standing rules drop to `0.422` survival probability, while pinning rules outside compaction preserves `1.0` (`100%`) survival.

## Evidence Boundaries
- Exact dollar savings depend on provider key-value-cache time-to-live and discount schedules; compacting too early can drop subtle debugging clues needed later in the trajectory.

## Code-Level Walkthrough (`raw-material/assignments/code/assignment-1/src/assignment/agent/base.py`)
- **`rough_message_tokens(messages)` & `estimate_active_prompt_tokens(self)`:** Calibrates local prompt-size estimates against the provider's latest reported usage without requiring a provider-specific piece counter.
- **`maybe_compact_context(self)` → `compact_context(self)`:** Triggered right before the next action request once estimated size exceeds `compact_threshold_tokens` (`6,000` in A1 Part 2 on `django__django-15368`). Preserves the system prompt, task specification, and `compaction_keep_recent_steps` verbatim while summarizing the older prefix within `compaction_max_tokens`.

## Primary arXiv Literature (Pinned from `raw-material/readings/arxiv-papers-digest.json`)
- **`[2310.08560]` (2023-10-12) MemGPT** — *MemGPT: Towards LLMs as Operating Systems* (Charles Packer, Sarah Wooders, Kevin Lin): Treats context windows like paged memory, moving older records between fast prompt memory and external storage.
- **`[2503.09572]` (2025-03-12) Plan-and-Act** — *Plan-and-Act: Improving Planning of Agents for Long-Horizon Tasks* (Lutfi Eren Erdogan, Nicholas Lee, Sehoon Kim): Separates high-level planning from low-level execution to keep long-horizon contexts focused.

---

# Why do long agent loops get slow and forget rules when summarized?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** notes, reuse, summary, rules, cost

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why does a thirty-step helper suddenly get slow and costly, and why can summarizing old notes erase a clear safety rule?

Every new step rereads all earlier notes, so total reading work grows fast. Keeping the top of the notes unchanged lets the computer reuse past work and slash cost. When you shrink old middle notes into a summary, pin strict rules outside the summary so they never vanish.

## 5-Rung Why-Ladder (Fundamental Limit: `waiting_or_movement`)
1. **What changed:** Long-horizon agents keep leading prompt prefixes byte-identical for KV-cache reuse, isolate noisy sub-tasks in sub-agents, and compact middle turns above a token threshold while pinning system rules verbatim.
2. **Why it helps:** Prefix stability reuses precomputed attention tensors instead of recomputing them every turn, while bounded compaction caps per-turn memory movement without erasing standing constraints.
3. **Why that matters:** It breaks the waiting_or_movement wall of quadratic multi-turn prefill: our local verification shows stable prefix caching cuts 30-turn billable tokens by 84.9% while pinning rules keeps constraint survival at 100% across compactions.
4. **Simple picture:** A clinic shift handoff that keeps the patient's red allergy wristband fixed on the chart while condensing yesterday's hourly logs onto one index card.
5. **What would disprove it:** If mutating line 1 of a multi-turn prompt caused zero latency or token-cost increase, or if lossy summarization never dropped standing user rules across long runs, prefix stability and rule pinning would be unnecessary.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Reading a thick manual by keeping a bookmark on finished chapters instead of photocopying every earlier page onto the desk before reading each new paragraph.
- **Where the analogy breaks:** A human reader still remembers critical warnings from earlier chapters even after closing them, whereas a stateless language model has zero memory outside its active prompt tokens.
- **Boundary / counterexample:** Over-aggressive compaction erases subtle intermediate error traces needed for debugging, and compaction itself incurs a one-time cache reset on the compacted turn.
- **Transfer puzzle:** An engineering team prepends the live wall-clock timestamp to line 1 of its coding agent's system prompt on every turn and triggers full-history summarization every 8 turns. *What two failure modes will this design cause, and how should the prompt layout be fixed?*
  - *Strong answer:* Identifies that line-1 timestamps bust KV-cache prefix reuse on every turn (spiking cost/latency) and that full-history summarization risks dropping standing rules; moves dynamic state to the tail and pins rules verbatim.
  - *Common misconception:* Assumes changing 10 timestamp tokens only costs 10 extra tokens of compute.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **KV-Cache Prefix Stability** (Keeping leading notes unchanged so past attention work is reused), **Pinned-Rule Context Compaction** (Summarizing middle turns while keeping strict rules verbatim outside the summary)
- **Source:** `research/deep-surveys/context-economics-and-compaction.md` (SHA-256: `ed34d22fcf672c07…`)
- **What proof does not establish:** Over-aggressive compaction erases subtle intermediate error traces needed for debugging, and compaction itself incurs a one-time cache reset on the compacted turn.
