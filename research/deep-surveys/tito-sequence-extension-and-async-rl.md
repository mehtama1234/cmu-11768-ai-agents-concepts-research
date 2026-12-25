# Exact ID Passing, Sequence Stitching, and Async Overlap Remove RL Training Bottlenecks

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Verified Local Sources:**
  - `raw-material/slides/text/lecture-12-rl-systems.txt` (43 pages, Apurva Gandhi — ID-In ID-Out (TITO), many-to-one ID-to-text mapping, sequence-extension property in Qwen3/3.5 chat templates, prefix trees `AReaL-DTA` / `ZoRRo` up to `9.43x` compression, async inference/trainer overlap with staleness corrections)
  - `raw-material/assignments/assignment-3/ASSIGNMENT.md` (`scottyrl`: Tinker API decoupling, SkyRL on Modal, `extension_suffix`, `stitch_trajectory`, `SyncTrainer`, `AsyncGRPOTrainer`, staleness=4 importance-weighting ablations `p43_number_search_async_stale4_iw` vs. `noiw`)
  - `analysis/why-ladder/tito_and_sequence_extension.json`
  - `analysis/why-ladder/async_grpo_stragglers_and_prefix_trees.json`
  - `experiments/results/summary.json` (`tito_and_async_grpo`)
- **Verification Lab:** `labs/lab06_tito_sequence_extension_and_async_rl.py`

## Why Do Multi-Turn Agent RL Runs Waste Most of Their Compute on Retokenization, Replay, and Straggler Waits?

Converting rollout IDs back to text and re-encoding them drifts from what the sampler actually produced, breaking sequence extension forces `O(T^2)` replay across turns, and synchronous batch barriers leave fast GPUs sitting idle waiting for the slowest episode.

1. **ID-In, ID-Out (TITO, L12 & A3):** Text-to-ID encoding is one-to-one, but ID-to-text decoding is many-to-one. Passing rollouts as strings from inference to trainer causes re-encoding drift that corrupts off-policy probability ratios; passing exact piece IDs plus sampling log-probabilities preserves training-inference parity.
2. **Sequence-Extension Stitching (L12 & A3):** When each turn's prompt strictly extends the previous prompt plus completion (`preserve_thinking_history: true`), an entire multi-turn episode stitches into **one** training sequence. Stripping prior `<think>` blocks breaks extension, forcing one separate sequence per turn (`7.15x` more processed work over `12` turns in `lab06`).
3. **Prefix-Tree Packing :** Merging shared multi-turn prefixes across a group of rollouts into a DFS prefix tree (`AReaL-DTA` / `ZoRRo`) compresses `tau^2-bench` rollouts by up to `9.43x` (up to `8.31x` vs. dense training).
4. **Async Producer-Consumer group-scored policy updates (L12 & A3):** Heavy-tailed straggler episodes leave synchronous GPUs idle (`25.4%` utilization in `lab06` vs. `92.4%` with async overlap). Overlapping rollouts with weight updates removes GPU idle waste, provided staleness is bounded and corrected via importance weighting.

## Deterministic Verification Evidence (`labs/lab06_tito_sequence_extension_and_async_rl.py`)
- Over `12` turns (`labs/lab06_tito_sequence_extension_and_async_rl.py`), sequence extension stitches the episode into `6,800` word-pieces versus `48,600` unstitched (`7.15x` less work).
- Async producer-consumer group-scored policy updates lifts GPU utilization from `25.4%` under straggler barriers to `92.4%`.

## Evidence Boundaries
- Unbounded staleness or omitting importance weighting causes off-policy lag collapse; exact stitching is still bounded by trainer maximum sequence length.

## Code-Level Walkthrough (`raw-material/assignments/code/assignment-3/scottyrl/`)
- **`scottyrl/datagen.py` (`extension_suffix`, `stitch_trajectory`, `trajectory_to_training_sequences`):** Checks whether turn `t+1`'s `prompt_tokens` is a strict ID extension of `accumulated` (previous prompt + completion). When true, stitches the whole episode into one masked `TokenSequence` with exact sampling log-probabilities (TITO); when false (e.g., `<|endoftext|>` stop or stripped `<think>` history), cleanly splits into separate training sequences.
- **`scottyrl/chat_templates/qwen3_5.jinja`:** Exposes `enable_thinking` and `preserve_thinking_history` template knobs so multi-turn rollouts can preserve sequence extension across turns.
- **`scottyrl/train/async_grpo.py` (`AsyncGRPOTrainer`):** Decouples `rollout_worker(results, task_iter)` from the learner via an async queue; `active_policy()` captures `(policy, version)` atomically, `collect_fresh_batch(results, stats)` discards entries exceeding max staleness, and `publish_policy(version)` snapshots updated weights in-flight.

## Primary arXiv Literature (Pinned from `raw-material/readings/arxiv-papers-digest.json`)
- **`[2310.08560]` (2023-10-12) MemGPT** — *MemGPT: Towards LLMs as Operating Systems* (Charles Packer, Sarah Wooders, Kevin Lin): Manages bounded context windows alongside external storage for long-horizon interactions.
- **`[2604.16529]` (2026-04-16) Scaling Test-Time Compute for Agentic Coding** — *Scaling Test-Time Compute for Agentic Coding* (Joongwon Kim, Wannan Yang, Kelvin Niu): Studies inference-time scaling on long-horizon software tasks.
- **`[2207.01206]` (2022-07-04) WebShop** — *WebShop: Towards Large-scale Real-World Web Interaction with Grounded Language Agents* (Shunyu Yao, Howard Chen, John Yang): Benchmarks multi-turn web actions in a realistic product environment.
- **`[2310.06770]` (2023-10-10) SWE-bench** — *SWE-bench: Can Language Models Resolve Real-World GitHub Issues?* (Carlos E. Jimenez, John Yang, Alexander Wettig): Evaluates multi-turn code editing against repository test suites.
- **`[2503.15478]` (2025-03-19) SWEET-RL** — *SWEET-RL: Training Multi-Turn LLM Agents on Collaborative Reasoning Tasks* (Yifei Zhou, Song Jiang, Yuandong Tian): Addresses multi-turn credit assignment in collaborative agent RL.
- **`[2603.01203]` (2026-03-01) How Well Does Agent Development Reflect Real-World Work?** — *How Well Does Agent Development Reflect Real-World Work?* (Zora Zhiruo Wang, Sanidhya Vijayvargiya, Aspen Chen): Audits how well agent benchmarks represent real labor-market tasks.
- **`[2510.01123]` (2025-10-01) PDR** — *Rethinking Thinking Steps: LLMs as Improvement Operators* (Lovish Madaan, Aniket Didolkar, Suchin Gururangan): Reuses reasoning steps as iterative improvement operators rather than unbounded chains.
