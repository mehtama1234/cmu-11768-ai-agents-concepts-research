# cmu-11768-ai-agents-concepts-research — Why do RL GPUs sit idle on stragglers and break on string round-trips?

# Deep Survey: Agentic RL Systems — TITO, Sequence Extension, Prefix Trees & Async GRPO (CMU 11-768 L12, A3)

## Verified Local Sources
- `raw-material/slides/text/lecture-12-rl-systems.txt` (43 pages, Apurva Gandhi — Token-In Token-Out (TITO), many-to-one detokenization, sequence-extension property in Qwen3/3.5 chat templates, prefix trees `AReaL-DTA` / `ZoRRo` up to 9.43x compression, async inference/trainer overlap with staleness corrections)
- `raw-material/assignments/assignment-3/ASSIGNMENT.md` (`scottyrl`: Tinker API decoupling, SkyRL on Modal, `extension_suffix`, `stitch_trajectory`, `SyncTrainer`, `AsyncGRPOTrainer`, staleness=4 importance-weighting ablations `p43_number_search_async_stale4_iw` vs. `noiw`)
- `analysis/why-ladder/tito_and_sequence_extension.json`
- `analysis/why-ladder/async_grpo_stragglers_and_prefix_trees.json`
- `experiments/results/summary.json` (`tito_and_async_grpo`)

## Core Technical Findings (Grounded in Local Files)
1. **Token-In, Token-Out (TITO, L12 & A3):** Tokenization is one-to-one, but detokenization is many-to-one. Passing rollouts as strings from inference to trainer causes retokenization drift that corrupts off-policy logprob ratios; passing exact token IDs + sampling logprobs preserves training-inference parity.
2. **Sequence-Extension Stitching (L12 & A3):** When each turn's prompt strictly extends the previous prompt plus completion (`preserve_thinking_history: true`), an entire multi-turn episode stitches into **one** training sequence. Stripping prior `<think>` blocks breaks extension, forcing one sequence per turn (5.63x redundant token processing over 12 turns in our local verification).
3. **Prefix-Tree Packing (L12):** Merging shared multi-turn prefixes across a group of rollouts into a DFS prefix tree (`AReaL-DTA` / `ZoRRo`) compresses `tau^2-bench` rollouts by up to `9.43x` (up to `8.31x` vs. dense training).
4. **Async Producer-Consumer GRPO (L12 & A3):** Heavy-tailed straggler episodes leave synchronous GPUs idle (29.0% utilization vs. 92.4% with async overlap in our lab). Overlapping rollouts with weight updates fixes GPU idle waste, provided staleness is bounded and corrected via importance weighting.

## Evidence Boundaries
- Unbounded staleness or omitting importance weighting causes off-policy policy-lag collapse; exact stitching is still bounded by trainer max sequence length.

---

# Why do RL GPUs sit idle on stragglers and break on string round-trips?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** wait, idle, pieces, stale, stitch

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why do training computers sit mostly idle during agent practice, and why does saving plain text instead of exact pieces wreck updates?

One slow episode forces every other machine to wait idle at the finish line, so overlapping generation with updates keeps GPUs busy—as long as stale runs are bounded and adjusted. Passing exact token pieces instead of plain text keeps training matched to sampling and lets all turns stitch into one pass.

## 5-Rung Why-Ladder (Fundamental Limit: `waiting_or_movement`)
1. **What changed:** Agent RL systems transport rollouts as exact token IDs (TITO), stitch prefix-extending turns into single sequences or prefix trees, and overlap rollout workers with async trainer updates under bounded staleness.
2. **Why it helps:** TITO prevents many-to-one retokenization logprob drift, sequence stitching and prefix trees avoid recomputing shared prefixes, and async producer-consumer queues eliminate straggler barrier idle time.
3. **Why that matters:** It removes the waiting_or_movement wall of distributed agent RL: sync barriers drop GPU utilization to 29.0% under stragglers vs. 92.4% async, sequence extension cuts 12-turn token work 5.63x, and prefix trees compress multi-turn rollouts up to 9.43x.
4. **Simple picture:** A restaurant kitchen sends finished plates out as they cook instead of holding seven salads under a heat lamp for one slow steak, while passing exact printed tickets instead of shouting orders down the hall.
5. **What would disprove it:** If all agent episodes finished in identical wall-clock time, if string detokenization always round-tripped to identical token IDs, and if stripping prior turns never split stitched sequences, async TITO RL would offer zero speedup or stability gain.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** An assembly line with a small FIFO buffer so one slow station does not freeze the whole plant, plus an expiration stamp that discards parts that sit too long.
- **Where the analogy breaks:** Physical parts do not shift their probability distribution when a machine is tuned, whereas stale RL rollouts were sampled from an older policy and bias gradients unless importance-weighted or dropped.
- **Boundary / counterexample:** If max staleness is too loose or importance weighting is disabled, off-policy lag destabilizes training; episodes longer than trainer memory still require chunking or context parallelism.
- **Transfer puzzle:** An RL team enables async GRPO to fix 30% GPU utilization, sets max staleness to 16 with importance weighting off, and strips prior `<think>` history in the chat template. *Why does training both slow down per step and collapse in reward, and what three fixes restore speed and stability?*
  - *Strong answer:* Tightens staleness cap (e.g., <=4), enables off-policy importance weighting, and preserves thinking history / TITO so sequence-extension stitching merges multi-turn episodes into single sequences without retokenization drift.
  - *Common misconception:* Assumes shorter per-turn prompts always speed up multi-turn RL training.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Token-In, Token-Out (TITO)** (Transporting exact token pieces instead of plain text between sampler and trainer), **Sequence-Extension Stitching & Prefix Trees (AReaL-DTA)** (Merging shared turn prefixes into one pass or tree to avoid repeated attention work), **Async Producer-Consumer GRPO** (Overlapping rollout workers with weight updates under bounded staleness and importance weighting)
- **Source:** `research/deep-surveys/tito-sequence-extension-and-async-rl.md` (SHA-256: `ca7f0720f7c579b3…`)
- **What proof does not establish:** If max staleness is too loose or importance weighting is disabled, off-policy lag destabilizes training; episodes longer than trainer memory still require chunking or context parallelism.
