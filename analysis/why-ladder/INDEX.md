# Why-Ladder & MML First-Principles Briefs

- **Total briefs:** 18
- **Review status:** `draft_awaiting_meaning_review` (18)
- **Fundamental limits:** `information` (4), `feedback_or_delay` (3), `waiting_or_movement` (3), `incentive_or_proxy_gap` (3), `boundary_constraint` (3), `sample_support` (2)

> Draft briefs remain `draft_awaiting_meaning_review` (`claims_allowed: false`) until a human runs `python3 scripts/why_ladder.py review <packet.json> --decision accept`.

## Flagship (18)

| Topic | Brief | Fundamental Limit | Source | Status |
|---|---|---|---|---|
| Affordance-Grounded Planning vs. Unchecked Multi-Step Plans | [affordance_grounded_planning.md](affordance_grounded_planning.md) | `feedback_or_delay` | `raw-material/slides/text/lecture-05-planning.txt` | `draft_awaiting_meaning_review` |
| Agent Frameworks, Workflows vs. Open Loops, and Post-IDE Interfaces | [agent_frameworks_and_interface_shift.md](agent_frameworks_and_interface_shift.md) | `information` | `raw-material/slides/text/lecture-15-orchestration-and-monitoring.txt` | `draft_awaiting_meaning_review` |
| Async Producer-Consumer RL, Straggler Rollouts, and Prefix Trees | [async_grpo_stragglers_and_prefix_trees.md](async_grpo_stragglers_and_prefix_trees.md) | `waiting_or_movement` | `raw-material/slides/text/lecture-12-rl-systems.txt` | `draft_awaiting_meaning_review` |
| Coding Agents: Localize, Reproduce, Edit, and Test-Verify | [coding_localize_edit_verify_loop.md](coding_localize_edit_verify_loop.md) | `feedback_or_delay` | `raw-material/slides/text/lecture-06-coding-agents.txt` | `draft_awaiting_meaning_review` |
| Computer Use Agents: Visual Grounding vs. Structured UI State | [computer_use_gui_grounding.md](computer_use_gui_grounding.md) | `information` | `raw-material/slides/text/lecture-07-computer-use-agents.txt` | `draft_awaiting_meaning_review` |
| Deep Research Agents: Iterative Search, Embeddings, and Grounded Synthesis | [deep_research_retrieval_synthesis.md](deep_research_retrieval_synthesis.md) | `information` | `raw-material/slides/text/lecture-10-deep-research-agents.txt` | `draft_awaiting_meaning_review` |
| Harness First, Weights Second: The Agent Loop Tradeoff | [harness_vs_weights_loop.md](harness_vs_weights_loop.md) | `feedback_or_delay` | `raw-material/slides/text/lecture-01-agents.txt` | `draft_awaiting_meaning_review` |
| Trust, Verification Asymmetry, and Human/Multi-Agent Delegation | [human_multi_agent_trust_and_delegation.md](human_multi_agent_trust_and_delegation.md) | `information` | `raw-material/slides/text/2026-11-19-karthik-narasimhan.txt` | `draft_awaiting_meaning_review` |
| Quadratic Context Growth, KV-Cache Prefix Stability, and Compaction | [kv_cache_prefix_and_context_compaction.md](kv_cache_prefix_and_context_compaction.md) | `waiting_or_movement` | `raw-material/slides/text/lecture-03-long-context.txt` | `draft_awaiting_meaning_review` |
| Repeated Sampling Pass@k, Verifier Ceilings, and Harness Optimization | [pass_at_k_verifier_ceiling_and_harness_opt.md](pass_at_k_verifier_ceiling_and_harness_opt.md) | `incentive_or_proxy_gap` | `raw-material/slides/text/lecture-20-search-basics.txt` | `draft_awaiting_meaning_review` |
| Progressive-Disclosure Skills, Episodic Memory, and Skill Induction | [progressive_disclosure_skills_and_induction.md](progressive_disclosure_skills_and_induction.md) | `sample_support` | `raw-material/slides/text/lecture-04-memory-and-skills.txt` | `draft_awaiting_meaning_review` |
| Sandboxing, Credential Isolation, and Runtime Tool-Call Monitoring | [sandboxing_credentials_and_monitors.md](sandboxing_credentials_and_monitors.md) | `boundary_constraint` | `raw-material/slides/text/lecture-13-agent-safety.txt` | `draft_awaiting_meaning_review` |
| Sparse Multi-Turn Rewards, Baselines, and Group-Relative Advantages | [sparse_reward_baseline_and_grpo.md](sparse_reward_baseline_and_grpo.md) | `incentive_or_proxy_gap` | `raw-material/slides/text/lecture-09-rl-basics.txt` | `draft_awaiting_meaning_review` |
| Evaluating Multi-Step Agents: Macro-MCC and Grounded Validators | [terminal_exclusion_macro_mcc_eval.md](terminal_exclusion_macro_mcc_eval.md) | `incentive_or_proxy_gap` | `raw-material/assignments/assignment-2/ASSIGNMENT.md` | `draft_awaiting_meaning_review` |
| Token-In Token-Out (TITO) and Sequence-Extension Trajectory Stitching | [tito_and_sequence_extension.md](tito_and_sequence_extension.md) | `boundary_constraint` | `raw-material/slides/text/lecture-12-rl-systems.txt` | `draft_awaiting_meaning_review` |
| Tool Protocols, Grammar Masks, and Code as a Meta-Tool | [tool_protocols_and_constrained_decoding.md](tool_protocols_and_constrained_decoding.md) | `boundary_constraint` | `raw-material/slides/text/lecture-02-tool-use.txt` | `draft_awaiting_meaning_review` |
| Supervised Fine-Tuning on Agent Trajectories: Masking Observations | [trajectory_sft_action_masking.md](trajectory_sft_action_masking.md) | `sample_support` | `raw-material/slides/text/lecture-08-sft.txt` | `draft_awaiting_meaning_review` |
| Tree Search, Backtracking, and Simulation in Interactive Environments | [tree_search_and_simulation_in_environments.md](tree_search_and_simulation_in_environments.md) | `waiting_or_movement` | `raw-material/slides/text/2026-11-17-jy-koh.txt` | `draft_awaiting_meaning_review` |
