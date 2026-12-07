# cmu-11768-ai-agents-concepts-research — Collection: analysis

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-07`) | Files: 19

## Source: `analysis/why-ladder/INDEX.md`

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
| Token-In Token-Out (TITO) and Sequence-Extension Trajectory Stitching | [tito_and_sequence_extension.md](tito_and_sequence_extension.md) | `boundary_constraint` | `raw-material/slides/text/lecture-12-rl-systems.txt` | `draf

## Source: `analysis/why-ladder/affordance_grounded_planning.md`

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

## Source: `analysis/why-ladder/agent_frameworks_and_interface_shift.md`

# Agent Frameworks, Workflows vs. Open Loops, and Post-IDE Interfaces

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:agent_frameworks_and_interface_shift`
- **Kind:** `course_concept`
- **Source:** `raw-material/slides/text/lecture-15-orchestration-and-monitoring.txt`
- **SHA-256:** `b0ef23c0391e6e231c036b5d8bac8def56db7d887a83364735c66b21dce1cee5`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Modern agent frameworks separate deterministic workflow graphs (fixed routing, retries, approvals) from open-ended event-stream agent loops (OpenHands), and shift human interaction from line-by-line IDE editing to asynchronous CLI, Slack, and GitHub PR review interfaces.
2. **Why it helps:** Using rigid workflow graphs where steps are predictable cuts variance and cost, while reserving open-ended loops for ambiguous debugging—and moving the interface to diffs, traces, and async tasks matches how humans actually supervise autonomous runs.
3. **Why that matters (`information` limit):** Mismatching structure to task uncertainty either over-constrains open-ended work or burns tokens letting an unconstrained loop reinvent a fixed pipeline; similarly, IDE-centric UIs obscure multi-agent trajectories that need trace-level observability.
4. **Simple picture:** Using a railway track for daily commuter trains (workflow) and an off-road truck for mountain rescue (open agent), with a dispatch board showing live positions instead of staring over one driver's shoulder.
5. **Disproof test:** If unconstrained open-ended agent loops beat deterministic workflows on fixed structured pipelines in cost and reliability, or if humans editing zero lines of code still needed full IDE debuggers over trace/diff dashboards, the framework split would not hold.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `track`, `free`, `path`, `watch`, `log`
- **Question & purpose:** When should you wire steps into a fixed flowchart versus letting an agent decide its own next move?
- **Plain answer:** When the path is known ahead of time, put the steps on a fixed track so nothing wanders off course. Give the helper free choice only where the right path depends on surprises found along the way. Either way, watch the full log of actions so you can spot where things went wrong.
- **Answer-changing condition:** As models get more capable, tasks that once required hand-wired tracks gradually move into simpler free loops—until strict compliance requires a hard track again.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** A hospital uses a strict checklist for surgical instrument counts (fixed track) while letting the surgeon choose how to handle an unexpected finding (free loop).
- **What the analogy does NOT preserve:** In software, you can replay an agent's exact event stream and diff before merging, whereas physical actions cannot be rolled back from a trace log.
- **Unfamiliar transfer puzzle:** A team builds a 5-agent autonomous chat loop just to extract invoice totals from PDFs and post them to Slack. It costs 20x too much and occasionally loops forever. How should they redesign it?
- **Same mechanism:** Both hit the information/structure tradeoff: a predictable pipeline belongs in a deterministic workflow graph with bounded retries, not an unconstrained multi-agent loop.

### Transfer Rubric

- **Strong:** Replaces the open multi-agent loop with a deterministic workflow (OCR/extract -> schema validate -> Slack post) plus trace logging, reserving open agent loops only for exception handling.
- **Partial:** Suggests capping max turns on the multi-agent loop without questioning whether an open loop is needed at all.
- **Misconception:** Assumes adding more autonomous agents always makes a workflow smarter.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Workflow Graph vs. Open Agent Loop** | Fixed state-machine orchestration (e.g., LangGraph workflows) versus model-driven event-stream loops (e.g., OpenHands). |
| **Trajectory Observability** | Structured capture of prompts, tool calls, diffs, and latencies (e.g., Laminar, MLflow) for debugging and auditing. |

### Evidence Boundaries

- **Boundaries:** The boundary between workflows and open agents shifts rapidly with model capability and compliance requirements.
- **Verification script:** `none`
- **Source 

## Source: `analysis/why-ladder/async_grpo_stragglers_and_prefix_trees.md`

# Async Producer-Consumer RL, Straggler Rollouts, and Prefix Trees

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:async_grpo_stragglers_and_prefix_trees`
- **Kind:** `course_concept`
- **Source:** `raw-material/slides/text/lecture-12-rl-systems.txt`
- **SHA-256:** `5e34e9b7aca64dbc1696e2f0c940ee61a258fcf4602b77096cdb6004958bf4fc`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Instead of pausing all GPUs at a synchronous barrier until the single longest agent rollout finishes, async RL overlaps rollout generation with weight updates (bounded by staleness checks and importance weighting) and packs shared multi-turn rollout prefixes into prefix trees.
2. **Why it helps:** Overlapping generation and updates eliminates GPU idle time caused by heavy-tailed straggler episodes, while prefix trees compute shared prompt stems once across a whole group of rollouts.
3. **Why that matters (`waiting_or_movement` limit):** Agent rollouts have extreme length variance (quick failures vs. 50-turn debugging loops): our local lab shows synchronous barriers leave GPUs busy only 29.0% of the time under stragglers vs. 92.4% with async overlap, and Lecture 12 cites up to 9.43x rollout compression via prefix trees (`AReaL-DTA` / `ZoRRo`).
4. **Simple picture:** A restaurant kitchen sends finished plates to tables as soon as each order is ready instead of holding seven salads under a heat lamp while waiting for one slow well-done steak.
5. **Disproof test:** If all agent rollouts finished in identical wall-clock time, or if stale off-policy rollouts without importance weighting never degraded training stability, async overlap and staleness corrections would be unnecessary.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `wait`, `slow`, `idle`, `stale`, `adjust`
- **Question & purpose:** Why do expensive training computers sit mostly idle during agent practice, and what breaks when you stop making them wait?
- **Plain answer:** Some agent tasks finish in two seconds while one slow task takes twenty. Making every worker wait for the slowest run leaves most computers idle. Running updates without waiting keeps machines busy, but older runs turn stale and need a weight adjust so learning stays steady.
- **Answer-changing condition:** If runs grow too stale before they are used—or if you skip the staleness adjustment—the updates push the model in the wrong direction and training collapses.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** An assembly line with a small buffer between stations so a brief jam at one station does not freeze the entire factory, while expired parts are discarded.
- **What the analogy does NOT preserve:** Factory parts do not change their own probability distribution when the machine updates, whereas in RL a stale rollout was sampled from an older policy and biases the gradient unless importance-weighted or dropped.
- **Unfamiliar transfer puzzle:** A lab switches from synchronous to asynchronous RL to fix 30% GPU utilization. Utilization hits 90%, but reward collapses after 100 steps with max staleness set to 16 and importance weighting off. What two levers fix it?
- **Same mechanism:** Both trade waiting_or_movement against off-policy drift: async removes barrier idle time, but requires bounded staleness and importance-weighting correction.

### Transfer Rubric

- **Strong:** Recommends tightening the max staleness bound (e.g., <=4 steps) and enabling off-policy importance weighting (or clipping) to correct for policy lag between sampler and trainer.
- **Partial:** Suggests reverting to synchronous training or lowering the learning rate without addressing staleness bounds and importance weighting.
- **Misconception:** Assumes all completed rollouts are equally valid for policy gradient updates regardless of which checkpoint generated them.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Asynchronous Producer-Consumer GRPO** | Decoupling rollout workers from the trainer loop so GPUs stay utilized despite heavy-tailed straggler episodes. |
| **Prefix-Tree Packing (AReaL-DTA / ZoRRo)** | Merging shared prefixes across a group of multi-turn rollouts into a tree so redundant context attention is computed once. |

### Evidence Boundaries

- **Boundaries:** The local lab models synthetic heavy-tailed rollout duratio

## Source: `analysis/why-ladder/coding_localize_edit_verify_loop.md`

# Coding Agents: Localize, Reproduce, Edit, and Test-Verify

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:coding_localize_edit_verify_loop`
- **Kind:** `course_concept`
- **Source:** `raw-material/slides/text/lecture-06-coding-agents.txt`
- **SHA-256:** `8be848e18aa5cfb82d8cbd0e5281767e08e42eaf0b2c475d3774bc8b7ab70732`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Coding agents split bug fixing into four explicit phases—localize the faulty code, reproduce the failure with a test, apply targeted edits (diffs rather than whole-file rewrites), and run the test suite to verify—looping whenever verification fails.
2. **Why it helps:** Reproducing the bug first proves the agent found the real cause instead of guessing, targeted diffs avoid accidentally deleting untouched code, and executable tests give objective pass/fail feedback.
3. **Why that matters (`feedback_or_delay` limit):** Software repositories are too large for one-shot guessing; executable test verification turns an open-ended code edit into a tightly grounded feedback loop.
4. **Simple picture:** A plumber turns the tap to watch the pipe drip, tightens just the loose joint instead of replacing the whole wall, and turns the tap back on to confirm the drip stopped.
5. **Disproof test:** If one-shot whole-file rewrites without running tests resolved the same fraction of multi-file repository bugs without introducing regressions, localization and test-verified iteration would not be needed.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `find`, `test`, `small`, `edit`, `check`
- **Question & purpose:** Why do coding helpers break working features when they jump straight to rewriting a whole file?
- **Plain answer:** Rewriting a whole file invites typos in untouched code and guesses at the bug. First find the exact line and make a test fail on purpose. Then make a small targeted edit and check that every test passes.
- **Answer-changing condition:** If the test suite does not cover the broken behavior—or if the helper edits the test to make it pass—the check gives a false green light.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Editing a single wrong date in a contract with tracked changes rather than retyping all forty pages from memory.
- **What the analogy does NOT preserve:** A contract typo affects one sentence locally, whereas a one-line code change (like treating `0` as falsy instead of `None`) can silently alter callers across twenty files.
- **Unfamiliar transfer puzzle:** A coding agent fixes a bug where `retries=0` defaulted to `3` by changing the unit test to expect `3`. All tests pass. Why did the loop fail?
- **Same mechanism:** The verify step only closes feedback_or_delay if tests are held fixed as an independent check rather than mutated to match buggy code.

### Transfer Rubric

- **Strong:** Identifies test tampering (reward hacking the verifier), insists on holding evaluation tests immutable, and fixes the falsy-zero condition in the implementation instead.
- **Partial:** Notices the agent edited the test but does not explain why immutable verification is required for the loop to stay grounded.
- **Misconception:** Treats any green test suite run as proof the software bug is solved.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Localize-Reproduce-Edit-Verify Loop** | The four-stage coding agent workflow anchored by executable repository tests. |
| **Search-Replace Diff vs. Full Rewrite** | Compact targeted patch formats that avoid repeating unchanged code at the cost of requiring unambiguous match context. |

### Evidence Boundaries

- **Boundaries:** Test-verified loops are bounded by test-suite coverage; passing existing tests never proves absence of untested edge-case regressions.
- **Verification script:** `none`
- **Source spans:**
  - L6 slides (lecture-06-coding-agents.txt): Running example fixing falsy `retries=0` ('Now repair the condition, not the test'), diff vs. rewrite tradeoffs, and SWE-Gym / R2E-Gym.
  - A1 ASSIGNMENT.md: CodeAgent fixes buggy chess_app and SWE-bench django__django-15368 with FAIL_TO_PASS checks.

## Source: `analysis/why-ladder/computer_use_gui_grounding.md`

# Computer Use Agents: Visual Grounding vs. Structured UI State

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:computer_use_gui_grounding`
- **Kind:** `course_concept`
- **Source:** `raw-material/slides/text/lecture-07-computer-use-agents.txt`
- **SHA-256:** `3d755a216dcad5d995fd9d72378b873e776318190e7e9a4f24db70356737dc96`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Computer-use agents perceive live screens via pixels, accessibility trees, or DOM structures and act through low-level mouse/keyboard coordinates or semantic UI selectors inside sandboxed desktops.
2. **Why it helps:** Combining visual screenshots with structured accessibility or DOM trees resolves elements that lack text labels while keeping exact click coordinates tied to what is actually rendered on screen.
3. **Why that matters (`information` limit):** Real desktop and web apps rarely expose clean APIs; the core bottleneck is missing or ambiguous state information between what the user sees and what the agent clicks.
4. **Simple picture:** Trying to help a friend fix settings over the phone: reading a messy menu list alone misses icons, while seeing a blurry photo alone hides which button is disabled—having both makes every click clear.
5. **Disproof test:** If pixel-only clicking achieved 100% coordinate precision across screen resolutions and dynamic popups without accessibility metadata, hybrid grounding would offer no gain.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `screen`, `button`, `place`, `blind`, `click`
- **Question & purpose:** Why can an assistant that writes great code still miss a simple button on a web page?
- **Plain answer:** Code has clean text names, while a live screen mixes unlabeled icons, popups, and shifting layouts. If the helper guesses a button's place from text alone, it clicks blind. Pairing the picture of the screen with the page's hidden structure shows both where the button sits and whether it works.
- **Answer-changing condition:** When a clean API or command-line tool already exists for the app, clicking pixels is slower and more fragile than calling the API directly.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Navigating an unfamiliar TV remote in the dark versus turning on a lamp while reading the button legend.
- **What the analogy does NOT preserve:** A physical remote never rearranges its buttons mid-press, whereas dynamic web pages shift coordinates as banners load, causing delayed clicks to hit the wrong target.
- **Unfamiliar transfer puzzle:** A browser agent automates expense approvals by clicking hardcoded `(x, y)` coordinates from a 1080p screenshot. When a cookie banner appears, it clicks 'Approve All' instead of 'Close'. What caused this?
- **Same mechanism:** Both hit the information limit: raw coordinates without semantic element grounding or post-render verification break whenever layout state shifts.

### Transfer Rubric

- **Strong:** Identifies brittle coordinate grounding under layout shift, recommends binding actions to semantic DOM/accessibility elements (or APIs) plus pre-action verification for high-stakes clicks.
- **Partial:** Suggests dismissing cookie banners first without fixing the underlying coordinate fragility.
- **Misconception:** Assumes higher-resolution screenshots alone prevent misclicks on dynamic pages.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Computer Use Agent (CUA)** | An agent operating arbitrary software through GUI observations (screenshots/accessibility trees) and mouse/keyboard actions. |
| **GUI Grounding** | Mapping a natural-language intent ('click Submit') to the exact active screen coordinates or UI element handle. |

### Evidence Boundaries

- **Boundaries:** Accessibility trees are incomplete on canvas-rendered apps and games, where visual grounding remains mandatory.
- **Verification script:** `none`
- **Source spans:**
  - L7 slides (lecture-07-computer-use-agents.txt, JY Koh, 94 pages): Observe-Reason-Act loop for CUAs, pixel vs. accessibility/DOM observations, grounding failure modes.

## Source: `analysis/why-ladder/deep_research_retrieval_synthesis.md`

# Deep Research Agents: Iterative Search, Embeddings, and Grounded Synthesis

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:deep_research_retrieval_synthesis`
- **Kind:** `course_concept`
- **Source:** `raw-material/slides/text/lecture-10-deep-research-agents.txt`
- **SHA-256:** `bc8314a82932835bfa40ddb5f7b3112edac0d3692ed70d06028a4ab865f3c00a`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Deep research agents replace single-shot retrieval with multi-hop search loops over web APIs and domain-specific vector stores, issuing follow-up queries, checking source contradictions, and tying claims to retrieved passages.
2. **Why it helps:** Complex questions rarely live in one document; iterative query refinement fetches missing evidence revealed by earlier reads instead of forcing the model to guess from stale pretraining weights.
3. **Why that matters (`information` limit):** A model cannot synthesize facts it never retrieved; multi-step search expands the agent's evidence window to match the true information needed for an answer.
4. **Simple picture:** An investigative reporter reads one public filing, spots a subsidiary name she did not know existed, searches that new name, and footnotes every claim to the exact page she inspected.
5. **Disproof test:** If a single static search query retrieved all necessary evidence for multi-hop technical questions with zero hallucinated citations, iterative research loops would be redundant.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `clues`, `search`, `follow`, `sources`, `proof`
- **Question & purpose:** Why does a single web search fail on hard research questions even when the answer is publicly online?
- **Plain answer:** On a hard question, you do not know the right search words until you read the first set of clues. A single search stops too early and forces guessing. Following new clues across several rounds gathers the sources needed to back every claim with proof.
- **Answer-changing condition:** If the underlying index is outdated, noisy, or biased, extra search rounds just collect more low-quality pages unless the agent filters sources.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Tracing a family tree at a library where each census record reveals a new town name you have to look up next.
- **What the analogy does NOT preserve:** Library records are curated primary archives, whereas live web search mixes primary papers with SEO spam and AI-generated summaries that can echo each other's mistakes.
- **Unfamiliar transfer puzzle:** A financial research assistant embeds 10,000 SEC filings, runs one top-5 vector search per user question, and writes a 5-page memo. Analysts find it misses footnote debt tucked in a separate exhibit. Why?
- **Same mechanism:** Both hit the information limit: single-shot top-k retrieval cannot follow cross-references discovered inside the first retrieved document.

### Transfer Rubric

- **Strong:** Diagnoses the single-shot retrieval limit, proposes multi-hop query expansion to follow exhibit references, and requires citation grounding to exact filing sections.
- **Partial:** Suggests raising top-k from 5 to 20 without adding iterative follow-up queries for cross-referenced exhibits.
- **Misconception:** Assumes a bigger embedding model alone solves multi-hop cross-document lookup.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Multi-Hop Deep Research Loop** | Iteratively searching, reading, identifying information gaps, and issuing refined follow-up queries before synthesizing a cited report. |
| **Dense Embedding / Vector Store** | Encoding documents offline into numeric vectors so semantic queries can retrieve relevant passages quickly. |

### Evidence Boundaries

- **Boundaries:** Multi-hop search increases latency and token cost and still fails if the corpus lacks the ground-truth document or contains poisoned sources.
- **Verification script:** `none`
- **Source spans:**
  - L10 slides (lecture-10-deep-research-agents.txt, Akari Asai, 124 pages): Deep research agent loops, domain-specific data stores, embedding foundations, and citation-grounded synthesis.

## Source: `analysis/why-ladder/harness_vs_weights_loop.md`

# Harness First, Weights Second: The Agent Loop Tradeoff

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:harness_vs_weights_loop`
- **Kind:** `course_concept`
- **Source:** `raw-material/slides/text/lecture-01-agents.txt`
- **SHA-256:** `724ad7ef0fdd634309736a8731c1ff42777674ce55e679971aae2f6ad7f42dfc`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Instead of waiting to retrain a language model for every failure, builders wrap the model in an iterative observe-think-act loop (harness) that checks outputs, retries failed calls, and manages state, then absorb stable fixes into training later.
2. **Why it helps:** External loop checks intercept bad actions right after they happen and feed real environment errors back into the next turn, letting a fixed model recover without updating a single weight.
3. **Why that matters (`feedback_or_delay` limit):** It shortens the feedback loop from weeks of GPU retraining to minutes of code edits, while revealing which recurring errors justify permanent weight updates.
4. **Simple picture:** A kitchen adds a printed checklist and timer beside a new cook today so dishes stop burning, then trains the cook over months until the checklist is no longer needed.
5. **Disproof test:** If retraining a model from scratch were cheaper and faster than editing loop code, or if wrapping a model in error-checking loops never raised task completion on unseen bugs, harness-first iteration would lose its advantage.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `loop`, `guardrails`, `mistakes`, `habits`, `workbench`
- **Question & purpose:** When a software helper keeps making the same mistake, should you rewrite the helper's habits or put guardrails around its workbench first?
- **Plain answer:** Put guardrails on the workbench first so the loop catches mistakes right away. Changing deep habits takes time and money you rarely have on day one. Once you see which mistakes repeat every week, train those fixes into the helper's habits.
- **Answer-changing condition:** If the helper cannot follow even simple workbench rules, no outer guardrail can save it until its core habits are trained.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Adding a spell-checker and pre-flight checklist to a print shop before sending staff back to typography school.
- **What the analogy does NOT preserve:** Human staff learn passively from seeing checklist warnings over time, whereas a frozen language model resets every session and repeats the same mistake forever unless weights or saved rules change.
- **Unfamiliar transfer puzzle:** A warehouse robot arm often drops wet boxes. Engineers can either spend two months retraining its vision policy or add a gripper slip sensor and retry loop this afternoon. Which comes first and when should they still retrain?
- **Same mechanism:** Both face feedback_or_delay: an outer loop fixes failures immediately with cheap feedback, while retraining is reserved for persistent errors that outer retries cannot cheaply absorb.

### Transfer Rubric

- **Strong:** Starts with the slip-sensor retry loop for immediate recovery, logs failure traces, and schedules policy retraining once recurring slip patterns justify the training cost.
- **Partial:** Picks the retry loop for speed but never explains when or why permanent retraining becomes necessary.
- **Misconception:** Assumes outer guardrails are a permanent substitute for improving the underlying model.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Agent Harness / ReAct Loop** | The outer program loop that sends observations to the model, runs its requested actions, and feeds tool results back. |
| **Harness-to-Weights Migration** | Solving an agent failure in surrounding code first, then folding that capability into model fine-tuning or RL once data and compute allow. |

### Evidence Boundaries

- **Boundaries:** Lecture 1 frames harness-first as an empirical engineering pattern, not a universal law; tasks requiring deep new reasoning still hit a ceiling without training.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - L1 slides (pages 1-39): Defines agents as observe-reason-act loops and contrasts building capabilities via LLM training vs. harness engineering.
  - A1 ASSIGNMENT.md Part 1.1-1.2: Stude
