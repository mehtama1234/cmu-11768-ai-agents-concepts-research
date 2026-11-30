# Repeated Sampling Pass@k, Verifier Ceilings, and Harness Optimization

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:pass_at_k_verifier_ceiling_and_harness_opt`
- **Kind:** `course_concept`
- **Source:** `raw-material/slides/text/lecture-20-search-basics.txt`
- **SHA-256:** `d354f46fb7a2d7fb9ee52571989233cfc3a90ec6d6d0f9350f54d12d04bc023a`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** At inference time, systems sample `k` independent trajectories, select or distill them using outcome verifiers, execution-output voting, Parallel-Distill-Refine (PDR), or Recursive Tournament Voting (RTV)—and can even use a proposer agent to iteratively edit the harness code over fixed model weights.
2. **Why it helps:** Independent sampling raises the probability that at least one attempt solves the task (`1 - (1-p)^k`), while distillation (PDR/RTV) merges partial insights across candidates instead of throwing away near-miss runs.
3. **Why that matters (`incentive_or_proxy_gap` limit):** Extra sampling hits a hard ceiling set by verifier false positives: in our local L20 lab (`p=0.20, q=0.90, r=0.15`), oracle `Pass@64` reaches 1.000, yet verifier-selected accuracy plateaus at 0.600 because false accepts flood the candidate pool.
4. **Simple picture:** Hiring sixty-four lockpickers guarantees someone opens the safe, but if the night guard mistakes ten broken locks for opened ones, hiring more pickers will not raise your odds of picking the real winner.
5. **Disproof test:** If scaling `k` from 4 to 256 kept raising verifier-selected accuracy toward 100% even when the verifier had a 15% false-positive rate, verifier error would not cap test-time scaling.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `tries`, `picker`, `fool`, `ceiling`, `share`
- **Question & purpose:** If trying a hard problem sixty-four times almost always produces one right answer, why does the final picked answer still get stuck?
- **Plain answer:** More tries make it likely that one try succeeds, but a noisy picker gets fooled by wrong answers that look neat. Once wrong tries fool the picker too often, extra tries hit a hard ceiling. Better pickers—or letting later tries share summaries of earlier ones—break past that wall.
- **Answer-changing condition:** When an exact check like a complete unit test suite never accepts a wrong answer, extra tries keep paying off without hitting a false-accept ceiling.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Auditioning a hundred singers for a choir when the judge is tone-deaf—more auditions put great singers in the room, yet the judge still picks at random among loud performers.
- **What the analogy does NOT preserve:** Unlike independent singers, test-time distillation methods like PDR and RTV let later attempts read summaries of earlier candidates to synthesize a stronger hybrid solution.
- **Unfamiliar transfer puzzle:** A coding team scales best-of-N sampling from N=4 to N=128 using an LLM judge that has a 20% false-positive rate on subtle edge cases. Solve rate jumps from N=1 to N=4, then flatlines from N=16 to N=128. Why?
- **Same mechanism:** Both hit incentive_or_proxy_gap: false positives scale linearly with N alongside true positives, capping best-of-N precision at p*q / (p*q + (1-p)*r).

### Transfer Rubric

- **Strong:** Explains the Bayes false-positive ceiling of an imperfect verifier as N grows, and recommends executable verification, output-equivalence voting, or distill-and-refine (PDR/RTV) instead of naive best-of-128.
- **Partial:** Notes the LLM judge is noisy and suggests improving the judge prompt without explaining why scaling N flatlines.
- **Misconception:** Assumes sampling N=1000 will eventually overcome a 20% verifier false-positive rate.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Pass@k vs. Verifier Ceiling** | The gap between at least one of k rollouts succeeding and an imperfect verifier selecting a truly correct rollout. |
| **Parallel-Distill-Refine (PDR) & RTV** | Summarizing multiple candidate rollouts and conditioning later attempts on tournament-selected summaries. |
| **Automated Harness Optimization** | Using a proposer coding agent to edit the agent harness over fixed model weights based on logged scores and traces. |

### Evidence Boundaries

- **Boundaries:** The local lab assumes independent samples with constant per-sample probability p; correlated failure modes across samples lower Pass@k further.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - L20 slides (lecture-20-search-basics.txt, 31 pages): Pass@k scaling, SWE-Gym outcome verifier, 'Verifier / reward model errors limit the gains from repeated sampling', PDR, Recursive Tournament Voting on 100 SWE-bench tasks, and fixed-weight harness optimization.
