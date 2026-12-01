# cmu-11768-ai-agents-concepts-research — When does extra sampling hit a ceiling, and why does fast generation slow human teams down?

# Deep Survey: Test-Time Trajectory Search, Frameworks & Human-Agent Trust (CMU 11-768 L14–L15, L17–L22)

## Verified Local Sources
- `raw-material/slides/text/lecture-14-openhands.txt` (44 pages — OpenHands architecture, Agent Canvas, CLI/Slack/GitHub vs. legacy IDE interface shift)
- `raw-material/slides/text/lecture-15-orchestration-and-monitoring.txt` (39 pages — Single agents vs. workflows, structure around agent actions, observability)
- `raw-material/slides/text/2026-10-27-zora-wang.txt` (62 pages — Agents and the Future of Work, automation horizon doubling every ~7 months)
- `raw-material/slides/text/lecture-18-multi-agent-systems.txt` (44 pages — Multi-agent coordination tradeoffs)
- `raw-material/slides/text/2026-11-10-valerie-chen.txt` (89 pages — Human-Agent Interaction, ambiguity clarification, collaboration)
- `raw-material/slides/text/lecture-20-search-basics.txt` (31 pages — Pass@k scaling, SWE-Gym verifier, verifier false-positive ceiling, Parallel-Distill-Refine (PDR), Recursive Tournament Voting (RTV), fixed-weight harness optimization)
- `raw-material/slides/text/2026-11-17-jy-koh.txt` (100 pages — Tree search, simulation, backtracking, delegation)
- `raw-material/slides/text/2026-11-19-karthik-narasimhan.txt` (25 pages — How to Trust Your AI Agents, *"Generation is cheap"*, verification bottleneck)
- `analysis/why-ladder/pass_at_k_verifier_ceiling_and_harness_opt.json`
- `analysis/why-ladder/tree_search_and_simulation_in_environments.json`
- `analysis/why-ladder/human_multi_agent_trust_and_delegation.json`
- `analysis/why-ladder/agent_frameworks_and_interface_shift.json`

## Core Technical Findings (Grounded in Local Files)
1. **Pass@k Verifier Ceiling & Distillation (L20):** Sampling `k` rollouts lifts oracle `Pass@k = 1 - (1-p)^k`, but an imperfect verifier with false-positive rate `r` caps selection accuracy at `p*q / (p*q + (1-p)*r)` (e.g., `0.600` ceiling vs. `1.000` oracle `Pass@64` in our lab). Parallel-Distill-Refine (PDR) and Recursive Tournament Voting (RTV) break past naive best-of-N by conditioning later rollouts on summaries of earlier candidates.
2. **Tree Search & Reversibility (L21):** Branching from intermediate states saves prefix replay cost over flat restarts, but requires cheap state snapshots or offline simulation—impossible on irreversible live actions.
3. **Workflows vs. Open Loops & Post-IDE UX (L14–L15):** Predictable pipelines belong in deterministic workflow graphs; ambiguous debugging belongs in open event-stream loops supervised via CLI, diffs, and trace logs.
4. **Generation-Verification Asymmetry (L17–L19, L22):** *"Generation is cheap"* (Narasimhan, L22). When agents generate diffs faster than humans can audit them, upfront pragmatic clarification, minimal scoped diffs, and attached verification proof govern real team velocity and trust.

## Evidence Boundaries
- Best-of-N saturation assumes imperfect verifiers; exact executable test suites avoid false-accept ceilings. Optimal clarification cadence depends on task stakes and reversibility.

---

# When does extra sampling hit a ceiling, and why does fast generation slow human teams down?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** tries, picker, ceiling, cheap, check

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why does trying sixty-four times still hit a wall, and why can faster AI output actually slow down the human team reviewing it?

More tries almost guarantee one right answer, yet a noisy picker gets fooled by neat wrong tries and hits a hard ceiling. Meanwhile, generating huge drafts is now cheap while human checking stays scarce. Asking one quick question early, sharing summaries across tries, and attaching clear proof keeps feedback fast.

## 5-Rung Why-Ladder (Fundamental Limit: `feedback_or_delay`)
1. **What changed:** Test-time and interaction designs moved from flat best-of-N and silent autonomous code dumps to trajectory distillation (PDR/RTV), reversible tree search, deterministic workflows for fixed paths, and plan-first clarification with attached verification evidence.
2. **Why it helps:** Distilling candidate summaries merges partial wins instead of relying on a noisy picker, reversible branching avoids replaying prefixes, and upfront clarification prevents twenty-turn wasted runs that clog human review queues.
3. **Why that matters:** It resolves the feedback_or_delay bottleneck of generation-verification asymmetry: when generation is cheap, verification precision and human review bandwidth—not raw sample count—determine real throughput.
4. **Simple picture:** Hiring sixty-four lockpickers fails if a careless guard picks broken locks, and a junior architect who confirms a five-line sketch before drafting a hundred blueprints saves weeks of review.
5. **What would disprove it:** If scaling best-of-N from 16 to 256 overcame a 15% verifier false-positive rate, and if dumping 50 unclarified 800-line PRs daily sped up human merge velocity, verifier calibration and upfront clarification would add pure friction.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Using git branches to test two small refactors and attaching a green test log to a concise pull request instead of emailing a 2,000-line unverified patch.
- **Where the analogy breaks:** Git branches are exact and free to undo, whereas live web apps, emails, and production APIs carry irreversible side effects that prohibit naive tree search without a simulator.
- **Boundary / counterexample:** When an exact automated verifier covers 100% of correctness with zero human reading, silent autonomous scaling beats pausing for human clarification.
- **Transfer puzzle:** A team scales best-of-64 sampling with an LLM judge (20% false-positive rate) and lets background agents open 40 large PRs per day without upfront plan approval. Merge velocity drops and bugs slip through. *What two bottlenecks collided here, and what three concrete workflow changes fix them?*
  - *Strong answer:* Diagnoses both the verifier false-positive ceiling (replaces naive best-of-64 with executable checks / PDR-RTV) and generation-verification review overload (adds upfront plan clarification, scoped diffs, and attached test/evidence bundles).
  - *Common misconception:* Assumes scaling to best-of-256 and opening more PRs will raise engineering velocity.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Pass@k Verifier Ceiling & PDR/RTV** (Selection cap from noisy pickers, eased by distilling summaries across tries), **Reversible Tree Search** (Branching from saved midpoints only when actions can be undone or simulated), **Generation-Verification Asymmetry** (Cheap fast generation colliding with scarce human checking bandwidth)
- **Source:** `research/deep-surveys/trajectory-search-frameworks-and-trust.md` (SHA-256: `d46859632d471d78…`)
- **What proof does not establish:** When an exact automated verifier covers 100% of correctness with zero human reading, silent autonomous scaling beats pausing for human clarification.
