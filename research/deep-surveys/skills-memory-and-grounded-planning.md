# On-Demand Skill Loading and Affordance-Checked Replanning Prevent Prompt Bloat and Drift

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Verified Local Sources:**
  - `raw-material/slides/text/lecture-04-memory-and-skills.txt` (46 pages — Episodic memory retrieval ExpeL/Synapse/Agent S, `SKILL.md` progressive disclosure, SkillsBench empirical gains and failure cases, automated skill induction Voyager/DreamCoder/Stitch/LILO, OpenHands PR-review skill loop)
  - `raw-material/slides/text/lecture-05-planning.txt` (48 pages — Plans vs. skills, revisable proposals, affordance grounding / SayCan value functions, Plan Mode approval gates)
  - `raw-material/assignments/assignment-1/ASSIGNMENT.md` (Part 1.4 — Discover `SKILL.md`, parse YAML frontmatter, expose only name+description until `invoke_skill`)
  - `analysis/why-ladder/progressive_disclosure_skills_and_induction.json`
  - `analysis/why-ladder/affordance_grounded_planning.json`
- **Verification Lab:** `labs/lab03_skills_memory_and_grounded_planning.py`

## Why Do Eagerly Loaded Instructions and Rigid Open-Loop Plans Fail on Multi-Step Tasks?

Loading every possible skill manual into the base prompt bloats context and crowds out relevant rules, while executing a fixed multi-step plan without checking live environment state breaks whenever the world shifts mid-run.

1. **Progressive Disclosure (`SKILL.md`, L4 & A1 Part 1.4):** Only compact YAML `name` and `description` metadata live in the base system prompt; full skill instructions and scripts load on demand via `invoke_skill`.
2. **SkillsBench Empirical Tradeoff (L4):** Focused skills lift average pass rate from `33.9%` to `50.5%`, and tasks with `1–3` skills improve more than tasks with `>=4` skills. Crucially, skills still **hurt on 13 of 87 tasks** by displacing a better default strategy.
3. **Automated Skill Induction (L4):** Agents extract reusable parameterized workflows or code functions from verified past trajectories (Voyager, DreamCoder, Stitch, LILO, OpenHands post-PR failure analysis updating `SKILL.md`).
4. **Plans as Revisable Affordance-Grounded Proposals (L5):** A skill is reusable across tasks, whereas a plan is a task-specific proposal that must be checked against what the environment can currently execute (affordances) and revised as observations arrive.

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
- **`[2409.07429]` (2024-09-11) Agent Workflow Memory (AWM)** — *Agent Workflow Memory* (Zora Zhiruo Wang, Jiayuan Mao, Daniel Fried): Induces reusable multi-step workflows from past successes to guide future web navigation.
- **`[2504.06821]` (2025-04-09) Agent Skill Induction (ASI)** — *Inducing Programmatic Skills for Agentic Tasks* (Zora Zhiruo Wang, Apurva Gandhi, Graham Neubig): Extracts reusable programmatic skills from verified agent trajectories.
- **`[2602.16699]` (2026-02-18) Calibrate-Then-Act** — *Calibrate-Then-Act: Cost-Aware Exploration in LLM Agents* (Wenxuan Ding, Nicholas Tomlin, Greg Durrett): Balances exploration cost against uncertainty before committing to actions.
- **`[2204.01691]` (2022-04-04) SayCan** — *Do As I Can, Not As I Say: Grounding Language in Robotic Affordances* (Michael Ahn, Anthony Brohan, Noah Brown): Multiplies language-model proposals by environment affordance probabilities so plans match what can actually run.
