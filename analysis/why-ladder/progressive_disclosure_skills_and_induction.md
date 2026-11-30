# Progressive-Disclosure Skills, Episodic Memory, and Skill Induction

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:progressive_disclosure_skills_and_induction`
- **Kind:** `course_concept`
- **Source:** `raw-material/slides/text/lecture-04-memory-and-skills.txt`
- **SHA-256:** `045bae03eb39eaeaf6bc7ec7f51ba78ccd14b9bf4c3abfe1befdda4f33bd064b`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Agents store reusable task workflows in modular skill files (`SKILL.md`), show only short names and descriptions in the base prompt (progressive disclosure), load the full guide only when invoked, and induce new skills from verified past trajectories.
2. **Why it helps:** Hiding unused skill bodies keeps the active prompt short and focused on the current task, while reusing verified past routines avoids rediscovering multi-step procedures from scratch.
3. **Why that matters (`sample_support` limit):** Prompt space and task examples are scarce: in Lecture 4's SkillsBench data, focused skills lifted average pass rate from 33.9% to 50.5%, but piling on 4 or more skills reduced gains and hurt on 13 of 87 tasks by displacing better default habits; our local lab shows progressive disclosure cuts 20-skill prompt overhead by 89.6%.
4. **Simple picture:** A mechanic keeps a clean wall index of repair manuals and pulls down only the brake manual when fixing brakes, instead of taping twenty full manuals onto the windshield.
5. **Disproof test:** If dumping every available manual into the base prompt never degraded task success or raised token cost, or if induced skills never hurt on any task family, progressive disclosure and skill auditing would be unnecessary.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `menu`, `guide`, `clutter`, `focus`, `habit`
- **Question & purpose:** Why does giving a helper twenty detailed how-to guides at once often make it perform worse than giving it a short menu?
- **Plain answer:** Stuffing twenty full guides into view creates clutter that crowds out the helper's focus and overrides good habits. Show a short menu of titles first, then open one full guide only when the job matches it.
- **Answer-changing condition:** A guide only helps when it matches the job closely; a vague or mismatched guide can push the helper off a working path.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** A cook consulting a table of contents and opening one recipe page rather than spreading fifteen open cookbooks across the cutting board.
- **What the analogy does NOT preserve:** A human cook knows when to ignore a bad recipe halfway through, whereas a language model conditioned on loaded skill text can rigidly follow an outdated rule even when the repo contradicts it.
- **Unfamiliar transfer puzzle:** A support team auto-injects all 30 company troubleshooting playbooks into every ticket prompt. Ticket resolution drops and costs jump. How should they restructure the playbooks?
- **Same mechanism:** Both hit sample_support and prompt clutter: progressive disclosure exposes compact triggers first and loads full instructions on demand, paired with evaluation to prune harmful playbooks.

### Transfer Rubric

- **Strong:** Replaces eager injection with a compact name+description index loaded on demand, keeps skills focused (1-3 per task), and audits pass rates to remove playbooks that hurt default behavior.
- **Partial:** Suggests shortening the playbooks or retrieving fewer, without mentioning on-demand loading or measuring whether individual playbooks hurt.
- **Misconception:** Assumes more instructions in context always produce strictly higher task accuracy.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Progressive Disclosure (`SKILL.md`)** | Exposing only YAML name/description metadata in the system prompt and loading the full skill instructions via `invoke_skill` when needed. |
| **Skill Induction (Voyager / Stitch / LILO)** | Automatically extracting reusable parameterized routines or functions from verified past trajectories. |

### Evidence Boundaries

- **Boundaries:** SkillsBench results come from its 87-task suite; whether a specific self-induced skill helps depends on verifier quality and task repetition.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - L4 slides (lecture-04-memory-and-skills.txt): SkillsBench raises avg pass rate 33.9% -> 50.5%; tasks with 1-3 skills gain more than >=4 skills; skills hurt on 13/87 tasks.
  - A1 ASSIGNMENT.md Part 1.4: Discover SKILL.md per directory, parse YAML frontmatter, expose name+description only until invoke_skill is called.
