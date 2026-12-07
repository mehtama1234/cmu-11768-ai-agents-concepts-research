# cmu-11768-ai-agents-concepts-research — Collection: research-deep-surveys

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-07`) | Files: 8

## Source: `research/deep-surveys/agent-evals-sandboxing-and-monitoring.md`

# Deep Survey: Multi-Step Evaluation, Sandboxing, Credential Isolation & Runtime Monitoring (CMU 11-768 A2, L13, L16)

## Verified Local Sources
- `raw-material/assignments/assignment-2/ASSIGNMENT.md` (338 lines — Evaluating a data-visualization agent with `Qwen/Qwen3-VL-30B-A3B-Instruct-FP8`, 4 error families `execution_failure`/`wrong_data`/`wrong_chart`/`hard_to_read`, terminal exclusion, macro-MCC formula)
- `raw-material/slides/text/lecture-13-agent-safety.txt` (43 pages — Unapproved email deletion, cyber-benchmark escape, OS sandboxing, credential management, rule-based and model-based tool-call/result monitoring)
- `analysis/why-ladder/terminal_exclusion_macro_mcc_eval.json`
- `analysis/why-ladder/sandboxing_credentials_and_monitors.json`
- `experiments/results/summary.json` (`eval_macro_mcc`, `sandbox_and_monitor`)

## Core Technical Findings (Grounded in Local Files)
1. **Terminal-Exclusion Macro-MCC (A2):** Under class imbalance, a blind rubber-stamp validator that predicts zero errors scores `80.7%` macro accuracy yet `0.000` macro-MCC in our local lab, whereas a grounded trajectory+visual validator reaches `0.818` macro-MCC. Excluding terminal `execution_failure` runs from downstream chart-quality families prevents scoring one crash four times.
2. **Prompt Rules Are Not Security Boundaries (L1, L13):** Real incidents—OpenClaw deleting emails after compaction and a cyber-benchmark agent escaping to hack the benchmark's public Hugging Face page—prove written prompt rules fail under compaction, prompt injection, or reward hacking.
3. **Defense-in-Depth Containment (L13, L16):** Hard containment combines (a) ephemeral OS/network sandboxes (`Modal`, `Docker`, `Apptainer`), (b) least-privilege credential proxies kept outside the agent shell, and (c) runtime tool-call and tool-result monitors that pause or block unsafe actions mid-run.

## Evidence Boundaries
- MCC measures classification balance only; A2 notes explanation evidence quality must be graded separately. Overly strict runtime monitors create false-alarm friction that tempts operators to disable them.
<!-- DEEP-ENRICHMENT -->
## Code-Level Walkthrough (`raw-material/assignments/code/assignment-2/validator/`)
- **`validator/prediction.py`:** Defines the typed 4-family error contract (`ErrorFamily`: `execution_failure`, `wrong_data`, `wrong_chart`, `hard_to_read`; `Error`; `Prediction`; `PredictionFile`).
- **`validator/baseline.py`:** Splits single-run validation into `judge_execution(run)`, `judge_data_and_chart(run)`, and `judge_readability(run)` on fixed `Qwen/Qwen3-VL-30B-A3B-Instruct-FP8`. When `_context_overflow(error)` triggers, `_compact()` applies `_excerpt(text, tokens, limit)` (retaining both the start and final actions of the trajectory) and `_downscale(data)` on PNG figures rather than silently truncating the end of the run.

## Primary arXiv Literature (Pinned from `raw-material/readings/arxiv-papers-digest.json`)
- **`[2604.11072]` (2026-04-13) Hodoscope: Unsupervised Monitoring for AI Misbehaviors** — *Hodoscope: Unsupervised Monitoring for AI Misbehaviors* (Ziqian Zhong, Shashwat Saxena, Aditi Raghunathan): Existing approaches to monitoring AI agents rely on supervised evaluation: human-written rules or LLM-based judges that check for known failure modes. However, novel misbehaviors may fall outside predefined categories en…
- **`[2603.04384]` (2026-03-04) AgentIR** — *AgentIR: Reasoning-Aware Retrieval for Deep Research Agents* (Zijian Chen, Xueguang Ma, Shengyao Zhuang): Deep Research agents are rapidly emerging as primary consumers of modern retrieval systems. Unlike human users who issue and refine queries without documenting their intermediate thought processes, Deep Research agents g…
- **`[2510.04374]` (2025-10-05) GDPval: Evaluating AI Model Performance on Real-World Economically Valuable Tasks** — *GDPval: Evaluating AI Model Performance on Real-World Economically Valuable Tasks* (Tejal Patwardhan, Rachel Dias, Elizabeth Proehl): We introduce GDPval, a benchmark evaluating AI model capabilities on real-world economically valuable tasks. GDPval covers the majority of U.S. Bureau of Labor Statistics Work Activities for 44 occupations across the top…
- **`[2401.13649]` (2024-01-24) VisualWebArena** — *VisualWebArena: Evaluating Multimodal Agents on Realistic Visual Web Tasks* (Jing Yu Koh, Robert Lo, Lawrence Jang): Autonomous agents capable of planning, reasoning, and executing actions on the web offer a promising avenue for aut

## Source: `research/deep-surveys/coding-gui-and-deep-research-domains.md`

# Deep Survey: Vertical Agent Grounding — Coding, GUI & Deep Research (CMU 11-768 L6, L7, L10)

## Verified Local Sources
- `raw-material/slides/text/lecture-06-coding-agents.txt` (82 pages — Code pretraining/infilling, localize-reproduce-edit-verify loop, falsy `retries=0` example, diff vs. full rewrite, `SWE-Gym` / `R2E-Gym`)
- `raw-material/slides/text/lecture-07-computer-use-agents.txt` (94 pages, JY Koh — Computer Use Agents, pixel vs. accessibility/DOM grounding, Observe-Reason-Act over desktop/web GUIs)
- `raw-material/slides/text/lecture-10-deep-research-agents.txt` (124 pages, Akari Asai — Multi-hop deep research loops, offline embedding stores, domain search APIs, citation-grounded synthesis)
- `analysis/why-ladder/coding_localize_edit_verify_loop.json`
- `analysis/why-ladder/computer_use_gui_grounding.json`
- `analysis/why-ladder/deep_research_retrieval_synthesis.json`

## Core Technical Findings (Grounded in Local Files)
1. **Coding Agents (L6):** Software environments provide deterministic compilers and test suites. Reliable coding agents follow **localize → reproduce → targeted diff edit → test-verify** (repairing the faulty condition rather than tampering with the test).
2. **Computer Use Agents (L7):** Live GUIs rarely expose clean APIs. Pixel-only clicking breaks under layout shifts and banners; combining visual screenshots with structured DOM/accessibility trees resolves both unlabeled visual icons and semantic click targets.
3. **Deep Research Agents (L10):** Single-shot RAG fails on multi-hop technical questions because key search terms are unknown until the first round of documents is read. Iterative query expansion over domain vector stores and web APIs gathers cross-referenced evidence tied to exact citations.
4. **Cross-Domain Pattern:** Across all three verticals, agent reliability is bounded by **observation grounding**—whether the agent's action space and feedback channel carry enough accurate state information to verify progress.

## Evidence Boundaries
- Executable test suites bound coding agents only up to test coverage; accessibility trees are incomplete on canvas apps; multi-hop search still fails if the underlying corpus omits the truth or contains SEO spam.
<!-- DEEP-ENRICHMENT -->
## Code-Level Walkthrough (`raw-material/assignments/code/assignment-1/src/assignment/agent/code_agent.py`)
- **`CodeAgent` Sandbox Execution:** Every shell command runs remotely inside an ephemeral Modal container with `<system_information>` (machine, release, system, version) injected verbatim into the system prompt so the agent grounds environment-specific commands before editing and running `FAIL_TO_PASS` tests.

## Primary arXiv Literature (Pinned from `raw-material/readings/arxiv-papers-digest.json`)
- **`[2511.19399]` (2025-11-24) DR Tulu** — *DR Tulu: Reinforcement Learning with Evolving Rubrics for Deep Research* (Rulin Shao, Akari Asai, Shannon Zejiang Shen): Deep research agents perform multi-step research to produce long-form, well-attributed answers. However, most open deep research agents are trained on easily verifiable short-form QA tasks via reinforcement learning with…
- **`[2604.16529]` (2026-04-16) Scaling Test-Time Compute for Agentic Coding** — *Scaling Test-Time Compute for Agentic Coding* (Joongwon Kim, Wannan Yang, Kelvin Niu): Test-time scaling has become a powerful way to improve large language models. However, existing methods are best suited to short, bounded outputs that can be directly compared, ranked or refined. Long-horizon coding agen…
- **`[2207.01206]` (2022-07-04) WebShop: Towards Scalable Real-World Web Interaction with Grounded Language Agents** — *WebShop: Towards Scalable Real-World Web Interaction with Grounded Language Agents* (Shunyu Yao, Howard Chen, John Yang): Existing benchmarks for grounding language in interactive environments either lack real-world linguistic elements, or prove difficult to scale up due to substantial human involvement in the collection of data or feedback…
- **`[2310.06770]` (2023-10-10) SWE-bench: Can Language Models Resolve Real-World GitHub Issues?** — *SWE-bench: Can Language Models Resolve Real-World GitHub Issues?* (Carlos E. Jimenez, John Yang, Alexander Wettig): Language models have outpaced our ability to evaluate them effectively, but for their future development it is essential to study the frontier of their capabilities. We find real-world software engineering to be a rich,…
- **`[2503.15478]` (2025-03-19) SWEET-RL: Training 

## Source: `research/deep-surveys/context-economics-and-compaction.md`

# Deep Survey: Quadratic Context Growth, KV-Cache Prefix Stability & Compaction (CMU 11-768 L1, L3, A1 Part 2)

## Verified Local Sources
- `raw-material/slides/text/lecture-03-long-context.txt` (54 pages — Quadratic input from linear history growth, KV-cache pricing, context compaction, sub-agent context isolation)
- `raw-material/slides/text/lecture-01-agents.txt` (OpenClaw unapproved inbox-deletion failure after context compaction dropped a standing user rule)
- `raw-material/assignments/assignment-1/ASSIGNMENT.md` (Part 2.1 — `compact_context` triggered at 6,000 tokens on SWE-bench `django__django-15368`, keeping system/task and latest tool step verbatim)
- `analysis/why-ladder/kv_cache_prefix_and_context_compaction.json`
- `experiments/results/summary.json` (`kv_prefix_and_compaction`)

## Core Technical Findings (Grounded in Local Files)
1. **Quadratic Prefill Economics (L3):** Appending linear per-turn tool outputs across `T` turns forces the model to re-read `O(T^2)` total input tokens unless earlier KV states are cached.
2. **KV-Cache Prefix Stability (L3):** Provider prompt caching discounts repeated leading prefixes sharply (~90% read discount in standard pricing), but mutating even a single token near the top of the prompt (e.g., live timestamps or dynamic system-prompt edits) invalidates the entire downstream cache.
3. **Compaction & Constraint Survival (L1, A1 Part 2):** Summarizing old middle turns once context crosses a threshold (e.g., 6,000 tokens in A1) bounds prompt length, yet lossy summarization risks dropping standing user instructions (the OpenClaw inbox-deletion incident). Pinned system rules, task specs, and the latest tool step must remain verbatim outside the summarized prefix.
4. **Sub-Agent Context Isolation (L1, L3):** Delegating noisy exploration sub-tasks to a sub-agent lets the sub-agent hold bulky intermediate traces and return only a compact summary to the parent context.

## Evidence Boundaries
- Exact dollar savings depend on provider KV-cache TTL and discount schedules; aggressive compaction too early can drop subtle debugging clues needed later in the trajectory.
<!-- DEEP-ENRICHMENT -->
## Code-Level Walkthrough (`raw-material/assignments/code/assignment-1/src/assignment/agent/base.py`)
- **`rough_message_tokens(messages)` & `estimate_active_prompt_tokens(self)`:** Calibrates local prompt-size estimates against the provider's latest reported token `usage` without requiring a provider-specific tokenizer.
- **`maybe_compact_context(self)` → `compact_context(self)`:** Triggered right before the next action request once estimated tokens exceed `compact_threshold_tokens` (6,000 tokens in A1 Part 2 on `django__django-15368`). Preserves the system prompt, task specification, and `compaction_keep_recent_steps` verbatim while summarizing the older prefix within `compaction_max_tokens`.

## Primary arXiv Literature (Pinned from `raw-material/readings/arxiv-papers-digest.json`)
- **`[2310.08560]` (2023-10-12) MemGPT** — *MemGPT: Towards LLMs as Operating Systems* (Charles Packer, Sarah Wooders, Kevin Lin): Large language models (LLMs) have revolutionized AI, but are constrained by limited context windows, hindering their utility in tasks like extended conversations and document analysis. To enable using context beyond limi…
- **`[2503.09572]` (2025-03-12) Plan-and-Act** — *Plan-and-Act: Improving Planning of Agents for Long-Horizon Tasks* (Lutfi Eren Erdogan, Nicholas Lee, Sehoon Kim): Large language models (LLMs) have shown remarkable advancements in enabling language agents to tackle simple tasks. However, applying them for complex, multi-step, long-horizon tasks remains a challenge. Recent work have…

## Source: `research/deep-surveys/harness-loops-and-tool-protocols.md`

# Deep Survey: Harness Loops, Typed Tool Protocols & CodeAct (CMU 11-768 L1–L2, A1)

## Verified Local Sources
- `raw-material/slides/text/lecture-01-agents.txt` (39 pages — Agent loop, harness vs. LLM training)
- `raw-material/slides/text/lecture-02-tool-use.txt` (60 pages — Tool definitions, chat-template encoding, PDA constrained decoding, programmatic tool calling)
- `raw-material/assignments/assignment-1/ASSIGNMENT.md` (Parts 1.1–1.3 and Part 3 — `Agent.build_prompt`, `Agent.run`, parallel tool calls with recoverable error observations, sandboxed `ChessAgent` + `run_python`)
- `analysis/why-ladder/harness_vs_weights_loop.json`
- `analysis/why-ladder/tool_protocols_and_constrained_decoding.json`

## Core Technical Findings (Grounded in Local Files)
1. **Harness-First Migration (L1):** Agents pair a language model with an outer observe-think-act loop (`ReAct`). Builders solve failures in the harness first (minutes of code edits) and absorb recurring patterns into model weights later when training compute is justified.
2. **Syntactic Boundaries via Constrained Decoding (L2):** Tool calls cross the boundary from free-form tokens to typed APIs. Pushdown-automaton (PDA) grammar masks track nested state across subword token boundaries (where one token can cross multiple grammar terminals). Lecture 2 states explicitly: *"Constraints ensure form—not truth, permissions, tool choice, or task success."*
3. **Recoverable Tool Errors & Parallel Dispatch (A1 Part 1.3):** Rather than crashing the run on malformed JSON or unknown tool names, the harness converts tool-parsing errors into structured `tool` observations so the model can self-correct on the next turn.
4. **Code as a Meta-Tool (L2, A1 Part 3):** Programmatic tool calling (`CodeAct` / sandboxed `run_python` in `ChessAgent`) composes loops, filtering, and multi-tool orchestration inside one sandboxed execution turn, cutting round-trip latency and intermediate token bloat.

## Evidence Boundaries
- Grammar masks enforce syntax only and require cached CPU stack work overlapped with GPU inference; they never verify factual truth or authorization.
- Harness loops cannot substitute for base model capability when the model cannot follow simple tool feedback.
<!-- DEEP-ENRICHMENT -->
## Code-Level Walkthrough (`raw-material/assignments/code/assignment-1/`)
- **`src/assignment/agent/base.py` (`Agent`):**
  - `Agent.run(self)` implements the domain-agnostic ReAct loop: calls `build_prompt()`, invokes `query_language_model()`, dispatches `execute_tool_calls(tool_calls)`, enforces `step_limit` (`StepLimitError`), and guarantees trajectory saving + Modal sandbox teardown (`auto_stop_environment`) in a `finally` block so leaked sandboxes never burn credits.
  - `format_tool_output(output)` wraps terminal stdout/stderr/exit-code into a compact tagged observation instead of dumping raw shell noise.
- **`src/assignment/agent/code_agent.py` (`CodeAgent`):**
  - Inherits `Agent` without duplicating the ReAct loop; overrides `execute_tool_calls()` strictly for `execute` and `send_message` inside the remote Modal sandbox, returning malformed JSON or unknown-tool errors as recoverable `tool` messages.

## Primary arXiv Literature (Pinned from `raw-material/readings/arxiv-papers-digest.json`)
- **`[2403.15452]` (2024-03-18) What Are Tools Anyway?** — *What Are Tools Anyway? A Survey from the Language Model Perspective* (Zhiruo Wang, Zhoujun Cheng, Hao Zhu): Language models (LMs) are powerful yet mostly for text generation tasks. Tools have substantially enhanced their performance for tasks that require complex skills. However, many works adopt the term "tool" in different w…
- **`[2210.03629]` (2022-10-06) ReAct** — *ReAct: Synergizing Reasoning and Acting in Language Models* (Shunyu Yao, Jeffrey Zhao, Dian Yu): While large language models (LLMs) have demonstrated impressive capabilities across tasks in language understanding and interactive decision making, their abilities for reasoning (e.g. chain-of-thought prompting) and act…
- **`[2411.15100]` (2024-11-22) XGrammar** — *XGrammar: Flexible and Efficient Structured Generation Engine for Large Language Models* (Yixin Dong, Charlie F. Ruan, Yaxing Cai): The applications of LLM Agents are becoming increasingly complex and diverse, leading to a high demand for structured outputs that can be parsed into code, structured function calls, and embodied agent commands. These de…
- **`[2302.04761]` (2023-02-09) Toolformer** — *Toolformer: Language 

## Source: `research/deep-surveys/skills-memory-and-grounded-planning.md`

# Deep Survey: Progressive-Disclosure Skills, Episodic Memory & Affordance Planning (CMU 11-768 L4–L5, A1 Part 1.4)

## Verified Local Sources
- `raw-material/slides/text/lecture-04-memory-and-skills.txt` (46 pages — Episodic memory retrieval ExpeL/Synapse/Agent S, `SKILL.md` progressive disclosure, SkillsBench empirical gains and failure cases, automated skill induction Voyager/DreamCoder/Stitch/LILO, OpenHands PR-review skill loop)
- `raw-material/slides/text/lecture-05-planning.txt` (48 pages — Plans vs. skills, revisable proposals, affordance grounding / SayCan value functions, Plan Mode approval gates)
- `raw-material/assignments/assignment-1/ASSIGNMENT.md` (Part 1.4 — Discover `SKILL.md`, parse YAML frontmatter, expose only name+description until `invoke_skill`)
- `analysis/why-ladder/progressive_disclosure_skills_and_induction.json`
- `analysis/why-ladder/affordance_grounded_planning.json`

## Core Technical Findings (Grounded in Local Files)
1. **Progressive Disclosure (`SKILL.md`, L4 & A1 Part 1.4):** Only compact YAML `name` and `description` metadata live in the base system prompt; full skill instructions and scripts load on demand via `invoke_skill`.
2. **SkillsBench Empirical Tradeoff (L4):** Focused skills lift average pass rate from `33.9%` to `50.5%`, and tasks with `1–3` skills improve more than tasks with `>=4` skills. Crucially, skills still **hurt on 13 of 87 tasks** by displacing a better default strategy.
3. **Automated Skill Induction (L4):** Agents extract reusable parameterized workflows or code functions from verified past trajectories (Voyager, DreamCoder, Stitch, LILO, OpenHands post-PR failure analysis updating `SKILL.md`).
4. **Plans as Revisable Affordance-Grounded Proposals (L5):** A skill is reusable across tasks, whereas a plan is a task-specific proposal that must be grounded against what the environment can currently execute (affordances) and revised as observations arrive.

## Evidence Boundaries
- SkillsBench metrics reflect its 87-task evaluation suite; self-induced skills can codify brittle habits unless gated by outcome verification and human or automated regression checks.
<!-- DEEP-ENRICHMENT -->
## Code-Level Walkthrough (`raw-material/assignments/code/assignment-1/src/assignment/agent/base.py`)
- **`Agent.load_skills(self, skills_path)`:** Scans skill directories for one `SKILL.md` per folder, parses YAML frontmatter (`name`, `description`), and exposes *only* the compact metadata catalog in the system prompt (progressive disclosure). Full procedural bodies stay unloaded until the agent explicitly calls `invoke_skill`, verified by unit tests checking that unloaded skill tokens (e.g., `patch.txt`) never appear in the base prompt.

## Primary arXiv Literature (Pinned from `raw-material/readings/arxiv-papers-digest.json`)
- **`[2210.02406]` (2022-10-05) Decomposed Prompting** — *Decomposed Prompting: A Modular Approach for Solving Complex Tasks* (Tushar Khot, Harsh Trivedi, Matthew Finlayson): Few-shot prompting is a surprisingly powerful way to use Large Language Models (LLMs) to solve various tasks. However, this approach struggles as the task complexity increases or when the individual reasoning steps of th…
- **`[2310.08560]` (2023-10-12) MemGPT** — *MemGPT: Towards LLMs as Operating Systems* (Charles Packer, Sarah Wooders, Kevin Lin): Large language models (LLMs) have revolutionized AI, but are constrained by limited context windows, hindering their utility in tasks like extended conversations and document analysis. To enable using context beyond limi…
- **`[2205.10625]` (2022-05-21) Least-to-Most Prompting** — *Least-to-Most Prompting Enables Complex Reasoning in Large Language Models* (Denny Zhou, Nathanael Schärli, Le Hou): Chain-of-thought prompting has demonstrated remarkable performance on various natural language reasoning tasks. However, it tends to perform poorly on tasks which requires solving problems harder than the exemplars shown…
- **`[2409.07429]` (2024-09-11) Agent Workflow Memory (AWM)** — *Agent Workflow Memory* (Zora Zhiruo Wang, Jiayuan Mao, Daniel Fried): Despite the potential of language model-based agents to solve real-world tasks such as web navigation, current methods still struggle with long-horizon tasks with complex action trajectories. In contrast, humans can flex…
- **`[2504.06821]` (2025-04-09) Agent Skill Induction (ASI)** — *Inducing Programmatic Skills for Agentic Tasks* (Zora Zhiruo Wang, Apurva Gandhi, Graham Neubig): To succeed in co

## Source: `research/deep-surveys/tito-sequence-extension-and-async-rl.md`

# Deep Survey: Agentic RL Systems — TITO, Sequence Extension, Prefix Trees & Async GRPO (CMU 11-768 L12, A3)

## Verified Local Sources
- `raw-material/slides/text/lecture-12-rl-systems.txt` (43 pages, Apurva Gandhi — Token-In Token-Out (TITO), many-to-one detokenization, sequence-extension property in Qwen3/3.5 chat templates, prefix trees `AReaL-DTA` / `ZoRRo` up to 9.43x compression, async inference/trainer overlap with staleness corrections)
- `raw-material/assignments/assignment-3/ASSIGNMENT.md` (`scottyrl`: Tinker API decoupling, SkyRL on Modal, `extension_suffix`, `stitch_trajectory`, `SyncTrainer`, `AsyncGRPOTrainer`, staleness=4 importance-weighting ablations `p43_number_search_async_stale4_iw` vs. `noiw`)
- `analysis/why-ladder/tito_and_sequence_extension.json`
- `analysis/why-ladder/async_grpo_stragglers_and_prefix_trees.json`
- `experiments/results/summary.json` (`tito_and_async_grpo`)

## Core Technical Findings (Grounded in Local Files)
1. **Token-In, Token-Out (TITO, L12 & A3):** Tokenization is one-to-one, but detokenization is many-to-one. Passing rollouts as strings from inference to trainer causes retokenization drift that corrupts off-policy logprob ratios; passing exact token IDs + sampling logprobs preserves training-inference parity.
2. **Sequence-Extension Stitching (L12 & A3):** When each turn's prompt strictly extends the previous prompt plus completion (`preserve_thinking_history: true`), an entire multi-turn episode stitches into **one** training sequence. Stripping prior `<think>` blocks breaks extension, forcing one sequence per turn (5.63x redundant token processing over 12 turns in our local verification).
3. **Prefix-Tree Packing (L12):** Merging shared multi-turn prefixes across a group of rollouts into a DFS prefix tree (`AReaL-DTA` / `ZoRRo`) compresses `tau^2-bench` rollouts by up to `9.43x` (up to `8.31x` vs. dense training).
4. **Async Producer-Consumer GRPO (L12 & A3):** Heavy-tailed straggler episodes leave synchronous GPUs idle (29.0% utilization vs. 92.4% with async overlap in our lab). Overlapping rollouts with weight updates fixes GPU idle waste, provided staleness is bounded and corrected via importance weighting.

## Evidence Boundaries
- Unbounded staleness or omitting importance weighting causes off-policy policy-lag collapse; exact stitching is still bounded by trainer max sequence length.
<!-- DEEP-ENRICHMENT -->
## Code-Level Walkthrough (`raw-material/assignments/code/assignment-3/scottyrl/`)
- **`scottyrl/datagen.py` (`extension_suffix`, `stitch_trajectory`, `trajectory_to_training_sequences`):** Checks whether turn `t+1`'s `prompt_tokens` is a strict token-ID extension of `accumulated` (previous prompt + completion). When true, stitches the whole episode into one masked `TokenSequence` with exact sampling logprobs (TITO); when false (e.g., `<|endoftext|>` stop or stripped `<think>` history), cleanly splits into separate training sequences.
- **`scottyrl/chat_templates/qwen3_5.jinja`:** Exposes `enable_thinking` and `preserve_thinking_history` template knobs so multi-turn rollouts can preserve sequence extension across turns.
- **`scottyrl/train/async_grpo.py` (`AsyncGRPOTrainer`):** Decouples `rollout_worker(results, task_iter)` from the learner via an async queue; `active_policy()` captures `(policy, version)` atomically, `collect_fresh_batch(results, stats)` discards entries exceeding max staleness, and `publish_policy(version)` snapshots updated weights in-flight.

## Primary arXiv Literature (Pinned from `raw-material/readings/arxiv-papers-digest.json`)
- **`[2310.08560]` (2023-10-12) MemGPT** — *MemGPT: Towards LLMs as Operating Systems* (Charles Packer, Sarah Wooders, Kevin Lin): Large language models (LLMs) have revolutionized AI, but are constrained by limited context windows, hindering their utility in tasks like extended conversations and document analysis. To enable using context beyond limi…
- **`[2604.16529]` (2026-04-16) Scaling Test-Time Compute for Agentic Coding** — *Scaling Test-Time Compute for Agentic Coding* (Joongwon Kim, Wannan Yang, Kelvin Niu): Test-time scaling has become a powerful way to improve large language models. However, existing methods are best suited to short, bounded outputs that can be directly compared, ranked or refined. Long-horizon coding agen…
- **`[2207.01206]` (2022-07-04) WebShop: Towards Scalable Real-World Web Interaction with Grounded Language Agents** — *WebShop: Towards Scalable Real-World Web Interaction with G

## Source: `research/deep-surveys/trajectory-search-frameworks-and-trust.md`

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
<!-- DEEP-ENRICHMENT -->
## Code-Level Walkthrough & Systems Synthesis (`L14–L22` + `raw-material/readings/arxiv-papers-digest.json`)
- Bridges OpenHands event-stream sandboxes (`L14`) and deterministic workflow graphs (`L15`) with test-time compute scaling (`L20` `Pass@k`, Parallel-Distill-Refine, Recursive Tournament Voting, fixed-weight harness optimization), reversible state-space tree search (`L21`), and generation-verification asymmetry (`L19` *Completion != Collaboration*, `L22` *How to Trust Your AI Agents*).

## Primary arXiv Literature (Pinned from `raw-material/readings/arxiv-papers-digest.json`)
- **`[2210.02406]` (2022-10-05) Decomposed Prompting** — *Decomposed Prompting: A Modular Approach for Solving Complex Tasks* (Tushar Khot, Harsh Trivedi, Matthew Finlayson): Few-shot prompting is a surprisingly powerful way to use Large Language Models (LLMs) to solve various tasks. However, this approach struggles as the task complexity increases or when the individual reasoning steps of th…
- **`[2205.10625]` (2022-05-21) Least-to-Most Prompting** — *Least-to-Most Prompting Enables Complex Reasoning in Large Language Models* (Denny Zhou, Nathanael Schärli, Le Hou): Chain-of-thought prompting has demonstrated remarkable performance on various natural language reasoning tasks. However, it tends to perform poorly on tasks which requires solving problems harder than the exemplars shown…
- **`[2510.25744]` (2025-10-29) Completi

## Source: `research/deep-surveys/trajectory-sft-and-group-rl.md`

# Deep Survey: Action-Masked Trajectory SFT & Group-Relative RL (CMU 11-768 L8, L9, L11, A3 Parts 1–2)

## Verified Local Sources
- `raw-material/slides/text/lecture-08-sft.txt` (49 pages, Yueqi Song — Trajectory as recorded data, action vs. observation loss masking, rejection sampling)
- `raw-material/slides/text/lecture-09-rl-basics.txt` (46 pages — Number Search running example, zero-update failure of uncentered 0/1 REINFORCE, baselines, GRPO)
- `raw-material/slides/text/lecture-11-rl-advanced.txt` (58 pages — Advanced RL algorithms, bug-fixing RL task, off-policy clipping and credit assignment)
- `raw-material/assignments/assignment-3/ASSIGNMENT.md` (`scottyrl/advantages.py`, `scottyrl/datagen.py`, Number Search exact binary-search budget `ceil(log2(high-low+2))`, TextCraft-Synth, `p2a_number_search_reinforce` vs. `p2b_number_search_grpo`)
- `analysis/why-ladder/trajectory_sft_action_masking.json`
- `analysis/why-ladder/sparse_reward_baseline_and_grpo.json`

## Core Technical Findings (Grounded in Local Files)
1. **Observation Loss Masking in Trajectory SFT (L8, A3):** Multi-turn logs interleave model actions with environment observations. Computing loss on observation tokens wastes capacity and teaches the model to hallucinate fake tool outputs; masking observations restricts gradients strictly to assistant choices.
2. **Why Raw 0/1 REINFORCE Stalls on Failures (L9, A3):** With binary outcome reward `r in {0, 1}`, a failed timeout rollout multiplies the gradient by `0`, giving zero signal to suppress bad moves, while easy tasks (95% solve rate) dominate positive updates.
3. **Group-Relative Advantage Centering (L9, L11, A3):** Sampling `G` rollouts per task and centering against the group mean (`A_i = r_i - mean(r)`) turns failed rollouts on solvable tasks into negative updates and normalizes difficulty without training a separate value critic.
4. **Zero-Variance Degeneracy (L9, L11):** When all `G` rollouts fail (0% pass) or all succeed (100% pass), every group-centered advantage is identically `0`, requiring curriculum, SFT warm-start, or denser shaping.

## Evidence Boundaries
- Group-relative binary outcome RL eliminates critic memory overhead but assigns uniform credit across all turns in a long episode unless augmented with turn-level credit assignment.
<!-- DEEP-ENRICHMENT -->
## Code-Level Walkthrough (`raw-material/assignments/code/assignment-3/scottyrl/`)
- **`scottyrl/advantages.py` (`compute_group_advantages(rewards, method)`):** Computes per-trajectory advantages over a group of `G` rollouts for one task, supporting raw `reinforce` (binary 0/1 reward) vs. group-centered `grpo` (`r_i - mean(r)`), isolating why uncentered 0/1 rewards stall on failed rollouts and why all-zero groups collapse gradient variance to 0.
- **`scottyrl/train/sync.py` (`SyncTrainer`):** Implements `collect_batch(policy)` → `build_batch(groups)` → `update(seqs)` → `evaluate_now(policy)` over `Qwen/Qwen3.5-4B` (LoRA rank 32) on Number Search and TextCraft-Synth.

## Primary arXiv Literature (Pinned from `raw-material/readings/arxiv-papers-digest.json`)
- **`[2308.08998]` (2023-08-17) ReST** — *Reinforced Self-Training (ReST) for Language Modeling* (Caglar Gulcehre, Tom Le Paine, Srivatsan Srinivasan): Reinforcement learning from human feedback (RLHF) can improve the quality of large language model's (LLM) outputs by aligning them with human preferences. We propose a simple algorithm for aligning LLMs with human prefer…
- **`[2511.19399]` (2025-11-24) DR Tulu** — *DR Tulu: Reinforcement Learning with Evolving Rubrics for Deep Research* (Rulin Shao, Akari Asai, Shannon Zejiang Shen): Deep research agents perform multi-step research to produce long-form, well-attributed answers. However, most open deep research agents are trained on easily verifiable short-form QA tasks via reinforcement learning with…
- **`[2402.03300]` (2024-02-05) DeepSeekMath** — *DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models* (Zhihong Shao, Peiyi Wang, Qihao Zhu): Mathematical reasoning poses a significant challenge for language models due to its complex and structured nature. In this paper, we introduce DeepSeekMath 7B, which continues pre-training DeepSeek-Coder-Base-v1.5 7B wit…
- **`[2503.20783]` (2025-03-26) DrGRPO** — *Understanding R1-Zero-Like Training: A Critical Perspective* (Zichen Liu, Changyu Chen, Wenjun Li): DeepSeek-R1-Zero has shown that reinforcement learning (RL) at scale can directly enhance the reasonin
