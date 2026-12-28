# cmu-11768-ai-agents-concepts-research — Why mask environment replies in SFT and center binary scores in group RL?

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

---

# Why mask environment replies in SFT and center binary scores in group RL?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** choice, reply, score, group, flat

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why does grading a helper on computer replies teach fake outputs, and why does a plain 0-or-1 score fail to punish bad moves?

In saved logs, the helper controls only its own choice, never the computer reply, so grading replies trains it to fake outputs. With a plain 0-or-1 score, failed runs multiply updates by zero and leave bad habits flat. Comparing a small group of tries against the group average pushes winners up and losers down.

## 5-Rung Why-Ladder (Fundamental Limit: `incentive_or_proxy_gap`)
1. **What changed:** Agent post-training masks out environment observation tokens during SFT and replaces raw 0/1 REINFORCE rewards with group-relative centered advantages (GRPO) across multiple rollouts per task.
2. **Why it helps:** Action-only masking focuses every gradient on controllable decisions instead of noisy stdout, while group-mean baselines turn failed rollouts on solvable tasks into negative updates without training a critic model.
3. **Why that matters:** It tightens the incentive_or_proxy_gap of sparse binary rewards: uncentered 0/1 rewards cannot penalize bad moves and over-weight trivial tasks, whereas group centering extracts directional signal from both wins and losses.
4. **Simple picture:** A chess student studies only the grandmaster's moves instead of memorizing the opponent's replies, then compares eight timed runs on the same hill against that hill's average.
5. **What would disprove it:** If unmasked stdout SFT produced zero hallucinated tool outputs and raw 0/1 REINFORCE matched group-centered GRPO learning speed on Number Search and TextCraft-Synth, action masking and group baselines would be unnecessary.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Rehearsing a stage play by memorizing only your own lines (not your partner's), then grading each rehearsal take against the average take of that same scene.
- **Where the analogy breaks:** A director can still coach an actor when every take fails, whereas group-relative RL produces exactly zero gradient whenever all G rollouts on a hard task score 0.
- **Boundary / counterexample:** When a task is too hard (0/G solve) or too easy (G/G solve), group variance is zero and GRPO produces zero gradient; outcome rewards also assign uniform credit across all turns.
- **Transfer puzzle:** A team fine-tunes a terminal agent on 5,000 logs without masking stdout, then runs GRPO (G=8) on a benchmark where the base model solves 0% of tasks. *What two distinct failure modes will occur, and how should the training recipe be fixed?*
  - *Strong answer:* Identifies hallucinated stdout from unmasked SFT observations and zero-gradient stalling from all-zero GRPO groups; applies strict action-only loss masking plus an easier curriculum / SFT warm-start to create non-zero group reward variance.
  - *Common misconception:* Assumes raising the learning rate or training longer will break out of all-zero GRPO batches.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Action-Only Loss Masking** (Grading only the helper's own choices while masking computer replies), **Group-Relative Policy Optimization (GRPO)** (Comparing a group of tries on the same puzzle against their group average without a critic)
- **Source:** `research/deep-surveys/trajectory-sft-and-group-rl.md` (SHA-256: `305cfdef09d9c9d9…`)
- **What proof does not establish:** When a task is too hard (0/G solve) or too easy (G/G solve), group variance is zero and GRPO produces zero gradient; outcome rewards also assign uniform credit across all turns.
