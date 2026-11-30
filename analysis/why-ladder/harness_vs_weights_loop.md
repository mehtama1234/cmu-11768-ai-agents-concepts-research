# Harness First, Weights Second: The Agent Loop Tradeoff

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:harness_vs_weights_loop`
- **Kind:** `course_concept`
- **Source:** `raw-material/slides/text/lecture-01-agents.txt`
- **SHA-256:** `724ad7ef0fdd634309736a8731c1ff42777674ce55e679971aae2f6ad7f42dfc`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Instead of waiting to retrain a language model for every failure, builders wrap the model in an iterative observe-think-act loop (harness) that checks outputs, retries failed calls, and manages state, then absorb stable fixes into training later.
2. **Why it helps:** External loop checks intercept bad actions right after they happen and feed real environment errors back into the next turn, letting a fixed model recover without updating a single weight.
3. **Why that matters (`feedback_or_delay` limit):** It shortens the feedback loop from weeks of GPU retraining to minutes of code edits, while revealing which recurring errors justify permanent weight updates.
4. **Simple picture:** A kitchen adds a printed checklist and timer beside a new cook today so dishes stop burning, then trains the cook over months until the checklist is no longer needed.
5. **Disproof test:** If retraining a model from scratch were cheaper and faster than editing loop code, or if wrapping a model in error-checking loops never raised task completion on unseen bugs, harness-first iteration would lose its advantage.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `loop`, `guardrails`, `mistakes`, `habits`, `workbench`
- **Question & purpose:** When a software helper keeps making the same mistake, should you rewrite the helper's habits or put guardrails around its workbench first?
- **Plain answer:** Put guardrails on the workbench first so the loop catches mistakes right away. Changing deep habits takes time and money you rarely have on day one. Once you see which mistakes repeat every week, train those fixes into the helper's habits.
- **Answer-changing condition:** If the helper cannot follow even simple workbench rules, no outer guardrail can save it until its core habits are trained.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Adding a spell-checker and pre-flight checklist to a print shop before sending staff back to typography school.
- **What the analogy does NOT preserve:** Human staff learn passively from seeing checklist warnings over time, whereas a frozen language model resets every session and repeats the same mistake forever unless weights or saved rules change.
- **Unfamiliar transfer puzzle:** A warehouse robot arm often drops wet boxes. Engineers can either spend two months retraining its vision policy or add a gripper slip sensor and retry loop this afternoon. Which comes first and when should they still retrain?
- **Same mechanism:** Both face feedback_or_delay: an outer loop fixes failures immediately with cheap feedback, while retraining is reserved for persistent errors that outer retries cannot cheaply absorb.

### Transfer Rubric

- **Strong:** Starts with the slip-sensor retry loop for immediate recovery, logs failure traces, and schedules policy retraining once recurring slip patterns justify the training cost.
- **Partial:** Picks the retry loop for speed but never explains when or why permanent retraining becomes necessary.
- **Misconception:** Assumes outer guardrails are a permanent substitute for improving the underlying model.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Agent Harness / ReAct Loop** | The outer program loop that sends observations to the model, runs its requested actions, and feeds tool results back. |
| **Harness-to-Weights Migration** | Solving an agent failure in surrounding code first, then folding that capability into model fine-tuning or RL once data and compute allow. |

### Evidence Boundaries

- **Boundaries:** Lecture 1 frames harness-first as an empirical engineering pattern, not a universal law; tasks requiring deep new reasoning still hit a ceiling without training.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - L1 slides (pages 1-39): Defines agents as observe-reason-act loops and contrasts building capabilities via LLM training vs. harness engineering.
  - A1 ASSIGNMENT.md Part 1.1-1.2: Students implement domain-agnostic Agent.build_prompt and Agent.run ReAct loop with step_limit and finished flag.
