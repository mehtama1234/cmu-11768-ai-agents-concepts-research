# Tree Search, Backtracking, and Simulation in Interactive Environments

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:tree_search_and_simulation_in_environments`
- **Kind:** `course_concept`
- **Source:** `raw-material/slides/text/2026-11-17-jy-koh.txt`
- **SHA-256:** `f2110d62585e5a34db56cd8a60355518f383c1df9eb2f619eec40df5e934a6f6`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Rather than restarting every candidate trajectory from the initial state (flat repeated sampling), tree search branches from intermediate environment states, uses a value function or simulator to prune dead ends, and backtracks to promising states.
2. **Why it helps:** Branching mid-trajectory reuses early progress instead of paying to replay the whole prefix from scratch, and value-guided pruning concentrates compute on states most likely to reach the goal.
3. **Why that matters (`waiting_or_movement` limit):** Interactive environments make every action costly in time and side effects; structured tree search saves wasted steps when states can be snapshotted or simulated, but breaks when real-world actions cannot be undone.
4. **Simple picture:** Saving your video game right before a tricky boss fight so you can try three different tactics from the door, instead of replaying the whole game from level one each time.
5. **Disproof test:** If flat independent restarts from turn 0 reached the same solve rate per unit compute as value-guided tree search on reversible multi-step environments, branching and backtracking would yield no speedup.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `branch`, `undo`, `midpoint`, `waste`, `real`
- **Question & purpose:** When is branching from a midpoint better than starting over, and when is backtracking impossible?
- **Plain answer:** Starting over from zero wastes time replaying steps you already got right. Saving a midpoint lets you branch and test several moves cheaply. That only works when the environment lets you undo—you cannot rewind a real email once sent.
- **Answer-changing condition:** If the environment has irreversible side effects or no fast way to snapshot state, you must either simulate offline or avoid branching on live actions.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Using git branches to try two different refactors on a codebase before merging the cleaner one.
- **What the analogy does NOT preserve:** A git branch is exact and free to reset, whereas web apps, external APIs, and physical robots often have hidden server-side state that cannot be rolled back cleanly.
- **Unfamiliar transfer puzzle:** An e-commerce agent tries to use tree search on a live shopping site by placing orders on three branches and picking the cheapest checkout. Why does this fail catastrophically?
- **Same mechanism:** Both hit the reversibility boundary of waiting_or_movement: tree search requires cheap, side-effect-free state resets or a faithful simulator.

### Transfer Rubric

- **Strong:** Explains that live checkout actions are irreversible side effects, so tree search must stop before committing (or run inside a read-only/simulated sandbox) rather than branching across live purchases.
- **Partial:** Says not to place real orders without connecting reversibility to the core requirement of tree search.
- **Misconception:** Thinks browser Back-button navigation makes any web task reversible for tree search.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **State-Space Tree Search (MCTS / Best-First)** | Branching, evaluating, and backtracking across intermediate environment states instead of flat episode restarts. |
| **World-Model / Sandbox Simulation** | Testing candidate action branches in a reversible replica before committing to the real environment. |

### Evidence Boundaries

- **Boundaries:** Tree search value depends heavily on value-model calibration and cheap environment snapshotting; a miscalibrated value model prunes the true solution branch.
- **Verification script:** `none`
- **Source spans:**
  - L21 slides (2026-11-17-jy-koh.txt, JY Koh, 100 pages): 'Sampling and refining -> Structured Search', 'Search, simulation, and delegation' in interactive environments.
