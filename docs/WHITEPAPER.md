# Outer Loops, Prefix Caching, and Hard Boundaries Turn Text Models Into Dependable Agents

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Primary Sources:** `raw-material/slides/text/lecture-01-agents.txt` through `2026-11-19-karthik-narasimhan.txt`, `raw-material/assignments/assignment-1/ASSIGNMENT.md` through `assignment-3/ASSIGNMENT.md`, `raw-material/readings/arxiv-papers-digest.json`
- **Evidence Base:** Survey syntheses and verified local simulations in `experiments/`

## Why Do Raw Language Models Fail on Multi-Step Work Without Outer Harnesses, Grounded Feedback, and Verification?

A **language model** only predicts the next word-piece given a prompt; it cannot run code, keep track of changing files, or stop itself from breaking a live system. Turning that text predictor into an **AI agent** means wrapping it in an observe-think-act loop (`ReAct`) with typed tool calls, stable prompt caching, on-demand skills, grounded environment checks, action-masked RL training, OS sandboxes, and reliable verifiers. Without those outer controls, `3%` formatting errors compound into `58.5%` crashes over `30` turns, linear history re-reading wastes `84.6%` of prompt spend, unmasked training wastes `85.0%` of loss on uncontrollable stdout, and weak verifiers cap `Pass@64` selection at `0.600`. Every design choice in CMU 11-768 answers one of six fundamental limits: **hard syntax or containment boundaries** (`boundary_constraint`), **quadratic replay and GPU idle waits** (`waiting_or_movement`), **unloaded instructions vs. open-loop drift** (`sample_support`), **missing ground truth in GUI or search observations** (`information`), **uncentered 0/1 rewards or unmasked observation loss** (`incentive_or_proxy_gap`), and **imperfect verifiers and human review backlogs** (`feedback_or_delay`).

## Five Agent Realities That Govern Every Architecture Choice

Every mechanism in this paper traces back to five operational constraints:
- **Small Error Rates Compound Over Long Episodes:** A `3%` per-turn formatting error produces `58.5%` episode failure over `30` turns unless grammar masks and recoverable error messages let the model self-correct.
- **Appending History Costs Quadratic Work:** Re-reading `T` turns costs `O(T^2)` input work unless leading prompt prefixes stay unchanged for key-value-cache reuse and standing rules are pinned outside compaction.
- **Observation Grounding Sets the Ceiling:** Coding tests, hybrid DOM + pixel views, and multi-hop search determine whether the agent can verify its own progress.
- **Training Must Match Inference Bit-for-Bit:** Action loss masking, group-centered advantages, exact piece-ID passing (`TITO`), sequence stitching, and async staleness bounds prevent silent RL collapse.
- **Prompt Rules Are Not Security Boundaries:** Compaction and prompt injection erase written rules; only ephemeral OS sandboxes, external credential proxies, runtime monitors, and grounded verifiers contain real risk.

## 1. Outer Harness Loops and Typed Tool Contracts (`lab01`) `boundary_constraint`

Raw models cross from free-form text into typed APIs whenever they invoke a tool. Pushdown-automaton (PDA) grammar masks enforce valid syntax across subword piece boundaries (`[2411.15100]` XGrammar), while turning malformed JSON or unknown tool names into structured `tool` observations lets the model self-correct on the next turn. Writing executable Python code (`[2402.01030]` CodeAct) combines loops and filtering into one sandboxed turn.

In `labs/lab01_harness_loops_and_tool_protocols.py` (`200` episodes, `30` turns each), unmasked crashes limit completion to `41.5%`. PDA masking plus recoverable error observations lift completion to `87.0%`, and `CodeAct` cuts round-trips by `6.0x`.

## 2. Stable Prompt Prefixes and Rule Pinning (`lab02`) `waiting_or_movement`

Appending tool outputs across `T` turns forces `O(T^2)` total billed input unless the leading prefix stays identical for provider key-value-cache reuse. Changing even a live timestamp near the top of the prompt breaks the entire downstream cache. Meanwhile, summarizing old middle turns once context crosses `6,000` word-pieces bounds prompt size, but lossy summaries can erase standing user rules (as in the OpenClaw inbox-deletion incident).

In `labs/lab02_context_economics_and_compaction.py` (`30` turns), a broken prefix bills `245,250` word-pieces versus `37,755` with a stable cached prefix (`84.6%` savings) and `30,465` with `6k` compaction. Across `3` compaction events, unpinned rules drop to `0.422` survival probability, while pinning rules outside compaction preserves `1.0` survival.

## 3. On-Demand Skill Loading and Affordance-Checked Replanning (`lab03`) `sample_support`

Loading full instructions for every skill into the base system prompt bloats context and crowds out core instructions. Progressive disclosure (`SKILL.md`) exposes only compact YAML `name` and `description` metadata up front and loads full procedures only when `invoke_skill` is called. Even then, SkillsBench shows focused skills lift pass rate from `33.9%` to `50.5%`, yet still hurt on `13` of `87` tasks when they displace a better default strategy. Once acting, plans must be treated as revisable proposals checked against live environment affordances (`[2204.01691]` SayCan).

In `labs/lab03_skills_memory_and_grounded_planning.py`, progressive disclosure cuts a `20`-skill catalog from `13,000` to `1,350` word-pieces (`89.6%` reduction), and affordance-checked replanning lifts `8`-step task completion under state drift from `26.0%` to `84.0%`.

## 4. Observation Grounding Across Coding, GUI, and Deep Research (`lab04`) `information`

Agent reliability across domains depends on whether observations carry enough ground truth to verify progress:
- **Coding (`L6`):** Deterministic compilers and `FAIL_TO_PASS` test suites support a **localize → reproduce → targeted diff edit → test-verify** loop (`[2310.06770]` SWE-bench).
- **GUI / Computer Use (`L7`):** Pixel-only clicking breaks under layout shifts and banners; combining screenshots with structured DOM/accessibility trees resolves both unlabeled icons and semantic targets (`[2508.09123]` OpenCUA).
- **Deep Research (`L10`):** Single-shot search misses facts whose keywords appear only after reading an earlier document; multi-hop query expansion gathers cross-referenced evidence (`[2511.19399]` DR Tulu, `[2603.04384]` AgentIR).

In `labs/lab04_coding_gui_and_deep_research_domains.py` (`300` trials), hybrid DOM + visual grounding lifts GUI click success from `62.3%` to `95.0%`, and multi-hop search lifts cross-referenced recall from `32.0%` to `91.0%`.

## 5. Action Loss Masking and Group-Centered Rewards (`lab05`) `incentive_or_proxy_gap`

Multi-turn trajectory logs interleave assistant actions with environment outputs. Computing imitation loss on environment outputs wastes capacity and teaches the model to hallucinate fake tool responses. In RL, raw `0/1` REINFORCE multiplies failed episodes by `0`, giving zero signal to suppress bad moves. Sampling `G` rollouts per task and centering rewards against the group mean (`A_i = r_i - mean(r)`, `[2402.03300]` DeepSeekMath group-scored policy updates) turns failures on solvable tasks into negative updates without a separate value critic—though all-zero or all-one groups still collapse gradient signal to `0.0`.

In `labs/lab05_trajectory_sft_and_group_rl.py`, unmasked example-following training wastes `85.0%` of loss on uncontrollable stdout versus `0.0%` with action masking; on `6` failures, REINFORCE gives `0` negative updates whereas group-scored policy updates gives `6` (`-0.25` fail advantage, `+0.75` win advantage), collapsing to `0.0` only on all-zero groups.

## 6. Exact ID Passing, Sequence Stitching, and Async Overlap (`lab06`) `waiting_or_movement`

ID-to-text decoding is many-to-one, so passing rollout strings from inference to trainer introduces re-encoding drift. Passing exact piece IDs and sampling log-probabilities (**ID-In, ID-Out / TITO**) preserves parity. Keeping prior `<think>` blocks (`preserve_thinking_history: true`) lets an entire multi-turn episode stitch into **one** training sequence, while prefix trees (`AReaL-DTA` / `ZoRRo`) compress shared prefixes up to `9.43x`. Overlapping rollouts and weight updates via async producer-consumer group-scored policy updates removes GPU idle waits caused by slow straggler episodes, provided staleness is bounded and importance-weighted.

In `labs/lab06_tito_sequence_extension_and_async_rl.py` (`12` turns), sequence extension stitches episodes into `6,800` word-pieces versus `48,600` unstitched (`7.15x` less work), and async group-scored policy updates lifts GPU utilization from `25.4%` to `92.4%`.

## 7. Grounded Multi-Family Judges and OS Containment (`lab07`) `boundary_constraint`

Under class imbalance, a blind judge that marks zero errors scores high raw accuracy while catching nothing. Splitting evaluation into four typed error families (`execution_failure`, `wrong_data`, `wrong_chart`, `hard_to_read`) with terminal exclusion and scoring via macro-MCC avoids counting one crash four times. For safety, written prompt rules fail under compaction or injection; real containment requires ephemeral OS/network sandboxes (`Modal`, `Docker`, `Apptainer`), external credential proxies, and runtime tool-call/result monitors.

In `labs/lab07_agent_evals_sandboxing_and_monitoring.py`, a blind rubber-stamp judge scores `0.782` accuracy yet `0.0` macro-MCC versus `0.778` macro-MCC (`0.926` accuracy) for a grounded validator; layering sandbox + credential proxy + runtime monitor cuts unsafe action escape from `38.0%` to `1.5%`.

## 8. Verifier Ceilings, Tree Search, and Human-Agent Trust (`lab08`) `feedback_or_delay`

Sampling `k` attempts lifts oracle `Pass@k = 1 - (1-p)^k`, but an imperfect verifier with false-positive rate `r` caps selection at `p*q / (p*q + (1-p)*r)`. Parallel-Distill-Refine (PDR) and Recursive Tournament Voting (RTV) condition later attempts on earlier summaries, and tree search branches from intermediate snapshots when states are reversible. In team workflows, *"Generation is cheap"* (`2026-11-19-karthik-narasimhan.txt`): dumping unverified diffs creates review backlogs, whereas upfront clarification and scoped, test-verified diffs clear cleanly.

In `labs/lab08_trajectory_search_frameworks_and_trust.py`, oracle `Pass@64` reaches `1.0`, while a `15%` false-positive verifier caps selection at `0.6`. Dumping `40` bloated PRs/day clears `9` with a `31`-PR daily backlog, whereas `12` clarified, test-verified PRs clear with `0` backlog.

## How Every Agent Experiment Tests Memory, Tools, and Training

| # | Pillar (Plain Name) | Fundamental Limit | Key Verified Lab Result |
| --- | --- | --- | --- |
| 01 | **Harness Loops & Tool Contracts** (`lab01`) | `boundary_constraint` | `41.5%` unmasked → `87.0%` PDA + recovery (`30` turns); `CodeAct` `6.0x` fewer trips |
| 02 | **Prefix Caching & Compaction** (`lab02`) | `waiting_or_movement` | `245,250` → `37,755` (`84.6%` saved); pinned rules `1.0` vs. unpinned `0.422` |
| 03 | **On-Demand Skills & Replanning** (`lab03`) | `sample_support` | `13,000` → `1,350` (`89.6%` cut); `26.0%` open-loop → `84.0%` replanned |
| 04 | **Observation Grounding** (`lab04`) | `information` | GUI `62.3%` → `95.0%` (DOM+visual); research `32.0%` → `91.0%` (multi-hop) |
| 05 | **Action Masking & Group RL** (`lab05`) | `incentive_or_proxy_gap` | `85.0%` → `0.0%` obs loss; `0` → `6` neg updates (`-0.25` vs. `0.0` all-zero) |
| 06 | **Exact IDs, Stitching & Async RL** (`lab06`) | `waiting_or_movement` | `48,600` → `6,800` (`7.15x` less work); GPU util `25.4%` → `92.4%` |
| 07 | **Macro-MCC Judges & Containment** (`lab07`) | `boundary_constraint` | Blind `0.782` acc / `0.0` MCC vs. `0.778` MCC; escape `38.0%` → `1.5%` |
| 08 | **Verifier Ceilings & Scoped Diffs** (`lab08`) | `feedback_or_delay` | Oracle `1.0` vs. `0.6` ceiling (`15%` FPR); `40` bloated (`31` backlog) vs. `12` verified (`0`) |
