# Why mask environment replies in SFT and center binary scores in group RL? — Clean Companion Writeup

> **Domain:** `cmu-11768-ai-agents-concepts-research` · **Fundamental Limit:** `incentive_or_proxy_gap` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why does grading a helper on computer replies teach fake outputs, and why does a plain 0-or-1 score fail to punish bad moves?

In saved logs, the helper controls only its own choice, never the computer reply, so grading replies trains it to fake outputs. With a plain 0-or-1 score, failed runs multiply updates by zero and leave bad habits flat. Comparing a small group of tries against the group average pushes winners up and losers down.

## 2. 5-Rung Why-Ladder
1. **What changed:** Agent post-training masks out environment observation tokens during SFT and replaces raw 0/1 REINFORCE rewards with group-relative centered advantages (GRPO) across multiple rollouts per task.
2. **Why it helps:** Action-only masking focuses every gradient on controllable decisions instead of noisy stdout, while group-mean baselines turn failed rollouts on solvable tasks into negative updates without training a critic model.
3. **Why that matters:** It tightens the incentive_or_proxy_gap of sparse binary rewards: uncentered 0/1 rewards cannot penalize bad moves and over-weight trivial tasks, whereas group centering extracts directional signal from both wins and losses.
4. **Simple picture:** A chess student studies only the grandmaster's moves instead of memorizing the opponent's replies, then compares eight timed runs on the same hill against that hill's average.
5. **What would disprove it:** If unmasked stdout SFT produced zero hallucinated tool outputs and raw 0/1 REINFORCE matched group-centered GRPO learning speed on Number Search and TextCraft-Synth, action masking and group baselines would be unnecessary.

## 3. Analogy & Where It Breaks
- **Familiar example:** Rehearsing a stage play by memorizing only your own lines (not your partner's), then grading each rehearsal take against the average take of that same scene.
- **Where it breaks:** A director can still coach an actor when every take fails, whereas group-relative RL produces exactly zero gradient whenever all G rollouts on a hard task score 0.

## 4. Active-Recall Transfer Check
- **Scenario:** A team fine-tunes a terminal agent on 5,000 logs without masking stdout, then runs GRPO (G=8) on a benchmark where the base model solves 0% of tasks.
- **Question:** *What two distinct failure modes will occur, and how should the training recipe be fixed?*
- **Strong answer:** Identifies hallucinated stdout from unmasked SFT observations and zero-gradient stalling from all-zero GRPO groups; applies strict action-only loss masking plus an easier curriculum / SFT warm-start to create non-zero group reward variance.
- **Common misconception:** Assumes raising the learning rate or training longer will break out of all-zero GRPO batches.
