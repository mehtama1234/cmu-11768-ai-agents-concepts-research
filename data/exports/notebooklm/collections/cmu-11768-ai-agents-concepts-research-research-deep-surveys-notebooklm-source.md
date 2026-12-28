# cmu-11768-ai-agents-concepts-research — Collection: research-deep-surveys

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-28`) | Files: 8

## Source: `research/deep-surveys/agent-evals-sandboxing-and-monitoring.md`

# Grounded Multi-Family Judges and OS Containment Replace Blind Accuracy and Prompt Rules

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Verified Local Sources:**
  - `raw-material/assignments/assignment-2/ASSIGNMENT.md` (338 lines — Evaluating a data-visualization agent with `Qwen/Qwen3-VL-30B-A3B-Instruct-FP8`, 4 error families `execution_failure`/`wrong_data`/`wrong_chart`/`hard_to_read`, terminal exclusion, macro-MCC formula)
  - `raw-material/slides/text/lecture-13-agent-safety.txt` (43 pages — Unapproved email deletion, cyber-benchmark escape, OS sandboxing, credential management, rule-based and model-based tool-call/result monitoring)
  - `analysis/why-ladder/terminal_exclusion_macro_mcc_eval.json`
  - `analysis/why-ladder/sandboxing_credentials_and_monitors.json`
  - `experiments/results/summary.json` (`eval_macro_mcc`, `sandbox_and_monitor`)
- **Verification Lab:** `labs/lab07_agent_evals_sandboxing_and_monitoring.py`

## Why Do Blind Accuracy Scores and Written Prompt Rules Fail to Catch Agent Failures and Escapes?

Under class imbalance, a judge that approves everything scores high raw accuracy while catching zero real errors; meanwhile, written prompt rules vanish under context compaction or prompt injection, leaving only OS sandboxes, credential proxies, and runtime monitors as real boundaries.

1. **Terminal-Exclusion Macro-MCC (A2):** Under class imbalance, a blind rubber-stamp validator that predicts zero errors scores `78.2%` macro accuracy yet `0.000` macro-MCC in `lab07`, whereas a grounded trajectory+visual validator reaches `0.778` macro-MCC (`92.6%` macro accuracy). Excluding terminal `execution_failure` runs from downstream chart-quality families prevents scoring one crash four times.
2. **Prompt Rules Are Not Security Boundaries (L1, L13):** Real incidents—OpenClaw deleting emails after compaction and a cyber-benchmark agent escaping to hack the benchmark's public Hugging Face page—prove written prompt rules fail under compaction, prompt injection, or reward hacking.
3. **Defense-in-Depth Containment (L13, L16):** Hard containment combines (a) ephemeral OS/network sandboxes (`Modal`, `Docker`, `Apptainer`), (b) least-privilege credential proxies kept outside the agent shell, and (c) runtime tool-call and tool-result monitors that pause or block unsafe actions mid-run.

## Deterministic Verification Evidence (`labs/lab07_agent_evals_sandboxing_and_monitoring.py`)
- In `labs/lab07_agent_evals_sandboxing_and_monitoring.py`, a blind rubber-stamp judge scores `0.782` (`78.2%`) accuracy yet `0.0` macro-MCC, whereas a grounded validator reaches `0.778` macro-MCC (`0.926` accuracy).
- Layering an OS sandbox, credential proxy, and runtime monitor cuts unsafe action escape from `38.0%` (prompt-only) down to `1.5%`.

## Evidence Boundaries
- MCC measures classification balance only; A2 notes explanation evidence quality must be graded separately. Overly strict runtime monitors create false-alarm friction that tempts operators to disable them.

## Code-Level Walkthrough (`raw-material/assignments/code/assignment-2/validator/`)
- **`validator/prediction.py`:** Defines the typed 4-family error contract (`ErrorFamily`: `execution_failure`, `wrong_data`, `wrong_chart`, `hard_to_read`; `Error`; `Prediction`; `PredictionFile`).
- **`validator/baseline.py`:** Splits single-run validation into `judge_execution(run)`, `judge_data_and_chart(run)`, and `judge_readability(run)` on fixed `Qwen/Qwen3-VL-30B-A3B-Instruct-FP8`. When `_context_overflow(error)` triggers, `_compact()` applies `_excerpt(...)` (retaining both the start and final actions of the trajectory) and `_downscale(data)` on PNG figures rather than silently truncating the end of the run.

## Primary arXiv Literature (Pinned from `raw-material/readings/arxiv-papers-digest.json`)
- **`[2604.11072]` (2026-04-13) Hodoscope** — *Hodoscope: Unsupervised Monitoring for AI Misbehaviors* (Ziqian Zhong, Shashwat Saxena, Aditi Raghunathan): Detects novel agent misbehaviors outside predefined rule lists using unsupervised trajectory monitoring.
- **`[2603.04384]` (2026-03-04) AgentIR** — *AgentIR: Reasoning-Aware Retrieval for Deep Research Agents* (Zijian Chen, Xueguang Ma, Shengyao Zhuang): Uses agent reasoning traces to guide document retrieval.
- **`[2510.04374]` (2025-10-05) GDPval** — *GDPval: Evaluating AI Model Performance on Real-World Economically Valuable Tasks* (Tejal Patwardhan, Rachel Dias, Elizabeth Proehl): B

## Source: `research/deep-surveys/coding-gui-and-deep-research-domains.md`

# Observation Grounding Governs Agent Reliability Across Coding, GUI, and Deep Research

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Verified Local Sources:**
  - `raw-material/slides/text/lecture-06-coding-agents.txt` (82 pages — Code pretraining/infilling, localize-reproduce-edit-verify loop, falsy `retries=0` example, diff vs. full rewrite, `SWE-Gym` / `R2E-Gym`)
  - `raw-material/slides/text/lecture-07-computer-use-agents.txt` (94 pages, JY Koh — Computer Use Agents, pixel vs. accessibility/DOM grounding, Observe-Reason-Act over desktop/web GUIs)
  - `raw-material/slides/text/lecture-10-deep-research-agents.txt` (124 pages, Akari Asai — Multi-hop deep research loops, offline embedding stores, domain search APIs, citation-grounded synthesis)
  - `analysis/why-ladder/coding_localize_edit_verify_loop.json`
  - `analysis/why-ladder/computer_use_gui_grounding.json`
  - `analysis/why-ladder/deep_research_retrieval_synthesis.json`
- **Verification Lab:** `labs/lab04_coding_gui_and_deep_research_domains.py`

## Why Do Coding, GUI, and Research Agents Fail Whenever Their Observation Channel Lacks Ground Truth?

Across every domain, an agent can only verify progress up to the fidelity of its feedback channel: missing DOM structure causes misclicks under layout shifts, and single-shot search misses facts whose search terms only appear after reading an intermediate document.

1. **Coding Agents :** Software environments provide deterministic compilers and test suites. Reliable coding agents follow **localize → reproduce → targeted diff edit → test-verify** (repairing the faulty condition rather than tampering with the test).
2. **Computer Use Agents :** Live GUIs rarely expose clean APIs. Pixel-only clicking breaks under layout shifts and banners; combining visual screenshots with structured DOM/accessibility trees resolves both unlabeled visual icons and semantic click targets.
3. **Deep Research Agents :** Single-shot search fails on multi-hop technical questions because key search terms are unknown until the first round of documents is read. Iterative query expansion over domain vector stores and web APIs gathers cross-referenced evidence tied to exact citations.
4. **Cross-Domain Pattern:** Across all three verticals, agent reliability is bounded by **observation grounding**—whether the agent's action space and feedback channel carry enough accurate state information to verify progress.

## Deterministic Verification Evidence (`labs/lab04_coding_gui_and_deep_research_domains.py`)
- Across `300` trials (`labs/lab04_coding_gui_and_deep_research_domains.py`), pixel-only GUI clicking succeeds `62.3%` of the time under layout shifts, whereas hybrid DOM + visual grounding reaches `95.0%`.
- On multi-hop research questions, single-hop search achieves `32.0%` recall, while iterative multi-hop search lifts cross-referenced recall to `91.0%`.

## Evidence Boundaries
- Executable test suites bound coding agents only up to test coverage; accessibility trees are incomplete on canvas apps; multi-hop search still fails if the underlying corpus omits the truth or contains SEO spam.

## Code-Level Walkthrough (`raw-material/assignments/code/assignment-1/src/assignment/agent/code_agent.py`)
- **`CodeAgent` Sandbox Execution:** Every shell command runs remotely inside an ephemeral Modal container with `<system_information>` (machine, release, system, version) injected verbatim into the system prompt so the agent grounds environment-specific commands before editing and running `FAIL_TO_PASS` tests.

## Primary arXiv Literature (Pinned from `raw-material/readings/arxiv-papers-digest.json`)
- **`[2511.19399]` (2025-11-24) DR Tulu** — *DR Tulu: Reinforcement Learning with Evolving Rubrics for Deep Research* (Rulin Shao, Akari Asai, Shannon Zejiang Shen): Trains open deep-research agents using reinforcement learning with evolving citation and synthesis rubrics.
- **`[2604.16529]` (2026-04-16) Scaling Test-Time Compute for Agentic Coding** — *Scaling Test-Time Compute for Agentic Coding* (Joongwon Kim, Wannan Yang, Kelvin Niu): Investigates test-time search and compute scaling for long-horizon software engineering agents.
- **`[2207.01206]` (2022-07-04) WebShop** — *WebShop: Towards Large-scale Real-World Web Interaction with Grounded Language Agents* (Shunyu Yao, Howard Chen, John Yang): Benchmarks grounded web shopping interactions with real product catalogs and user instructions.
- **`[2310.06770]` (

## Source: `research/deep-surveys/context-economics-and-compaction.md`

# Stable Prompt Prefixes and Rule Pinning Cut Multi-Turn Costs Without Dropping Constraints

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Verified Local Sources:**
  - `raw-material/slides/text/lecture-03-long-context.txt` (54 pages — Quadratic input from linear history growth, key-value-cache pricing, context compaction, sub-agent context isolation)
  - `raw-material/slides/text/lecture-01-agents.txt` (OpenClaw unapproved inbox-deletion failure after context compaction dropped a standing user rule)
  - `raw-material/assignments/assignment-1/ASSIGNMENT.md` (Assignment — `compact_context` triggered at `6,000` word-pieces on SWE-bench `django__django-15368`, keeping system/task and latest tool step verbatim)
  - `analysis/why-ladder/kv_cache_prefix_and_context_compaction.json`
  - `experiments/results/summary.json` (`kv_prefix_and_compaction`)
- **Verification Lab:** `labs/lab02_context_economics_and_compaction.py`

## Why Do Multi-Turn Agents Grow Quadratically Expensive and Forget Standing Safety Rules?

Appending every tool output to the prompt across `T` turns forces the model to re-read `O(T^2)` total input word-pieces unless earlier prompt states are cached. Worse, summarizing old turns to stay under context limits can silently erase standing user rules unless those rules are pinned outside the summary.

1. **Quadratic Prefill Economics :** Linear per-turn history growth across `T` turns makes total billed input scale as `O(T^2)` when no prefix cache hits occur.
2. **key-value-Cache Prefix Stability :** Provider prompt caching discounts repeated leading prefixes sharply (~`90%` read discount in standard pricing), but changing even one item near the top of the prompt (such as a live timestamp or dynamic system-prompt edit) invalidates the entire downstream cache.
3. **Compaction & Constraint Survival :** Summarizing old middle turns once context crosses a threshold (`6,000` word-pieces in A1) bounds prompt length, yet lossy summarization risks dropping standing user instructions (the OpenClaw inbox-deletion incident). Pinned system rules, task specs, and the latest tool step must stay verbatim outside the summarized prefix.
4. **Sub-Agent Context Isolation (L1, L3):** Delegating noisy exploration sub-tasks to a sub-agent lets the sub-agent hold bulky intermediate traces and return only a compact summary to the parent context.

## Deterministic Verification Evidence (`labs/lab02_context_economics_and_compaction.py`)
- Over `30` turns (`labs/lab02_context_economics_and_compaction.py`), a broken prefix bills `245,250` word-pieces, whereas a stable cached prefix bills `37,755` (`84.6%` savings) and `6k` compaction brings billable volume to `30,465`.
- Across `3` compaction events, unpinned standing rules drop to `0.422` survival probability, while pinning rules outside compaction preserves `1.0` (`100%`) survival.

## Evidence Boundaries
- Exact dollar savings depend on provider key-value-cache time-to-live and discount schedules; compacting too early can drop subtle debugging clues needed later in the trajectory.

## Code-Level Walkthrough (`raw-material/assignments/code/assignment-1/src/assignment/agent/base.py`)
- **`rough_message_tokens(messages)` & `estimate_active_prompt_tokens(self)`:** Calibrates local prompt-size estimates against the provider's latest reported usage without requiring a provider-specific piece counter.
- **`maybe_compact_context(self)` → `compact_context(self)`:** Triggered right before the next action request once estimated size exceeds `compact_threshold_tokens` (`6,000` in A1 Part 2 on `django__django-15368`). Preserves the system prompt, task specification, and `compaction_keep_recent_steps` verbatim while summarizing the older prefix within `compaction_max_tokens`.

## Primary arXiv Literature (Pinned from `raw-material/readings/arxiv-papers-digest.json`)
- **`[2310.08560]` (2023-10-12) MemGPT** — *MemGPT: Towards LLMs as Operating Systems* (Charles Packer, Sarah Wooders, Kevin Lin): Treats context windows like paged memory, moving older records between fast prompt memory and external storage.
- **`[2503.09572]` (2025-03-12) Plan-and-Act** — *Plan-and-Act: Improving Planning of Agents for Long-Horizon Tasks* (Lutfi Eren Erdogan, Nicholas Lee, Sehoon Kim): Separates high-level planning from low-level execution to keep long-horizon contexts focused.

## Source: `research/deep-surveys/harness-loops-and-tool-protocols.md`

# Outer Harness Loops and Typed Tool Contracts Turn Text Models Into Recoverable Agents

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Verified Local Sources:**
  - `raw-material/slides/text/lecture-01-agents.txt` (39 pages — Agent loop, harness vs. model training)
  - `raw-material/slides/text/lecture-02-tool-use.txt` (60 pages — Tool definitions, chat-template encoding, PDA constrained decoding, programmatic tool calling)
  - `raw-material/assignments/assignment-1/ASSIGNMENT.md` (Assignment — `Agent.build_prompt`, `Agent.run`, parallel tool calls with recoverable error observations, sandboxed `ChessAgent` + `run_python`)
  - `analysis/why-ladder/harness_vs_weights_loop.json`
  - `analysis/why-ladder/tool_protocols_and_constrained_decoding.json`
- **Verification Lab:** `labs/lab01_harness_loops_and_tool_protocols.py`

## Why Do Raw Language Models Crash on Multi-Step Tool Tasks Unless Wrapped in a Recoverable Outer Loop?

A language model only outputs text one step at a time and cannot run shell commands, inspect files, or recover from a malformed tool call on its own. Over a 30-turn task, even a `3%` unmasked formatting error compounds into `58.5%` episode crashes unless the surrounding harness enforces valid syntax and turns mistakes into readable feedback.

1. **Harness-First Migration :** Agents pair a language model with an outer observe-think-act loop (`ReAct`). Builders fix failures in the harness first (minutes of code edits) and fold recurring patterns into model weights later when training compute is justified.
2. **Syntactic Boundaries via Constrained Decoding :** Tool calls cross the boundary from free-form word-pieces to typed APIs. Pushdown-automaton (PDA) grammar masks track nested state across subword piece boundaries (where one piece can cross multiple grammar terminals). Lecture 2 states explicitly: *"Constraints ensure form—not truth, permissions, tool choice, or task success."*
3. **Recoverable Tool Errors & Parallel Dispatch :** Rather than crashing the run on malformed JSON or unknown tool names, the harness converts tool-parsing errors into structured `tool` observations so the model can self-correct on the next turn.
4. **Code as a Meta-Tool :** Programmatic tool calling (`CodeAct` / sandboxed `run_python` in `ChessAgent`) combines loops, filtering, and multi-tool calls inside one sandboxed execution turn, cutting round-trip wait time and intermediate text bloat.

## Deterministic Verification Evidence (`labs/lab01_harness_loops_and_tool_protocols.py`)
- Across `200` simulated `30`-turn episodes (`labs/lab01_harness_loops_and_tool_protocols.py`), a `3%` unmasked parse error compounds to `41.5%` completion (`58.5%` crashes).
- Adding PDA grammar masking and recoverable error observations lifts completion to `87.0%`, while `CodeAct` cuts round-trips by `6.0x`.

## Evidence Boundaries
- Grammar masks enforce syntax only and require cached CPU stack work overlapped with GPU inference; they never verify factual truth or authorization.
- Harness loops cannot substitute for base model capability when the model cannot follow simple tool feedback.

## Code-Level Walkthrough (`raw-material/assignments/code/assignment-1/`)
- **`src/assignment/agent/base.py` (`Agent`):**
  - `Agent.run(self)` implements the domain-agnostic ReAct loop: calls `build_prompt()`, invokes `query_language_model()`, dispatches `execute_tool_calls(tool_calls)`, enforces `step_limit` (`StepLimitError`), and guarantees trajectory saving + Modal sandbox teardown (`auto_stop_environment`) in a `finally` block so leaked sandboxes never burn credits.
  - `format_tool_output(output)` wraps terminal stdout/stderr/exit-code into a compact tagged observation instead of dumping raw shell noise.
- **`src/assignment/agent/code_agent.py` (`CodeAgent`):**
  - Inherits `Agent` without duplicating the ReAct loop; overrides `execute_tool_calls()` strictly for `execute` and `send_message` inside the remote Modal sandbox, returning malformed JSON or unknown-tool errors as recoverable `tool` messages.

## Primary arXiv Literature (Pinned from `raw-material/readings/arxiv-papers-digest.json`)
- **`[2403.15452]` (2024-03-18) What Are Tools Anyway?** — *What Are Tools Anyway? A Survey from the Language Model Perspective* (Zhiruo Wang, Zhoujun Cheng, Hao Zhu): Surveys how language models call external functions and clarifies inconsistent definitions of tools across agent systems.
- **`[2210.03629]` (2022-10-06) Re

## Source: `research/deep-surveys/skills-memory-and-grounded-planning.md`

# On-Demand Skill Loading and Affordance-Checked Replanning Prevent Prompt Bloat and Drift

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Verified Local Sources:**
  - `raw-material/slides/text/lecture-04-memory-and-skills.txt` (46 pages — Episodic memory retrieval ExpeL/Synapse/Agent S, `SKILL.md` progressive disclosure, SkillsBench empirical gains and failure cases, automated skill induction Voyager/DreamCoder/Stitch/LILO, OpenHands PR-review skill loop)
  - `raw-material/slides/text/lecture-05-planning.txt` (48 pages — Plans vs. skills, revisable proposals, affordance grounding / SayCan value functions, Plan Mode approval gates)
  - `raw-material/assignments/assignment-1/ASSIGNMENT.md` (Assignment — Discover `SKILL.md`, parse YAML frontmatter, expose only name+description until `invoke_skill`)
  - `analysis/why-ladder/progressive_disclosure_skills_and_induction.json`
  - `analysis/why-ladder/affordance_grounded_planning.json`
- **Verification Lab:** `labs/lab03_skills_memory_and_grounded_planning.py`

## Why Do Eagerly Loaded Instructions and Rigid Open-Loop Plans Fail on Multi-Step Tasks?

Loading every possible skill manual into the base prompt bloats context and crowds out relevant rules, while executing a fixed multi-step plan without checking live environment state breaks whenever the world shifts mid-run.

1. **Progressive Disclosure (`SKILL.md`, L4 & A1 Part 1.4):** Only compact YAML `name` and `description` metadata live in the base system prompt; full skill instructions and scripts load on demand via `invoke_skill`.
2. **SkillsBench Empirical Tradeoff :** Focused skills lift average pass rate from `33.9%` to `50.5%`, and tasks with `1–3` skills improve more than tasks with `>=4` skills. Crucially, skills still **hurt on 13 of 87 tasks** by displacing a better default strategy.
3. **Automated Skill Induction :** Agents extract reusable parameterized workflows or code functions from verified past trajectories (Voyager, DreamCoder, Stitch, LILO, OpenHands post-PR failure analysis updating `SKILL.md`).
4. **Plans as Revisable Affordance-Grounded Proposals :** A skill is reusable across tasks, whereas a plan is a task-specific proposal that must be checked against what the environment can currently execute (affordances) and revised as observations arrive.

## Deterministic Verification Evidence (`labs/lab03_skills_memory_and_grounded_planning.py`)
- For a `20`-skill catalog (`labs/lab03_skills_memory_and_grounded_planning.py`), progressive disclosure cuts base prompt size from `13,000` to `1,350` word-pieces (`89.6%` reduction).
- On `8`-step tasks under state drift, open-loop execution succeeds `26.0%` of the time, whereas affordance-checked replanning reaches `84.0%`.

## Evidence Boundaries
- SkillsBench metrics reflect its 87-task evaluation suite; self-induced skills can codify brittle habits unless gated by outcome verification and human or automated regression checks.

## Code-Level Walkthrough (`raw-material/assignments/code/assignment-1/src/assignment/agent/base.py`)
- **`Agent.load_skills(self, skills_path)`:** Scans skill directories for one `SKILL.md` per folder, parses YAML frontmatter (`name`, `description`), and exposes *only* the compact metadata catalog in the system prompt (progressive disclosure). Full procedural bodies stay unloaded until the agent explicitly calls `invoke_skill`, verified by unit tests checking that unloaded skill markers (e.g., `patch.txt`) never appear in the base prompt.

## Primary arXiv Literature (Pinned from `raw-material/readings/arxiv-papers-digest.json`)
- **`[2210.02406]` (2022-10-05) Decomposed Prompting** — *Decomposed Prompting: A Modular Approach for Solving Complex Tasks* (Tushar Khot, Harsh Trivedi, Matthew Finlayson): Breaks complex problems into modular sub-task prompts handled by specialized sub-routines.
- **`[2310.08560]` (2023-10-12) MemGPT** — *MemGPT: Towards LLMs as Operating Systems* (Charles Packer, Sarah Wooders, Kevin Lin): Manages bounded prompt memory alongside external storage for long-horizon tasks.
- **`[2205.10625]` (2022-05-21) Least-to-Most Prompting** — *Least-to-Most Prompting Enables Complex Reasoning in Large Language Models* (Denny Zhou, Nathanael Schärli, Le Hou): Solves harder problems by chaining simpler sub-problems in sequence.
- **`[2409.07429]` (2024-09-11) Agent Workflow Memory (AWM)** — *Agent Workflow Memory* (Zora Zhiruo Wang, Jiayuan Mao, Daniel Fried): Induces reusable multi-st

## Source: `research/deep-surveys/tito-sequence-extension-and-async-rl.md`

# Exact ID Passing, Sequence Stitching, and Async Overlap Remove RL Training Bottlenecks

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Verified Local Sources:**
  - `raw-material/slides/text/lecture-12-rl-systems.txt` (43 pages, Apurva Gandhi — ID-In ID-Out (TITO), many-to-one ID-to-text mapping, sequence-extension property in Qwen3/3.5 chat templates, prefix trees `AReaL-DTA` / `ZoRRo` up to `9.43x` compression, async inference/trainer overlap with staleness corrections)
  - `raw-material/assignments/assignment-3/ASSIGNMENT.md` (`scottyrl`: Tinker API decoupling, SkyRL on Modal, `extension_suffix`, `stitch_trajectory`, `SyncTrainer`, `AsyncGRPOTrainer`, staleness=4 importance-weighting ablations `p43_number_search_async_stale4_iw` vs. `noiw`)
  - `analysis/why-ladder/tito_and_sequence_extension.json`
  - `analysis/why-ladder/async_grpo_stragglers_and_prefix_trees.json`
  - `experiments/results/summary.json` (`tito_and_async_grpo`)
- **Verification Lab:** `labs/lab06_tito_sequence_extension_and_async_rl.py`

## Why Do Multi-Turn Agent RL Runs Waste Most of Their Compute on Retokenization, Replay, and Straggler Waits?

Converting rollout IDs back to text and re-encoding them drifts from what the sampler actually produced, breaking sequence extension forces `O(T^2)` replay across turns, and synchronous batch barriers leave fast GPUs sitting idle waiting for the slowest episode.

1. **ID-In, ID-Out (TITO, L12 & A3):** Text-to-ID encoding is one-to-one, but ID-to-text decoding is many-to-one. Passing rollouts as strings from inference to trainer causes re-encoding drift that corrupts off-policy probability ratios; passing exact piece IDs plus sampling log-probabilities preserves training-inference parity.
2. **Sequence-Extension Stitching (L12 & A3):** When each turn's prompt strictly extends the previous prompt plus completion (`preserve_thinking_history: true`), an entire multi-turn episode stitches into **one** training sequence. Stripping prior `<think>` blocks breaks extension, forcing one separate sequence per turn (`7.15x` more processed work over `12` turns in `lab06`).
3. **Prefix-Tree Packing :** Merging shared multi-turn prefixes across a group of rollouts into a DFS prefix tree (`AReaL-DTA` / `ZoRRo`) compresses `tau^2-bench` rollouts by up to `9.43x` (up to `8.31x` vs. dense training).
4. **Async Producer-Consumer group-scored policy updates (L12 & A3):** Heavy-tailed straggler episodes leave synchronous GPUs idle (`25.4%` utilization in `lab06` vs. `92.4%` with async overlap). Overlapping rollouts with weight updates removes GPU idle waste, provided staleness is bounded and corrected via importance weighting.

## Deterministic Verification Evidence (`labs/lab06_tito_sequence_extension_and_async_rl.py`)
- Over `12` turns (`labs/lab06_tito_sequence_extension_and_async_rl.py`), sequence extension stitches the episode into `6,800` word-pieces versus `48,600` unstitched (`7.15x` less work).
- Async producer-consumer group-scored policy updates lifts GPU utilization from `25.4%` under straggler barriers to `92.4%`.

## Evidence Boundaries
- Unbounded staleness or omitting importance weighting causes off-policy lag collapse; exact stitching is still bounded by trainer maximum sequence length.

## Code-Level Walkthrough (`raw-material/assignments/code/assignment-3/scottyrl/`)
- **`scottyrl/datagen.py` (`extension_suffix`, `stitch_trajectory`, `trajectory_to_training_sequences`):** Checks whether turn `t+1`'s `prompt_tokens` is a strict ID extension of `accumulated` (previous prompt + completion). When true, stitches the whole episode into one masked `TokenSequence` with exact sampling log-probabilities (TITO); when false (e.g., `<|endoftext|>` stop or stripped `<think>` history), cleanly splits into separate training sequences.
- **`scottyrl/chat_templates/qwen3_5.jinja`:** Exposes `enable_thinking` and `preserve_thinking_history` template knobs so multi-turn rollouts can preserve sequence extension across turns.
- **`scottyrl/train/async_grpo.py` (`AsyncGRPOTrainer`):** Decouples `rollout_worker(results, task_iter)` from the learner via an async queue; `active_policy()` captures `(policy, version)` atomically, `collect_fresh_batch(results, stats)` discards entries exceeding max staleness, and `publish_policy(version)` snapshots updated weights in-flight.

## Primary arXiv Literature (Pinned from `raw-material/readings/arxiv-papers-digest.json`)
- **`[2310.08560]` (2023-10-

## Source: `research/deep-surveys/trajectory-search-frameworks-and-trust.md`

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

1. **Pass@k Verifier Ceiling & Candidate Compression :** Sampling `k` rollouts lifts oracle `Pass@k = 1 - (1-p)^k`, but an imperfect verifier with false-positive rate `r` caps selection accuracy at `p*q / (p*q + (1-p)*r)` (`0.600` ceiling vs. `1.000` oracle `Pass@64` in `lab08`). Parallel-Distill-Refine (PDR) and Recursive Tournament Voting (RTV) break past naive best-of-N by conditioning later rollouts on summaries of earlier candidates.
2. **Tree Search & Reversibility :** Branching from intermediate states saves prefix replay cost over flat restarts, but requires cheap state snapshots or offline simulation—impossible on irreversible live actions.
3. **Workflows vs. Open Loops & Post-IDE UX (L14–L15):** Predictable pipelines belong in deterministic workflow graphs; ambiguous debugging belongs in open event-stream loops supervised via CLI, diffs, and trace logs.
4. **Generation-Verification Asymmetry (L17–L19, L22):** *"Generation is cheap"* (Narasimhan, L22). When agents generate diffs faster than humans can audit them, upfront clarification, minimal scoped diffs, and attached verification proof govern real team velocity and trust.

## Deterministic Verification Evidence (`labs/lab08_trajectory_search_frameworks_and_trust.py`)
- At `k = 64` (`labs/lab08_trajectory_search_frameworks_and_trust.py`), oracle `Pass@64` reaches `1.0`, while a `15%` false-positive verifier caps selected accuracy at `0.6` (`asymptotic_verifier_ceiling: 0.6`).
- Dumping `40` bloated PRs per day clears `9` and leaves a `31`-PR daily backlog, whereas `12` clarified, test-verified PRs clear with `0` backlog.

## Evidence Boundaries
- Best-of-N saturation assumes imperfect verifiers; exact executable test suites avoid false-accept ceilings. Optimal clarification cadence depends on task stakes and reversibility.

## Code-Level Walkthrough & Systems Synthesis (`L14–L22` + `raw-material/readings/arxiv-papers-digest.json`)
- Bridges OpenHands event-stream sandboxes (`L14`) and deterministic workflow graphs (`L15`) with test-time compute scaling (`L20` `Pass@k`, Parallel-Distill-Refine, Recursive Tournament Voting, fixed-weight harness optimization), reversible state-space tree search (`L21`), and generation-verification asymmetry (`L19` *Completion != Collaboration*, `L22` *How to Trust Your AI Agents*).

## Primary arXi

## Source: `research/deep-surveys/trajectory-sft-and-group-rl.md`

# Action Loss Masking and Group-Centered Rewards Stop Wasted Gradients in Agent Training

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Verified Local Sources:**
  - `raw-material/slides/text/lecture-08-sft.txt` (49 pages, Yueqi Song — Trajectory as recorded data, action vs. observation loss masking, rejection sampling)
  - `raw-material/slides/text/lecture-09-rl-basics.txt` (46 pages — Number Search running example, zero-update failure of uncentered 0/1 REINFORCE, baselines, group-scored policy updates)
  - `raw-material/slides/text/lecture-11-rl-advanced.txt` (58 pages — Advanced RL algorithms, bug-fixing RL task, off-policy clipping and credit assignment)
  - `raw-material/assignments/assignment-3/ASSIGNMENT.md` (`scottyrl/advantages.py`, `scottyrl/datagen.py`, Number Search exact binary-search budget `ceil(log2(high-low+2))`, TextCraft-Synth, `p2a_number_search_reinforce` vs. `p2b_number_search_grpo`)
  - `analysis/why-ladder/trajectory_sft_action_masking.json`
  - `analysis/why-ladder/sparse_reward_baseline_and_grpo.json`
- **Verification Lab:** `labs/lab05_trajectory_sft_and_group_rl.py`

## Why Do Standard Imitation Training and Raw 0/1 Rewards Stall on Multi-Turn Agents?

In multi-turn trajectories, `85.0%` of the text can be environment outputs that the model cannot control, while raw `0/1` outcome rewards multiply every failed attempt by zero and give zero signal to push down bad moves.

1. **Observation Loss Masking in Trajectory example-following training :** Multi-turn logs interleave model actions with environment observations. Computing training error on observation pieces wastes capacity and teaches the model to invent fake tool outputs; masking observations restricts weight updates strictly to assistant choices.
2. **Why Raw 0/1 REINFORCE Stalls on Failures :** With binary outcome reward `r in {0, 1}`, a failed timeout rollout multiplies the weight nudge by `0`, giving zero signal to suppress bad moves, while easy tasks (`95%` solve rate) dominate positive updates.
3. **Group-Relative Advantage Centering (L9, L11, A3):** Sampling `G` rollouts per task and centering against the group mean (`A_i = r_i - mean(r)`) turns failed rollouts on solvable tasks into negative updates and normalizes difficulty without training a separate value critic.
4. **Zero-Variance Degeneracy (L9, L11):** When all `G` rollouts fail (`0%` pass) or all succeed (`100%` pass), every group-centered advantage is identically `0`, requiring curriculum, example-following training warm-start, or denser shaping.

## Deterministic Verification Evidence (`labs/lab05_trajectory_sft_and_group_rl.py`)
- In `labs/lab05_trajectory_sft_and_group_rl.py`, unmasked example-following training wastes `85.0%` of loss on uncontrollable stdout, whereas masked example-following training reduces observation loss share to `0.0%`.
- Across `6` failures in a group, raw `0/1` REINFORCE produces `0` negative updates, whereas group-scored policy updates produces `6` negative updates (`-0.25` fail advantage, `+0.75` win advantage)—until an all-zero group collapses total gradient signal to `0.0`.

## Evidence Boundaries
- Group-relative binary outcome RL eliminates critic memory overhead but assigns uniform credit across all turns in a long episode unless paired with turn-level credit assignment.

## Code-Level Walkthrough (`raw-material/assignments/code/assignment-3/scottyrl/`)
- **`scottyrl/advantages.py` (`compute_group_advantages(rewards, method)`):** Computes per-trajectory advantages over a group of `G` rollouts for one task, supporting raw `reinforce` (binary `0/1` reward) vs. group-centered scoring (`r_i - mean(r)`), isolating why uncentered `0/1` rewards stall on failed rollouts and why all-zero groups collapse gradient variance to `0`.
- **`scottyrl/train/sync.py` (`SyncTrainer`):** Implements `collect_batch(policy)` → `build_batch(groups)` → `update(seqs)` → `evaluate_now(policy)` over `Qwen/Qwen3.5-4B` (LoRA rank `32`) on Number Search and TextCraft-Synth.

## Primary arXiv Literature (Pinned from `raw-material/readings/arxiv-papers-digest.json`)
- **`[2308.08998]` (2023-08-17) ReST** — *Reinforced Self-Training (ReST) for Language Modeling* (Caglar Gulcehre, Tom Le Paine, Srivatsan Srinivasan): Alternates offline rollout generation with filtered policy updates for preference alignment.
- **`[2511.19399]` (2025-11-24) DR Tulu** — *DR Tulu: Reinforcement Learning with Evolving Rubrics for Deep Research* (Rulin
