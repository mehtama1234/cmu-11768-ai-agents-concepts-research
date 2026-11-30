# Supervised Fine-Tuning on Agent Trajectories: Masking Observations

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:trajectory_sft_action_masking`
- **Kind:** `course_concept`
- **Source:** `raw-material/slides/text/lecture-08-sft.txt`
- **SHA-256:** `534fc5942b8b036cc958ef599e77563a7c9ea40f5f32c271b96b24f01a6444c1`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** When fine-tuning an agent on recorded multi-turn trajectories, the training loss is computed only on the assistant's own reasoning and action tokens while masking out all environment observation and tool-output tokens.
2. **Why it helps:** Masking observation tokens stops the model from wasting capacity trying to predict unpredictable external outputs (like file contents or compiler errors) and focuses every gradient step on choosing the right next action.
3. **Why that matters (`sample_support` limit):** Training examples are finite and expensive; imitating noisy environment text dilutes learning signal and teaches the model to hallucinate tool responses instead of waiting for real ones.
4. **Simple picture:** A chess student studies grandmaster games by practicing only the grandmaster's moves, not memorizing the opponent's replies as if the student controlled both sides.
5. **Disproof test:** If computing cross-entropy loss over raw tool-output logs produced higher real-environment solve rates and zero hallucinated tool outputs compared to action-only masking, observation masking would be unnecessary.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `choice`, `reply`, `grade`, `copy`, `fake`
- **Question & purpose:** When training a helper from saved transcripts, why must you hide the computer's replies from the grading score?
- **Plain answer:** In a saved session, the helper only controls its own choice, never the computer's reply. If you grade the helper on predicting the reply, it wastes effort trying to copy random output and learns to fake replies. Grade only the helper's own choices.
- **Answer-changing condition:** Even with clean grading, copying saved runs only teaches what is already in the examples; if the examples never show recovery from errors, the helper freezes when it goes off script.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Rehearsing a play by memorizing only your own lines while reading your scene partner's lines solely as cues.
- **What the analogy does NOT preserve:** In a play your partner's lines are fixed, whereas in an agent environment small differences in your actions produce brand-new environment states not seen in the training transcripts (exposure bias).
- **Unfamiliar transfer puzzle:** A team fine-tunes a coding model on 5,000 successful terminal logs without masking stdout. At deployment, the model starts typing fake 'pytest: 12 passed' messages right after editing a file. Why?
- **Same mechanism:** Both hit sample_support and loss-mask mismatch: unmasked observation tokens trained the model to generate environment outputs as if they were its own actions.

### Transfer Rubric

- **Strong:** Explains that unmasked tool outputs trained the model to imitate stdout, recommends applying a strict action-only loss mask, and notes that SFT still needs error-recovery traces or RL for off-distribution states.
- **Partial:** Spots that stdout shouldn't be generated and suggests post-processing stop tokens without fixing the training loss mask.
- **Misconception:** Thinks training on all tokens gives the model a better world model of terminal output for free.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Loss Masking on Agent Trajectories** | Setting loss weight to 1 on assistant action/reasoning tokens and 0 on system, user, and tool-observation tokens. |
| **Rejection Sampling / Filtered SFT** | Collecting candidate trajectories, keeping only verified successes, and fine-tuning on their masked action tokens. |

### Evidence Boundaries

- **Boundaries:** SFT with action masking teaches imitation of demonstrated paths but cannot easily learn from failed attempts or discover strategies absent from the demonstration dataset.
- **Verification script:** `none`
- **Source spans:**
  - L8 slides (lecture-08-sft.txt, Yueqi Song, 49 pages): 'A trajectory as recorded data', action vs. observation token masking, and trajectory curation limits.
  - A3 ASSIGNMENT.md (`scottyrl/datagen.py`): Builds TokenSequence objects with explicit loss masks separating assistant tokens from environment observations.
