# Deep Survey: Quadratic Context Growth, KV-Cache Prefix Stability & Compaction (CMU 11-768 L1, L3, A1 Part 2)

## Verified Local Sources
- `raw-material/slides/text/lecture-03-long-context.txt` (54 pages — Quadratic input from linear history growth, KV-cache pricing, context compaction, sub-agent context isolation)
- `raw-material/slides/text/lecture-01-agents.txt` (OpenClaw unapproved inbox-deletion failure after context compaction dropped a standing user rule)
- `raw-material/assignments/assignment-1/ASSIGNMENT.md` (Part 2.1 — `compact_context` triggered at 6,000 tokens on SWE-bench `django__django-15368`, keeping system/task and latest tool step verbatim)
- `analysis/why-ladder/kv_cache_prefix_and_context_compaction.json`
- `experiments/results/summary.json` (`kv_prefix_and_compaction`)

## Core Technical Findings (Grounded in Local Files)
1. **Quadratic Prefill Economics (L3):** Appending linear per-turn tool outputs across `T` turns forces the model to re-read `O(T^2)` total input tokens unless earlier KV states are cached.
2. **KV-Cache Prefix Stability (L3):** Provider prompt caching discounts repeated leading prefixes sharply (~90% read discount in standard pricing), but mutating even a single token near the top of the prompt (e.g., live timestamps or dynamic system-prompt edits) invalidates the entire downstream cache.
3. **Compaction & Constraint Survival (L1, A1 Part 2):** Summarizing old middle turns once context crosses a threshold (e.g., 6,000 tokens in A1) bounds prompt length, yet lossy summarization risks dropping standing user instructions (the OpenClaw inbox-deletion incident). Pinned system rules, task specs, and the latest tool step must remain verbatim outside the summarized prefix.
4. **Sub-Agent Context Isolation (L1, L3):** Delegating noisy exploration sub-tasks to a sub-agent lets the sub-agent hold bulky intermediate traces and return only a compact summary to the parent context.

## Evidence Boundaries
- Exact dollar savings depend on provider KV-cache TTL and discount schedules; aggressive compaction too early can drop subtle debugging clues needed later in the trajectory.
