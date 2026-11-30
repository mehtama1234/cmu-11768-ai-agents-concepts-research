# Affordance-Grounded Planning vs. Unchecked Multi-Step Plans

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:affordance_grounded_planning`
- **Kind:** `course_concept`
- **Source:** `raw-material/slides/text/lecture-05-planning.txt`
- **SHA-256:** `89b7141162de3d1d5a33895655c96ad99209f9fae387eea5f93a288459db036f`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Agents treat a plan as a revisable task-specific proposal grounded in what the environment can actually execute right now (affordances), inspecting and revising subgoals as feedback arrives rather than blindly running an open-loop script.
2. **Why it helps:** Checking whether each subgoal is currently executable prevents the agent from hallucinating actions on missing objects or stale state, and lets users or critics revise the plan before irreversible steps run.
3. **Why that matters (`feedback_or_delay` limit):** Long-horizon plans fail when early assumptions drift from world state; grounding subgoals in environment affordances closes the gap between text plans and physical or software reality.
4. **Simple picture:** A hiker checks the trail sign at each fork and reroutes if a bridge is washed out, instead of walking blindfolded from a route sketched at home.
5. **Disproof test:** If open-loop plans written before observing environment state succeeded at the same rate as affordance-grounded, revisable plans on long multi-step tasks, replanning and affordance checks would add pure overhead.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `plan`, `check`, `world`, `step`, `revise`
- **Question & purpose:** Why does a neat ten-step plan written before starting often fall apart by step three?
- **Plain answer:** A plan written upfront is only a guess about what the world will look like later. If step two changes the world in an unexpected way, step three can become impossible. Check what is actually possible at each step and revise the plan as you go.
- **Answer-changing condition:** If the task is completely fixed and predictable from start to finish, a single upfront plan works without mid-course checks.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Grocery shopping with a flexible dinner plan that swaps ingredients when the store is out of fresh basil.
- **What the analogy does NOT preserve:** In a store you can see the whole aisle at once, whereas an agent often observes only narrow tool outputs and may need explicit probes to discover what actions are currently feasible.
- **Unfamiliar transfer puzzle:** A deployment agent writes a 12-step database migration plan at turn 1 and executes all 12 steps without checking intermediate exit states. Step 4 silently skips a table lock, corrupting step 7. What design change fixes this?
- **Same mechanism:** Both hit feedback_or_delay: treating a plan as an unverified script ignores environment affordances and intermediate state checks.

### Transfer Rubric

- **Strong:** Treats the plan as a revisable proposal, adds precondition/affordance verification after each subgoal, and pauses for replanning or human approval before high-impact steps.
- **Partial:** Suggests adding logging or retrying step 7 without checking preconditions after step 4.
- **Misconception:** Believes asking a bigger model for a more detailed upfront plan eliminates the need for runtime replanning.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Affordance Grounding (SayCan-style)** | Scoring or filtering proposed language subgoals by the probability that the environment can actually execute them in the current state. |
| **Plan Mode / Revisable Proposal** | Separating read-only planning and approval from execution so humans or critics can inspect dependencies before mutations. |

### Evidence Boundaries

- **Boundaries:** Over-planning on trivial 1-step tasks wastes latency and tokens; planning pays off when task horizon and irreversible action cost are high.
- **Verification script:** `none`
- **Source spans:**
  - L5 slides (lecture-05-planning.txt): 'A plan is for this task (versus a skill)... A plan is a proposal, not a guarantee. It can be inspected and revised.'
  - L5 recording/slides: Affordance value functions grounding LLM subtask proposals against environment feasibility.
