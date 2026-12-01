# Deep Survey: Action-Masked Trajectory SFT & Group-Relative RL (CMU 11-768 L8, L9, L11, A3 Parts 1–2)

## Verified Local Sources
- `raw-material/slides/text/lecture-08-sft.txt` (49 pages, Yueqi Song — Trajectory as recorded data, action vs. observation loss masking, rejection sampling)
- `raw-material/slides/text/lecture-09-rl-basics.txt` (46 pages — Number Search running example, zero-update failure of uncentered 0/1 REINFORCE, baselines, GRPO)
- `raw-material/slides/text/lecture-11-rl-advanced.txt` (58 pages — Advanced RL algorithms, bug-fixing RL task, off-policy clipping and credit assignment)
- `raw-material/assignments/assignment-3/ASSIGNMENT.md` (`scottyrl/advantages.py`, `scottyrl/datagen.py`, Number Search exact binary-search budget `ceil(log2(high-low+2))`, TextCraft-Synth, `p2a_number_search_reinforce` vs. `p2b_number_search_grpo`)
- `analysis/why-ladder/trajectory_sft_action_masking.json`
- `analysis/why-ladder/sparse_reward_baseline_and_grpo.json`

## Core Technical Findings (Grounded in Local Files)
1. **Observation Loss Masking in Trajectory SFT (L8, A3):** Multi-turn logs interleave model actions with environment observations. Computing loss on observation tokens wastes capacity and teaches the model to hallucinate fake tool outputs; masking observations restricts gradients strictly to assistant choices.
2. **Why Raw 0/1 REINFORCE Stalls on Failures (L9, A3):** With binary outcome reward `r in {0, 1}`, a failed timeout rollout multiplies the gradient by `0`, giving zero signal to suppress bad moves, while easy tasks (95% solve rate) dominate positive updates.
3. **Group-Relative Advantage Centering (L9, L11, A3):** Sampling `G` rollouts per task and centering against the group mean (`A_i = r_i - mean(r)`) turns failed rollouts on solvable tasks into negative updates and normalizes difficulty without training a separate value critic.
4. **Zero-Variance Degeneracy (L9, L11):** When all `G` rollouts fail (0% pass) or all succeed (100% pass), every group-centered advantage is identically `0`, requiring curriculum, SFT warm-start, or denser shaping.

## Evidence Boundaries
- Group-relative binary outcome RL eliminates critic memory overhead but assigns uniform credit across all turns in a long episode unless augmented with turn-level credit assignment.
