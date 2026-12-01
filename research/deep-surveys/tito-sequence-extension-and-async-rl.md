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
