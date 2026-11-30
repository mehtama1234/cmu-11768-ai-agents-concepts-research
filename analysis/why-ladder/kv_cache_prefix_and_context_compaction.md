# Quadratic Context Growth, KV-Cache Prefix Stability, and Compaction

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:kv_cache_prefix_and_context_compaction`
- **Kind:** `course_concept`
- **Source:** `raw-material/slides/text/lecture-03-long-context.txt`
- **SHA-256:** `203ecacaf29dee909836a29771dc3a30711ab0f8d1cf1a5dfb793e55cd2c80c9`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Long-running agents keep their early prompt prefix byte-identical across turns so the inference engine reuses cached attention states, and summarize old middle turns once context crosses a token threshold while pinning standing rules verbatim.
2. **Why it helps:** Reusing an unchanged prefix avoids recomputing attention over every past turn on every step, and summarizing old tool logs bounds prompt length so later turns do not drown in quadratic token bills.
3. **Why that matters (`waiting_or_movement` limit):** In a 30-turn loop, linear history growth creates quadratic total input tokens; our local lab shows breaking prefix stability costs 238.5k billable tokens vs. 36.1k with stable caching (84.9% reduction) and 38.7k with 6k-token compaction.
4. **Simple picture:** Reading a book by photocopying every previous chapter onto the desk before reading each new page—unless you keep a bookmark on the desk (cache) and replace finished chapters with a short index card (compaction) without erasing the house rules.
5. **Disproof test:** If mutating the top of a prompt mid-run incurred zero latency or token-cost penalty, or if lossy summarization never dropped standing user constraints, prefix stability and rule pinning would not matter.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `notes`, `reuse`, `summary`, `rules`, `cost`
- **Question & purpose:** Why does a thirty-step helper suddenly get slow and expensive, and why can summarizing its notes make it forget a clear safety rule?
- **Plain answer:** Every new step rereads all older notes, so total reading work grows fast. Keeping early notes unchanged lets the system reuse prior work and cut cost sharply. When you shrink old notes into a summary, pin strict rules outside the summary so they never vanish.
- **Answer-changing condition:** If you edit a single line at the top of the notes every turn, reuse breaks and you pay full reading cost all over again.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** A shift handoff at a clinic where nurses keep the patient's allergy wristband fixed on the chart while condensing yesterday's hourly logs onto one sheet.
- **What the analogy does NOT preserve:** A human nurse might still remember an allergy from memory after the sheet is condensed, whereas a stateless language model has zero memory outside the current prompt window.
- **Unfamiliar transfer puzzle:** An engineering team inserts the current wall-clock timestamp at line 1 of its agent's system prompt on every turn and triggers auto-summarization every 10 turns. What two bugs will they see?
- **Same mechanism:** Both hit waiting_or_movement and information loss: a changing line-1 timestamp invalidates prefix reuse on every turn, and unpinned compaction risks erasing standing instructions.

### Transfer Rubric

- **Strong:** Identifies that line-1 timestamps break prefix cache reuse on every step (spiking cost/latency) and warns that repeated summaries can drop standing constraints unless pinned verbatim.
- **Partial:** Spots the timestamp cache-busting issue or the summary loss issue, but not both.
- **Misconception:** Thinks moving the timestamp by a few bytes only affects the cost of those few tokens.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **KV-Cache Prefix Stability** | Keeping the leading tokens of a multi-turn prompt identical so cached key-value attention tensors are reused instead of recomputed. |
| **Context Compaction** | Replacing older middle turns with a compact working summary while keeping the system prompt, task, and latest tool step verbatim. |

### Evidence Boundaries

- **Boundaries:** The local lab models fixed per-turn token increments and a 90% cache-read discount; real provider discounts and compaction compression ratios vary by task and model.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - L3 slides (lecture-03-long-context.txt): 'Quadratic input from linear history growth', KV-cache pricing comparisons, and production compaction designs.
  - L1 & A1 Part 2.1: OpenClaw inbox-deletion failure after compaction dropped a user constraint; 6,000-token compaction trigger on django__django-15368.
