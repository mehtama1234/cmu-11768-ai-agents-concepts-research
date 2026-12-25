---

<!-- Slide 1 -->

Core Thesis · Slide 01

# Outer Loops, Prefix Caching, and Hard Boundaries Turn Text Models Into Dependable Agents

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Primary Sources:** `raw-material/slides/text/lecture-01-agents.txt` through `2026-11-19-karthik-narasimhan.txt`, `raw-material/assignments/assignment-1/ASSIGNMENT.md` through `assignment-3/ASSIGNMENT.md`

## Why Do Raw Language Models Fail on Multi-Step Work Without Outer Controls?

A language model only predicts the next word-piece; turning it into a dependable agent requires outer loops, stable caching, grounded observations, exact-ID RL systems, OS containment, and calibrated verifiers.

- **Compound Failures & Quadratic Cost:** A `3%` unmasked formatting error causes `58.5%` crashes over `30` turns (`lab01`), while broken prompt prefixes bill `245,250` vs. `37,755` word-pieces (`lab02`).
- **Grounding & Training Parity:** Hybrid DOM + visual grounding lifts GUI clicks `62.3% → 95.0%` (`lab04`), while exact-ID stitching (`7.15x` less work) and async group-scored policy updates (`92.4%` GPU use) remove RL bottlenecks (`lab06`).
- **Containment & Review Velocity:** Layering sandboxes + monitors cuts unsafe escapes `38.0% → 1.5%` (`lab07`), while scoped test-verified PRs clear with `0` backlog (`lab08`).

---

<!-- Slide 2 -->

Agent Realities & Limits · Slide 02

## Five Agent Realities and Six Limits Govern Every System Choice

Every design decision in CMU 11-768: AI Agents resolves one of six fundamental limits.

- **`boundary_constraint` (`lab01`, `lab07`):** Grammar masks enforce syntax (`41.5% → 87.0%`), while OS sandboxes + credential proxies + runtime monitors contain unsafe actions (`38.0% → 1.5%`).
- **`waiting_or_movement` (`lab02`, `lab06`):** Stable key-value-cache prefixes save `84.6%` prompt work; sequence stitching (`7.15x`) and async group-scored policy updates (`25.4% → 92.4%`) remove replay and straggler waits.
- **`sample_support` (`lab03`):** Progressive disclosure cuts `20`-skill prompts `89.6%`, and affordance-checked replanning lifts `8`-step completion `26.0% → 84.0%`.
- **`information` (`lab04`):** Hybrid DOM + pixel views (`95.0%`) and multi-hop search (`91.0%`) supply missing state truth.
- **`incentive_or_proxy_gap` (`lab05`):** Action masking (`85.0% → 0.0%` wasted loss) and group-scored policy updates (`0 → 6` negative updates) fix wasted gradients.
- **`feedback_or_delay` (`lab08`):** Imperfect verifiers cap `Pass@64` at `0.600`, and unverified diffs create `31`-PR daily backlogs.

---

<!-- Slide 3 -->

Mechanism 01 · Harness Loops · Slide 03

## Outer Harness Loops and Typed Tool Contracts (`lab01`)

Why do raw models crash on multi-step tool tasks unless wrapped in a recoverable outer loop?

### Mechanism (`boundary_constraint`)
- **PDA Grammar Masks (`[2411.15100]` XGrammar):** Enforce valid JSON/tool syntax across subword piece boundaries without checking truth or permissions.
- **Recoverable Tool Errors & `CodeAct` (`[2402.01030]`):** Convert parse failures into structured `tool` observations for self-correction, and run multi-tool loops inside sandboxed Python.

### Verified Result (`lab01_harness_loops_and_tool_protocols.py`)
- **`30`-turn episodes (`200` runs):** Unmasked `3%` parse errors crash `58.5%` of runs (`41.5%` completion).
- **PDA masking + recovery:** Lifts completion to **`87.0%`**, and `CodeAct` cuts round-trips **`6.0x`**.

---

<!-- Slide 4 -->

Mechanism 02 · Prefix Caching & Compaction · Slide 04

## Stable Prompt Prefixes and Rule Pinning (`lab02`)

Why do multi-turn agents grow quadratically expensive and forget standing safety rules?

### Mechanism (`waiting_or_movement`)
- **key-value-Cache Prefix Stability:** Appending history costs `O(T^2)` unless leading prefixes stay identical; mutating one top item invalidates the cache.
- **Pinned Compaction:** Summarizing old middle turns past `6,000` word-pieces bounds length, but standing rules must be pinned outside the summary (preventing OpenClaw-style deletions).

### Verified Result (`lab02_context_economics_and_compaction.py`)
- **`30` turns:** Broken prefix bills `245,250` vs. **`37,755`** cached (**`84.6%`** savings) and `30,465` with `6k` compaction.
- **`3` compactions:** Unpinned rule survival drops to **`0.422`** vs. **`1.0`** when pinned.

---

<!-- Slide 5 -->

Mechanism 03 · Skills & Grounded Planning · Slide 05

## On-Demand Skill Loading and Affordance Replanning (`lab03`)

Why do eagerly loaded manuals and rigid open-loop plans fail on multi-step tasks?

### Mechanism (`sample_support`)
- **Progressive Disclosure (`SKILL.md`):** Keep only YAML `name` and `description` in the base prompt; load full instructions on `invoke_skill` (SkillsBench lifts pass rate `33.9% → 50.5%`, though hurting on `13/87` tasks).
- **Affordance-Checked Replanning (`[2204.01691]` SayCan):** Treat plans as revisable proposals checked against what the environment can currently execute.

### Verified Result (`lab03_skills_memory_and_grounded_planning.py`)
- **`20`-skill catalog:** Progressive disclosure cuts base prompt from `13,000` to **`1,350`** word-pieces (**`89.6%`** cut).
- **`8`-step tasks under drift:** Open-loop succeeds **`26.0%`** vs. **`84.0%`** with affordance replanning.

---

<!-- Slide 6 -->

Mechanism 04 · Observation Grounding · Slide 06

## Observation Grounding Across Coding, GUI, and Deep Research (`lab04`)

Why do coding, GUI, and research agents fail whenever their observation channel lacks ground truth?

### Mechanism (`information`)
- **Coding (`L6`):** Localize → reproduce → targeted diff edit → test-verify (`[2310.06770]` SWE-bench).
- **GUI (`L7`) & Deep Research (`L10`):** Combine pixels with DOM/accessibility trees (`[2508.09123]` OpenCUA) and run iterative multi-hop queries (`[2511.19399]` DR Tulu, `[2603.04384]` AgentIR).

### Verified Result (`lab04_coding_gui_and_deep_research_domains.py`)
- **GUI clicks (`300` trials):** Pixel-only **`62.3%`** → hybrid DOM + visual **`95.0%`**.
- **Multi-hop research:** Single-hop recall **`32.0%`** → multi-hop **`91.0%`**.

---

<!-- Slide 7 -->

Mechanism 05 · Action Masking & Group RL · Slide 07

## Action Loss Masking and Group-Centered Rewards (`lab05`)

Why do standard imitation training and raw `0/1` rewards stall on multi-turn agents?

### Mechanism (`incentive_or_proxy_gap`)
- **Observation Loss Masking (`L8`):** Mask environment outputs so training updates apply only to assistant choices.
- **group-scored policy updates Group Centering (`[2402.03300]`):** `A_i = r_i - mean(r)` turns failed rollouts into negative updates without a value critic (collapsing only when all `G` rollouts tie).

### Verified Result (`lab05_trajectory_sft_and_group_rl.py`)
- **Trajectory example-following training:** Unmasked wastes **`85.0%`** of loss on stdout vs. **`0.0%`** masked.
- **`6` failures in group:** REINFORCE gives **`0`** negative updates vs. group-scored policy updates **`6`** (`-0.25` fail / `+0.75` win; `0.0` on all-zero groups).

---

<!-- Slide 8 -->

Mechanism 06 · Exact IDs & Async RL · Slide 08

## Exact ID Passing, Sequence Stitching, and Async Overlap (`lab06`)

Why do multi-turn RL runs waste compute on re-encoding, replay, and straggler waits?

### Mechanism (`waiting_or_movement`)
- **ID-In, ID-Out (`TITO`) & Sequence Stitching:** Pass exact piece IDs + log-probabilities (`scottyrl/datagen.py`) and preserve `<think>` history so episodes stitch into one sequence; prefix trees compress up to `9.43x`.
- **Async Producer-Consumer group-scored policy updates:** Overlap rollouts with updates under bounded staleness and importance weighting.

### Verified Result (`lab06_tito_sequence_extension_and_async_rl.py`)
- **`12` turns:** Stitched **`6,800`** vs. unstitched `48,600` word-pieces (**`7.15x`** less work).
- **GPU utilization:** Synchronous straggler barriers **`25.4%`** → Async group-scored policy updates **`92.4%`**.

---

<!-- Slide 9 -->

Mechanism 07 · Evals & Containment · Slide 09

## Grounded Multi-Family Judges and OS Containment (`lab07`)

Why do blind accuracy scores and written prompt rules fail to catch errors and escapes?

### Mechanism (`boundary_constraint`)
- **Terminal-Exclusion Macro-MCC (`A2`):** Exclude `execution_failure` from downstream chart families and score with macro-MCC so rubber-stamp judges cannot hide.
- **Defense-in-Depth (`L13`):** Ephemeral OS sandboxes (`Modal`, `Docker`), external credential proxies, and runtime tool monitors.

### Verified Result (`lab07_agent_evals_sandboxing_and_monitoring.py`)
- **Judge quality:** Blind judge scores `0.782` accuracy yet **`0.0`** macro-MCC vs. grounded **`0.778`** macro-MCC (`0.926` accuracy).
- **Unsafe action escape:** Prompt-only **`38.0%`** → defense-in-depth **`1.5%`**.

---

<!-- Slide 10 -->

Mechanism 08 · Search & Trust · Slide 10

## Verifier Ceilings, Tree Search, and Scoped Clarified Diffs (`lab08`)

Why do more agent attempts plateau under weak verifiers and create human review backlogs?

### Mechanism (`feedback_or_delay`)
- **Verifier Ceiling (`L20`):** Imperfect false-positive rate `r` caps selection at `p*q / (p*q + (1-p)*r)`; PDR, RTV, and reversible tree search (`L21`) improve selection.
- **Generation-Verification Asymmetry (`L22`):** Upfront clarification and minimal test-verified diffs prevent review overload.

### Verified Result (`lab08_trajectory_search_frameworks_and_trust.py`)
- **`k = 64`:** Oracle `Pass@64` reaches **`1.0`**, while a `15%`-FPR verifier caps selection at **`0.6`**.
- **Daily PR flow:** `40` bloated PRs clear `9` (**`31`** backlog) vs. `12` clarified, verified PRs clearing with **`0`** backlog.
