# Evaluating Multi-Step Agents: Macro-MCC and Grounded Validators

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:terminal_exclusion_macro_mcc_eval`
- **Kind:** `course_concept`
- **Source:** `raw-material/assignments/assignment-2/ASSIGNMENT.md`
- **SHA-256:** `e7b30362645f95550ec403e2833b48179796208173906aeddf86da7a347e9907`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Assignment 2 scores multi-step data-visualization agent validators across four distinct error families (`execution_failure`, `wrong_data`, `wrong_chart`, `hard_to_read`) using terminal-exclusion macro Matthews Correlation Coefficient (MCC) over single-run trajectories plus rendered figures.
2. **Why it helps:** MCC penalizes rubber-stamp validators that exploit class imbalance by always saying 'pass', while excluding terminal execution crashes from chart-quality families prevents double-counting missing figures as visual design errors.
3. **Why that matters (`incentive_or_proxy_gap` limit):** Naive accuracy hides useless judges: in our local A2 simulation over 200 runs, a rubber-stamp validator that flags zero errors scores 80.7% macro accuracy yet exactly 0.000 macro-MCC, whereas a grounded validator reaches 0.818 macro-MCC.
4. **Simple picture:** A fire-alarm inspector who writes 'safe' on every building gets 90% accuracy because most buildings are not on fire, yet fails completely at the only job that matters—spotting real hazards.
5. **Disproof test:** If raw accuracy cleanly separated rubber-stamp judges from real error detectors on imbalanced agent failure datasets, or if grading a single final screenshot without the trajectory caught wrong data aggregations, macro-MCC and trajectory inspection would be unnecessary.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `rare`, `blind`, `judge`, `score`, `balance`
- **Question & purpose:** How can an automated judge get over eighty percent accuracy while catching zero real mistakes?
- **Plain answer:** When most runs have no error in a given category, a blind judge that always says 'looks fine' gets a high accuracy score while catching nothing. A balanced score checks both hits and misses across rare errors, exposing empty rubber-stamping right away.
- **Answer-changing condition:** If a small test set has zero real errors in a category, even a balanced score cannot tell a sharp judge from a blind one.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Testing a smoke detector only on days with no smoke—it stays quiet every day, so you never learn if the battery is dead.
- **What the analogy does NOT preserve:** A smoke detector has one binary trigger, whereas an agent validator must separate fatal crashes from subtle data-filtering bugs and visual clipping across both code traces and final images.
- **Unfamiliar transfer puzzle:** A team evaluates a SQL-agent judge on 500 runs where only 6% have silent join-duplication bugs. A new prompt raises judge accuracy from 91% to 94% because it stops flagging join bugs altogether. What metric catches this regression?
- **Same mechanism:** Both hit incentive_or_proxy_gap: raw accuracy rewards majority-class collapse on rare failures, while MCC drops to 0 when predictions become constant.

### Transfer Rubric

- **Strong:** Identifies majority-class collapse under raw accuracy, switches to MCC (or balanced precision/recall per error family), and verifies both positive and negative class support.
- **Partial:** Notices the judge stopped catching bugs and suggests checking recall, without explaining why accuracy rose or how MCC handles both classes symmetrically.
- **Misconception:** Treats a 3% accuracy gain as proof the new judge prompt is an improvement.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Matthews Correlation Coefficient (MCC)** | A balanced correlation score in [-1, 1] over TP/TN/FP/FN that equals 0 for constant rubber-stamp predictors. |
| **Terminal Exclusion (`execution_failure`)** | Excluding runs with no valid output figure from downstream visual/data error categories so one crash is not scored four times. |

### Evidence Boundaries

- **Boundaries:** MCC measures classification correlation only; A2 explicitly notes that the quality of grounded evidence in validator explanations must be audited separately.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - A2 ASSIGNMENT.md (lines 33-108): Fixed validator model `Qwen/Qwen3-VL-30B-A3B-Instruct-FP8`, 4 error families, terminal `execution_failure` exclusion, and `macro_mcc` formula.
