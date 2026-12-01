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
