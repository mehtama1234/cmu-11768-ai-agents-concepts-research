# Sparse Multi-Turn Rewards, Baselines, and Group-Relative Advantages

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:sparse_reward_baseline_and_grpo`
- **Kind:** `course_concept`
- **Source:** `raw-material/slides/text/lecture-09-rl-basics.txt`
- **SHA-256:** `26f3ef8fade30eb6aeee3200262462187f63a73529c3d1492f7d4bf7a216ab28`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Instead of scaling policy gradients by raw binary 0/1 episode rewards (which give zero learning signal on failed rollouts), group-relative RL samples multiple rollouts per task and centers each reward against the group mean.
2. **Why it helps:** Centering against the group mean turns failed rollouts on solvable tasks into negative advantages (pushing bad moves down) and prevents easy tasks that succeed 95% of the time from overwhelming updates on hard tasks.
3. **Why that matters (`incentive_or_proxy_gap` limit):** Sparse binary task outcomes give noisy, uninformative gradients when uncentered; group-relative baselines extract both positive and negative directional signal from the same binary verifier without training a separate critic network.
4. **Simple picture:** Comparing eight runners on the same hilly track against that track's average time instead of giving a trophy to everyone who finishes and ignoring anyone who trips.
5. **Disproof test:** If raw 0/1 REINFORCE without a baseline learned at the same speed and stability as group-centered GRPO on Number Search and TextCraft-Synth, or if tasks with 0% or 100% group pass rate still produced non-zero group-relative gradients, the baseline explanation would fail.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `score`, `average`, `group`, `push`, `flat`
- **Question & purpose:** If a helper gets 1 point for winning and 0 for failing, why does naive score-weighted practice never teach it to avoid bad moves?
- **Plain answer:** Multiplying a bad move by a zero score leaves the update flat, so the helper never learns to push bad moves down. Run a small group of tries on the same puzzle and compare each score to the group average. Now winners get pushed up and losers get pushed down.
- **Answer-changing condition:** If every try in the group fails or every try succeeds, the group average equals every score and the update goes flat again.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Grading a quiz on a curve within the same problem set so a tough question rewards anyone who beats the class average.
- **What the analogy does NOT preserve:** A teacher can still read a student's work when the whole class scores zero, whereas group-relative RL gets zero gradient on all-fail prompts unless curriculum or hints bridge the gap.
- **Unfamiliar transfer puzzle:** A team runs group-relative RL with group size G=8 on a benchmark where the base model solves 0% of hard tasks. Training loss stays near zero for 500 steps. Why?
- **Same mechanism:** Both hit the incentive_or_proxy_gap / zero-variance limit: when all G rollouts receive reward 0, every centered advantage is identically 0, producing zero gradient.

### Transfer Rubric

- **Strong:** Explains that identical rewards across all G rollouts yield zero centered advantage and zero gradient, and recommends easier curriculum tasks, SFT warm-start, or dense partial rewards.
- **Partial:** Notes the tasks are too hard for the base model without connecting it to zero variance in group-relative advantages.
- **Misconception:** Assumes increasing the learning rate will force the model to learn from all-zero batches.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **REINFORCE vs. GRPO Advantage** | Replacing raw episode reward with group-centered (and optionally normalized) advantage across G rollouts of the same prompt. |
| **Sparse Binary Outcome Reward** | Giving 1 only when the entire multi-turn episode succeeds and 0 otherwise, as in Number Search and TextCraft-Synth. |

### Evidence Boundaries

- **Boundaries:** Group-relative advantages eliminate the critic model's memory footprint but still assign uniform credit across all turns in a long trajectory unless combined with turn-level credit methods.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - L9 slides (lecture-09-rl-basics.txt) & L11 slides (lecture-11-rl-advanced.txt): Number Search running example, zero-update failure of raw 0/1 REINFORCE, baseline shifting, and GRPO.
  - A3 ASSIGNMENT.md (`scottyrl/advantages.py`): Students implement REINFORCE vs. GRPO and run controlled ablations (`p2a_number_search_reinforce` vs. `p2b_number_search_grpo`, `g=2` vs. `g=8`).
