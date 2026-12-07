# cmu-11768-ai-agents-concepts-research — Collection: research-papers

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-07`) | Files: 2

## Source: `research/papers/MATRIX.md`

# CMU 11-768 Primary Papers & Findings Matrix (61 arXiv Papers)

Every arXiv paper linked in the CMU 11-768 Fall 2026 syllabus (`raw-material/readings/arxiv-papers-digest.json`), organized by **Theme**, **Fundamental Limit**, **Platform Plane**, and **Half-Life Classification** (`durable_law` vs. `active_systems_moat` vs. `temporary_harness_patch`).

## Portfolio Distribution
- **Total Papers:** `61`
- **By Half-Life:** `durable_law`: 21 · `active_systems_moat`: 36 · `temporary_harness_patch`: 4
- **By Fundamental Limit:** `boundary_constraint`: 7 · `feedback_or_delay`: 10 · `incentive_or_proxy_gap`: 6 · `information`: 22 · `sample_support`: 11 · `waiting_or_movement`: 5

## 1. Harness Loops & Tool Protocols (6 papers)

| arXiv | Date | Paper | Limit | Platform Plane | Half-Life | Grounded Finding |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [`2512.24601`](https://arxiv.org/abs/2512.24601) | 2025-12-31 | **Recursive Language Models** | `boundary_constraint` | Plane 1 · Execution & Security | `active_systems_moat` | We study allowing large language models (LLMs) to process arbitrarily long prompts through the lens of inference-time scaling. |
| [`2411.15100`](https://arxiv.org/abs/2411.15100) | 2024-11-22 | **XGrammar** | `boundary_constraint` | Plane 1 · Execution & Security | `durable_law` | The applications of LLM Agents are becoming increasingly complex and diverse, leading to a high demand for structured outputs that can be parsed into code, structured function calls, and... |
| [`2403.15452`](https://arxiv.org/abs/2403.15452) | 2024-03-18 | **What Are Tools Anyway?** | `boundary_constraint` | Plane 1 · Execution & Security | `durable_law` | Language models (LMs) are powerful yet mostly for text generation tasks. |
| [`2402.01030`](https://arxiv.org/abs/2402.01030) | 2024-02-01 | **CodeAct** | `boundary_constraint` | Plane 1 · Execution & Security | `active_systems_moat` | Large Language Model (LLM) agents, capable of performing a broad range of actions, such as invoking tools and controlling robots, show great potential in tackling real-world challenges. |
| [`2302.04761`](https://arxiv.org/abs/2302.04761) | 2023-02-09 | **Toolformer** | `boundary_constraint` | Plane 1 · Execution & Security | `active_systems_moat` | Language models (LMs) exhibit remarkable abilities to solve new tasks from just a few examples or textual instructions, especially at scale. |
| [`2210.03629`](https://arxiv.org/abs/2210.03629) | 2022-10-06 | **ReAct** | `boundary_constraint` | Plane 1 · Execution & Security | `durable_law` | While large language models (LLMs) have demonstrated impressive capabilities across tasks in language understanding and interactive decision making, their abilities for reasoning (e.g. |

## 3. Skills, Memory & Grounded Planning (21 papers)

| arXiv | Date | Paper | Limit | Platform Plane | Half-Life | Grounded Finding |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [`2606.01533`](https://arxiv.org/abs/2606.01533) | 2026-06-01 | **Multi-Agent Computer Use (MACU)** | `feedback_or_delay` | Plane 3 · Self-Improving Flywheel | `active_systems_moat` | Computer use agents (CUAs) today are primarily deployed as single serial agents. |
| [`2605.06639`](https://arxiv.org/abs/2605.06639) | 2026-05-07 | **Recursive Agent Optimization (RAO)** | `feedback_or_delay` | Plane 3 · Self-Improving Flywheel | `active_systems_moat` | We introduce Recursive Agent Optimization (RAO), a reinforcement learning approach for training recursive agents: agents that can spawn and delegate sub-tasks to new instantiations of the... |
| [`2606.09833`](https://arxiv.org/abs/2606.09833) | 2026-04-20 | **CollabSkill: Evaluating Human-Agent Collaboration on Real-World Tasks** | `sample_support` | Plane 1 · Execution & Security | `active_systems_moat` | AI agents are reshaping the workspace, leading to drastic change of how humans work. |
| [`2603.01203`](https://arxiv.org/abs/2603.01203) | 2026-03-01 | **How Well Does Agent Development Reflect Real-World Work?** | `sample_support` | Plane 1 · Execution & Security | `active_systems_moat` | AI agents are increasingly developed and evaluated on benchmarks relevant to human work, yet it remains unclear how representative these benchmarking efforts are of the labor market as a... |
| [`2602.16699`](https://arxiv.org/abs/2602.16699) | 2026-02-18 | **Calibrate-Then-Act** | `feedback_or_delay` | Plane 3 · Self-Improving Flywheel | `active_systems_moat` | LLM agents are deployed in environ

## Source: `research/papers/durable-laws-vs-hacks.md`

# Durable Engineering Laws vs. Temporary Harness Patches

> **Strategic Rule for a Multi-Product Agent Company:** Never build company equity on temporary workarounds that base-model labs will absorb into weights within 6–12 months. Build the shared platform substrate strictly on **Durable Laws** and **Active Systems Moats**.

## 1. Durable Laws (Survive Every Model Generation)
These stem from physics, probability, formal languages, or information theory—no larger base model repeals them:

| Law | Fundamental Limit | Exact Evidence in This Repo | Platform Design Consequence |
| :--- | :--- | :--- | :--- |
| **Quadratic Multi-Turn Prefill** | `waiting_or_movement` | `L3`, `labs/lab02` (245k broken-prefix vs. 37.8k cached tokens, **84.6%** savings) | Every agent prompt must be compiled with an immutable leading prefix and append-only tail; dynamic state never enters line 1. |
| **Syntax ≠ Truth or Safety** | `boundary_constraint` | `L2`, `L13`, `labs/lab01` & `lab07` (38.0% prompt-only escape vs. 1.5% defense-in-depth) | PDA/JSON grammar masking only prevents crashes. Security lives strictly outside prompts in ephemeral sandboxes, least-privilege credential proxies, and runtime monitors. |
| **Many-to-One Detokenization (TITO)** | `boundary_constraint` | `L12`, `A3` (`scottyrl/datagen.py`), `labs/lab06` (7.15× sequence-extension token savings) | Any RL flywheel that logs plain text strings instead of exact token IDs + sampling logprobs silently corrupts off-policy updates. |
| **Bayes Verifier False-Positive Ceiling** | `incentive_or_proxy_gap` | `L20`, `labs/lab08` (oracle `Pass@64 = 1.000` vs. `0.600` ceiling at 15% FPR) | Scaling test-time samples hits a hard wall under noisy judges. Moat = deterministic verifier cages + calibrated error-family macro-MCC (`A2`, `lab07`: 78.2% acc = 0.000 MCC). |
| **Generation-Verification Asymmetry** | `information` / `feedback_or_delay` | `L22` (*"Generation is cheap"*), `L19`, `labs/lab08` (40 bloated PRs/day → 31/day backlog) | Human attention is the bottleneck. Products win by minimizing verification time (upfront clarification + small scoped diffs + attached proof bundles), not maximizing raw generation volume. |
| **Reversibility Bounds Tree Search** | `waiting_or_movement` | `L21` (JY Koh tree search & simulation) | Branching and backtracking require cheap state snapshots or offline simulation—never run tree search over irreversible live API mutations. |

## 2. Active Systems Moats (2026–2028 Compounding Engineering Advantage)
These require serious distributed systems, evaluation, and security engineering that foundation-model APIs do not give you out of the box:
1. **Bounded-Staleness Async Producer-Consumer RL (`SkyRL`/`Tinker` + Prefix Trees):** Lifting GPU utilization from ~29% under sync stragglers to >90% while preventing policy-lag collapse (`L12`, `A3`, `lab06`).
2. **Progressive-Disclosure `SKILL.md` Catalog + Regression Pruning:** Cuts 20-skill prompt bloat by 89.6% (`lab03`), while continuously auditing skills because skills still hurt on 13/87 tasks (`L4` SkillsBench).
3. **Hybrid Visual + Accessibility/DOM Grounding & Multi-Hop Retrieval:** Lifts GUI click reliability from 62.3% → 95.0% under layout shifts and multi-hop recall from 30.3% → 90.0% (`lab04`).
4. **Harness-to-Weights Data Flywheel:** Capturing verified TITO trajectories from production harnesses and graduating recurring failure modes into cheaper, faster LoRA/specialized weights (`L1`, `L8`, `L9`, `L12`).

## 3. Temporary Harness Patches (Treat as Disposable — Prune on Every Model Upgrade)
- Hand-tuned chain-of-thought formatting prompts (`Let's think step by step`, verbose few-shot roleplay).
- Multi-stage static retry scripts built solely to compensate for an older model's weak tool calling.
- Eagerly injected mega-prompts ("dump 25 runbooks into system prompt") that actively displace stronger native strategies in newer models.
