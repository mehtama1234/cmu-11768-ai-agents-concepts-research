# Imperfect Verifiers Cap Repeated Sampling While Scoped Clarified Diffs Clear Review Backlogs

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Verified Local Sources:**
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
- **Verification Lab:** `labs/lab08_trajectory_search_frameworks_and_trust.py`

## Why Do More Agent Attempts Still Plateau Under Weak Verifiers and Create Human Review Backlogs?

Generating `k` candidate solutions is cheap, so oracle `Pass@k` climbs toward `1.0`—yet an imperfect verifier with a non-zero false-accept rate caps which candidate gets picked, and flooding human reviewers with unverified diffs turns speed into an unreviewed backlog.

1. **Pass@k Verifier Ceiling & Candidate Compression (L20):** Sampling `k` rollouts lifts oracle `Pass@k = 1 - (1-p)^k`, but an imperfect verifier with false-positive rate `r` caps selection accuracy at `p*q / (p*q + (1-p)*r)` (`0.600` ceiling vs. `1.000` oracle `Pass@64` in `lab08`). Parallel-Distill-Refine (PDR) and Recursive Tournament Voting (RTV) break past naive best-of-N by conditioning later rollouts on summaries of earlier candidates.
2. **Tree Search & Reversibility (L21):** Branching from intermediate states saves prefix replay cost over flat restarts, but requires cheap state snapshots or offline simulation—impossible on irreversible live actions.
3. **Workflows vs. Open Loops & Post-IDE UX (L14–L15):** Predictable pipelines belong in deterministic workflow graphs; ambiguous debugging belongs in open event-stream loops supervised via CLI, diffs, and trace logs.
4. **Generation-Verification Asymmetry (L17–L19, L22):** *"Generation is cheap"* (Narasimhan, L22). When agents generate diffs faster than humans can audit them, upfront clarification, minimal scoped diffs, and attached verification proof govern real team velocity and trust.

## Deterministic Verification Evidence (`labs/lab08_trajectory_search_frameworks_and_trust.py`)
- At `k = 64` (`labs/lab08_trajectory_search_frameworks_and_trust.py`), oracle `Pass@64` reaches `1.0`, while a `15%` false-positive verifier caps selected accuracy at `0.6` (`asymptotic_verifier_ceiling: 0.6`).
- Dumping `40` bloated PRs per day clears `9` and leaves a `31`-PR daily backlog, whereas `12` clarified, test-verified PRs clear with `0` backlog.

## Evidence Boundaries
- Best-of-N saturation assumes imperfect verifiers; exact executable test suites avoid false-accept ceilings. Optimal clarification cadence depends on task stakes and reversibility.

## Code-Level Walkthrough & Systems Synthesis (`L14–L22` + `raw-material/readings/arxiv-papers-digest.json`)
- Bridges OpenHands event-stream sandboxes (`L14`) and deterministic workflow graphs (`L15`) with test-time compute scaling (`L20` `Pass@k`, Parallel-Distill-Refine, Recursive Tournament Voting, fixed-weight harness optimization), reversible state-space tree search (`L21`), and generation-verification asymmetry (`L19` *Completion != Collaboration*, `L22` *How to Trust Your AI Agents*).

## Primary arXiv Literature (Pinned from `raw-material/readings/arxiv-papers-digest.json`)
- **`[2210.02406]` (2022-10-05) Decomposed Prompting** — *Decomposed Prompting: A Modular Approach for Solving Complex Tasks* (Tushar Khot, Harsh Trivedi, Matthew Finlayson): Splits hard tasks into modular sub-problems solved by targeted sub-prompts.
- **`[2205.10625]` (2022-05-21) Least-to-Most Prompting** — *Least-to-Most Prompting Enables Complex Reasoning in Large Language Models* (Denny Zhou, Nathanael Schärli, Le Hou): Chains simpler sub-problems in sequence to solve harder reasoning tasks.
- **`[2510.25744]` (2025-10-29) Completion ≠ Collaboration** — *Completion $\neq$ Collaboration: Scaling Collaborative Effort with Agents* (Shannon Zejiang Shen, Valerie Chen, Ken Gu): Shows one-shot completion benchmarks miss iterative human-agent clarification on underspecified goals.
- **`[2511.19399]` (2025-11-24) DR Tulu** — *DR Tulu: Reinforcement Learning with Evolving Rubrics for Deep Research* (Rulin Shao, Akari Asai, Shannon Zejiang Shen): Trains deep-research agents with evolving rubrics for long-form attributed answers.
- **`[2604.16529]` (2026-04-16) Scaling Test-Time Compute for Agentic Coding** — *Scaling Test-Time Compute for Agentic Coding* (Joongwon Kim, Wannan Yang, Kelvin Niu): Scales inference-time search for long-horizon coding agents.
- **`[2407.21787]` (2024-07-31) Large Language Monkeys** — *Large Language Monkeys: Scaling Inference Compute with Repeated Sampling* (Bradley Brown, Jordan Juravsky, Ryan Ehrlich): Measures how repeated sampling lifts coverage across coding and math tasks.
- **`[2207.01206]` (2022-07-04) WebShop** — *WebShop: Towards Scalable Real-World Web Interaction with Grounded Language Agents* (Shunyu Yao, Howard Chen, John Yang): Benchmarks grounded web navigation with real product catalogs.
