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
