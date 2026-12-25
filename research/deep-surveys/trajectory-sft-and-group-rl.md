# Action Loss Masking and Group-Centered Rewards Stop Wasted Gradients in Agent Training

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Verified Local Sources:**
  - `raw-material/slides/text/lecture-08-sft.txt` (49 pages, Yueqi Song — Trajectory as recorded data, action vs. observation loss masking, rejection sampling)
  - `raw-material/slides/text/lecture-09-rl-basics.txt` (46 pages — Number Search running example, zero-update failure of uncentered 0/1 REINFORCE, baselines, group-scored policy updates)
  - `raw-material/slides/text/lecture-11-rl-advanced.txt` (58 pages — Advanced RL algorithms, bug-fixing RL task, off-policy clipping and credit assignment)
  - `raw-material/assignments/assignment-3/ASSIGNMENT.md` (`scottyrl/advantages.py`, `scottyrl/datagen.py`, Number Search exact binary-search budget `ceil(log2(high-low+2))`, TextCraft-Synth, `p2a_number_search_reinforce` vs. `p2b_number_search_grpo`)
  - `analysis/why-ladder/trajectory_sft_action_masking.json`
  - `analysis/why-ladder/sparse_reward_baseline_and_grpo.json`
- **Verification Lab:** `labs/lab05_trajectory_sft_and_group_rl.py`

## Why Do Standard Imitation Training and Raw 0/1 Rewards Stall on Multi-Turn Agents?

In multi-turn trajectories, `85.0%` of the text can be environment outputs that the model cannot control, while raw `0/1` outcome rewards multiply every failed attempt by zero and give zero signal to push down bad moves.

1. **Observation Loss Masking in Trajectory example-following training :** Multi-turn logs interleave model actions with environment observations. Computing training error on observation pieces wastes capacity and teaches the model to invent fake tool outputs; masking observations restricts weight updates strictly to assistant choices.
2. **Why Raw 0/1 REINFORCE Stalls on Failures :** With binary outcome reward `r in {0, 1}`, a failed timeout rollout multiplies the weight nudge by `0`, giving zero signal to suppress bad moves, while easy tasks (`95%` solve rate) dominate positive updates.
3. **Group-Relative Advantage Centering (L9, L11, A3):** Sampling `G` rollouts per task and centering against the group mean (`A_i = r_i - mean(r)`) turns failed rollouts on solvable tasks into negative updates and normalizes difficulty without training a separate value critic.
4. **Zero-Variance Degeneracy (L9, L11):** When all `G` rollouts fail (`0%` pass) or all succeed (`100%` pass), every group-centered advantage is identically `0`, requiring curriculum, example-following training warm-start, or denser shaping.

## Deterministic Verification Evidence (`labs/lab05_trajectory_sft_and_group_rl.py`)
- In `labs/lab05_trajectory_sft_and_group_rl.py`, unmasked example-following training wastes `85.0%` of loss on uncontrollable stdout, whereas masked example-following training reduces observation loss share to `0.0%`.
- Across `6` failures in a group, raw `0/1` REINFORCE produces `0` negative updates, whereas group-scored policy updates produces `6` negative updates (`-0.25` fail advantage, `+0.75` win advantage)—until an all-zero group collapses total gradient signal to `0.0`.

## Evidence Boundaries
- Group-relative binary outcome RL eliminates critic memory overhead but assigns uniform credit across all turns in a long episode unless paired with turn-level credit assignment.

## Code-Level Walkthrough (`raw-material/assignments/code/assignment-3/scottyrl/`)
- **`scottyrl/advantages.py` (`compute_group_advantages(rewards, method)`):** Computes per-trajectory advantages over a group of `G` rollouts for one task, supporting raw `reinforce` (binary `0/1` reward) vs. group-centered scoring (`r_i - mean(r)`), isolating why uncentered `0/1` rewards stall on failed rollouts and why all-zero groups collapse gradient variance to `0`.
- **`scottyrl/train/sync.py` (`SyncTrainer`):** Implements `collect_batch(policy)` → `build_batch(groups)` → `update(seqs)` → `evaluate_now(policy)` over `Qwen/Qwen3.5-4B` (LoRA rank `32`) on Number Search and TextCraft-Synth.

## Primary arXiv Literature (Pinned from `raw-material/readings/arxiv-papers-digest.json`)
- **`[2308.08998]` (2023-08-17) ReST** — *Reinforced Self-Training (ReST) for Language Modeling* (Caglar Gulcehre, Tom Le Paine, Srivatsan Srinivasan): Alternates offline rollout generation with filtered policy updates for preference alignment.
- **`[2511.19399]` (2025-11-24) DR Tulu** — *DR Tulu: Reinforcement Learning with Evolving Rubrics for Deep Research* (Rulin Shao, Akari Asai, Shannon Zejiang Shen): Trains open deep-research agents with evolving multi-step rubrics.
- **`[2402.03300]` (2024-02-05) DeepSeekMath** — *DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models* (Zhihong Shao, Peiyi Wang, Qihao Zhu): Introduces Group Relative Policy Optimization (group-scored policy updates) to replace the value critic with group baselines.
- **`[2503.20783]` (2025-03-26) DrGRPO** — *Understanding R1-Zero-Like Training: A Critical Perspective* (Zichen Liu, Changyu Chen, Wenjun Li): Analyzes length and difficulty biases in group-relative policy updates.
- **`[2312.06585]` (2023-12-11) ReST-EM** — *Beyond Human Data: Scaling Self-Training for Problem-Solving with Language Models* (Avi Singh, John D. Co-Reyes, Rishabh Agarwal): Scales self-training on verified problem-solving trajectories beyond human-written demonstrations.
