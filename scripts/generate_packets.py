#!/usr/bin/env python3
"""Generate all 18 source-pinned CMU 11-768 Why-Ladder + MML concept packets."""
from __future__ import annotations

import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "analysis" / "why-ladder"


def sha256_file(rel_path: str) -> str:
    return hashlib.sha256((ROOT / rel_path).read_bytes()).hexdigest()


def make_packet(
    slug: str,
    title: str,
    theme: str,
    sessions: list[str],
    source_rel: str,
    why_ladder: dict,
    mml: dict,
) -> dict:
    return {
        "id": f"course_concept:{slug}",
        "title": title,
        "kind": "course_concept",
        "theme": theme,
        "sessions": sessions,
        "provenance": {
            "source": source_rel,
            "sha256": sha256_file(source_rel),
            "inspection_scope": "selected_sections_read",
        },
        "review_status": "draft_awaiting_meaning_review",
        "claims_allowed": False,
        "why_ladder": why_ladder,
        "mml": mml,
    }


PACKETS = [
    # THEME 1: Harness Engineering & Core Primitives
    (
        "harness_vs_weights_loop",
        "Harness First, Weights Second: The Agent Loop Tradeoff",
        "Harness Engineering & Core Primitives",
        ["L1", "A1"],
        "raw-material/slides/text/lecture-01-agents.txt",
        {
            "what_changed": "Instead of waiting to retrain a language model for every failure, builders wrap the model in an iterative observe-think-act loop (harness) that checks outputs, retries failed calls, and manages state, then absorb stable fixes into training later.",
            "why_it_helps": "External loop checks intercept bad actions right after they happen and feed real environment errors back into the next turn, letting a fixed model recover without updating a single weight.",
            "why_that_matters": "It shortens the feedback loop from weeks of GPU retraining to minutes of code edits, while revealing which recurring errors justify permanent weight updates.",
            "fundamental_limit": "feedback_or_delay",
            "simple_picture": "A kitchen adds a printed checklist and timer beside a new cook today so dishes stop burning, then trains the cook over months until the checklist is no longer needed.",
            "disproof_test": "If retraining a model from scratch were cheaper and faster than editing loop code, or if wrapping a model in error-checking loops never raised task completion on unseen bugs, harness-first iteration would lose its advantage.",
        },
        {
            "question_and_purpose": "When a software helper keeps making the same mistake, should you rewrite the helper's habits or put guardrails around its workbench first?",
            "everyday_words": ["loop", "guardrails", "mistakes", "habits", "workbench"],
            "layer_1_plain_answer": "Put guardrails on the workbench first so the loop catches mistakes right away. Changing deep habits takes time and money you rarely have on day one. Once you see which mistakes repeat every week, train those fixes into the helper's habits.",
            "answer_changing_condition": "If the helper cannot follow even simple workbench rules, no outer guardrail can save it until its core habits are trained.",
            "familiar_situation": "Adding a spell-checker and pre-flight checklist to a print shop before sending staff back to typography school.",
            "what_analogy_does_not_preserve": "Human staff learn passively from seeing checklist warnings over time, whereas a frozen language model resets every session and repeats the same mistake forever unless weights or saved rules change.",
            "transfer": {
                "unfamiliar_puzzle": "A warehouse robot arm often drops wet boxes. Engineers can either spend two months retraining its vision policy or add a gripper slip sensor and retry loop this afternoon. Which comes first and when should they still retrain?",
                "same_mechanism_note": "Both face feedback_or_delay: an outer loop fixes failures immediately with cheap feedback, while retraining is reserved for persistent errors that outer retries cannot cheaply absorb.",
            },
            "rubric": {
                "strong": "Starts with the slip-sensor retry loop for immediate recovery, logs failure traces, and schedules policy retraining once recurring slip patterns justify the training cost.",
                "partial": "Picks the retry loop for speed but never explains when or why permanent retraining becomes necessary.",
                "misconception": "Assumes outer guardrails are a permanent substitute for improving the underlying model.",
            },
            "precise_terms": [
                {"term": "Agent Harness / ReAct Loop", "plain_meaning": "The outer program loop that sends observations to the model, runs its requested actions, and feeds tool results back."},
                {"term": "Harness-to-Weights Migration", "plain_meaning": "Solving an agent failure in surrounding code first, then folding that capability into model fine-tuning or RL once data and compute allow."},
            ],
            "evidence": {
                "source_spans": [
                    "L1 slides (pages 1-39): Defines agents as observe-reason-act loops and contrasts building capabilities via LLM training vs. harness engineering.",
                    "A1 ASSIGNMENT.md Part 1.1-1.2: Students implement domain-agnostic Agent.build_prompt and Agent.run ReAct loop with step_limit and finished flag.",
                ],
                "evidence_boundaries": "Lecture 1 frames harness-first as an empirical engineering pattern, not a universal law; tasks requiring deep new reasoning still hit a ceiling without training.",
                "verification_script": "experiments/run_all.py",
            },
        },
    ),
    (
        "tool_protocols_and_constrained_decoding",
        "Tool Protocols, Grammar Masks, and Code as a Meta-Tool",
        "Harness Engineering & Core Primitives",
        ["L2", "A1"],
        "raw-material/slides/text/lecture-02-tool-use.txt",
        {
            "what_changed": "Agents expose typed tool schemas, enforce valid JSON/grammar structure at token sampling time via pushdown-automaton (PDA) masks, return malformed calls as recoverable observations, and compose multi-step calls inside executable code.",
            "why_it_helps": "Grammar masks block syntax-breaking tokens before they are sampled, while turning bad tool calls into text observations lets the model self-correct instead of crashing the run.",
            "why_that_matters": "It enforces the hard syntactic boundary between free-form text and typed external systems, while cutting multi-turn round-trips when code composes several tool calls at once.",
            "fundamental_limit": "boundary_constraint",
            "simple_picture": "A bank teller window with a slot shaped only for valid deposit slips: a crumpled napkin cannot enter, and if a line is blank the clerk hands it back with a sticky note instead of closing the bank.",
            "disproof_test": "If unconstrained free-text tool calls parsed with zero errors and never triggered wrong arguments, or if constrained decoding guaranteed factual correctness and safe permissions, grammar masking would be unnecessary or sufficient on its own.",
        },
        {
            "question_and_purpose": "How do you let a text writer press real buttons on a computer without crashing the machine on a missing bracket?",
            "everyday_words": ["slot", "format", "buttons", "error", "retry"],
            "layer_1_plain_answer": "Shape the output slot so only valid button commands fit through it. When a command still fails, hand the error message back so the writer can retry. Just remember that a neat format never proves the button choice is wise.",
            "answer_changing_condition": "Format locks stop broken brackets, but they cannot stop a valid command from deleting the wrong file or using a false number.",
            "familiar_situation": "An online tax form that refuses letters in a phone-number box and highlights missing fields instead of deleting your whole return.",
            "what_analogy_does_not_preserve": "A web form checks whole fields after you type them, whereas token-level grammar masking checks every partial word piece mid-generation because one token can span multiple syntax symbols.",
            "transfer": {
                "unfamiliar_puzzle": "A team adds strict JSON schema locking to its database assistant so queries never fail to parse, then removes human approval on DELETE calls. Why is the system still unsafe?",
                "same_mechanism_note": "Both hit boundary_constraint: syntactic validity constrains form only, not truth, permissions, or task intent.",
            },
            "rubric": {
                "strong": "Explains that schema locking guarantees valid syntax only, not safe intent or permissions, so destructive actions still require separate authorization and sandboxing.",
                "partial": "Notes that DELETE is risky but conflates valid JSON with validated business logic.",
                "misconception": "Believes strict schema enforcement eliminates the need for permission checks.",
            },
            "precise_terms": [
                {"term": "Constrained Decoding (PDA Masking)", "plain_meaning": "Masking out invalid next tokens using a pushdown automaton stack so generated tool calls always match a grammar."},
                {"term": "Programmatic Tool Calling (CodeAct)", "plain_meaning": "Letting the agent write short code scripts that invoke and compose multiple tools inside one sandboxed turn."},
            ],
            "evidence": {
                "source_spans": [
                    "L2 slides (lecture-02-tool-use.txt): Explains PDA stack tracking across token boundaries and explicitly states 'Constraints ensure form—not truth, permissions, tool choice, or task success.'",
                    "A1 ASSIGNMENT.md Part 1.3 & 3: Parallel tool calls with recoverable JSON/unknown-tool observations and sandboxed run_python ChessAgent.",
                ],
                "evidence_boundaries": "Grammar masks guarantee syntax compliance only and add CPU-side stack maintenance overhead that must be cached and overlapped with GPU inference.",
                "verification_script": "experiments/run_all.py",
            },
        },
    ),
    (
        "kv_cache_prefix_and_context_compaction",
        "Quadratic Context Growth, KV-Cache Prefix Stability, and Compaction",
        "Harness Engineering & Core Primitives",
        ["L3", "A1"],
        "raw-material/slides/text/lecture-03-long-context.txt",
        {
            "what_changed": "Long-running agents keep their early prompt prefix byte-identical across turns so the inference engine reuses cached attention states, and summarize old middle turns once context crosses a token threshold while pinning standing rules verbatim.",
            "why_it_helps": "Reusing an unchanged prefix avoids recomputing attention over every past turn on every step, and summarizing old tool logs bounds prompt length so later turns do not drown in quadratic token bills.",
            "why_that_matters": "In a 30-turn loop, linear history growth creates quadratic total input tokens; our local lab shows breaking prefix stability costs 238.5k billable tokens vs. 36.1k with stable caching (84.9% reduction) and 38.7k with 6k-token compaction.",
            "fundamental_limit": "waiting_or_movement",
            "simple_picture": "Reading a book by photocopying every previous chapter onto the desk before reading each new page—unless you keep a bookmark on the desk (cache) and replace finished chapters with a short index card (compaction) without erasing the house rules.",
            "disproof_test": "If mutating the top of a prompt mid-run incurred zero latency or token-cost penalty, or if lossy summarization never dropped standing user constraints, prefix stability and rule pinning would not matter.",
        },
        {
            "question_and_purpose": "Why does a thirty-step helper suddenly get slow and expensive, and why can summarizing its notes make it forget a clear safety rule?",
            "everyday_words": ["notes", "reuse", "summary", "rules", "cost"],
            "layer_1_plain_answer": "Every new step rereads all older notes, so total reading work grows fast. Keeping early notes unchanged lets the system reuse prior work and cut cost sharply. When you shrink old notes into a summary, pin strict rules outside the summary so they never vanish.",
            "answer_changing_condition": "If you edit a single line at the top of the notes every turn, reuse breaks and you pay full reading cost all over again.",
            "familiar_situation": "A shift handoff at a clinic where nurses keep the patient's allergy wristband fixed on the chart while condensing yesterday's hourly logs onto one sheet.",
            "what_analogy_does_not_preserve": "A human nurse might still remember an allergy from memory after the sheet is condensed, whereas a stateless language model has zero memory outside the current prompt window.",
            "transfer": {
                "unfamiliar_puzzle": "An engineering team inserts the current wall-clock timestamp at line 1 of its agent's system prompt on every turn and triggers auto-summarization every 10 turns. What two bugs will they see?",
                "same_mechanism_note": "Both hit waiting_or_movement and information loss: a changing line-1 timestamp invalidates prefix reuse on every turn, and unpinned compaction risks erasing standing instructions.",
            },
            "rubric": {
                "strong": "Identifies that line-1 timestamps break prefix cache reuse on every step (spiking cost/latency) and warns that repeated summaries can drop standing constraints unless pinned verbatim.",
                "partial": "Spots the timestamp cache-busting issue or the summary loss issue, but not both.",
                "misconception": "Thinks moving the timestamp by a few bytes only affects the cost of those few tokens.",
            },
            "precise_terms": [
                {"term": "KV-Cache Prefix Stability", "plain_meaning": "Keeping the leading tokens of a multi-turn prompt identical so cached key-value attention tensors are reused instead of recomputed."},
                {"term": "Context Compaction", "plain_meaning": "Replacing older middle turns with a compact working summary while keeping the system prompt, task, and latest tool step verbatim."},
            ],
            "evidence": {
                "source_spans": [
                    "L3 slides (lecture-03-long-context.txt): 'Quadratic input from linear history growth', KV-cache pricing comparisons, and production compaction designs.",
                    "L1 & A1 Part 2.1: OpenClaw inbox-deletion failure after compaction dropped a user constraint; 6,000-token compaction trigger on django__django-15368.",
                ],
                "evidence_boundaries": "The local lab models fixed per-turn token increments and a 90% cache-read discount; real provider discounts and compaction compression ratios vary by task and model.",
                "verification_script": "experiments/run_all.py",
            },
        },
    ),
    # THEME 2: Memory, Skills & Grounded Planning
    (
        "progressive_disclosure_skills_and_induction",
        "Progressive-Disclosure Skills, Episodic Memory, and Skill Induction",
        "Memory, Skills & Grounded Planning",
        ["L4", "A1"],
        "raw-material/slides/text/lecture-04-memory-and-skills.txt",
        {
            "what_changed": "Agents store reusable task workflows in modular skill files (`SKILL.md`), show only short names and descriptions in the base prompt (progressive disclosure), load the full guide only when invoked, and induce new skills from verified past trajectories.",
            "why_it_helps": "Hiding unused skill bodies keeps the active prompt short and focused on the current task, while reusing verified past routines avoids rediscovering multi-step procedures from scratch.",
            "why_that_matters": "Prompt space and task examples are scarce: in Lecture 4's SkillsBench data, focused skills lifted average pass rate from 33.9% to 50.5%, but piling on 4 or more skills reduced gains and hurt on 13 of 87 tasks by displacing better default habits; our local lab shows progressive disclosure cuts 20-skill prompt overhead by 89.6%.",
            "fundamental_limit": "sample_support",
            "simple_picture": "A mechanic keeps a clean wall index of repair manuals and pulls down only the brake manual when fixing brakes, instead of taping twenty full manuals onto the windshield.",
            "disproof_test": "If dumping every available manual into the base prompt never degraded task success or raised token cost, or if induced skills never hurt on any task family, progressive disclosure and skill auditing would be unnecessary.",
        },
        {
            "question_and_purpose": "Why does giving a helper twenty detailed how-to guides at once often make it perform worse than giving it a short menu?",
            "everyday_words": ["menu", "guide", "clutter", "focus", "habit"],
            "layer_1_plain_answer": "Stuffing twenty full guides into view creates clutter that crowds out the helper's focus and overrides good habits. Show a short menu of titles first, then open one full guide only when the job matches it.",
            "answer_changing_condition": "A guide only helps when it matches the job closely; a vague or mismatched guide can push the helper off a working path.",
            "familiar_situation": "A cook consulting a table of contents and opening one recipe page rather than spreading fifteen open cookbooks across the cutting board.",
            "what_analogy_does_not_preserve": "A human cook knows when to ignore a bad recipe halfway through, whereas a language model conditioned on loaded skill text can rigidly follow an outdated rule even when the repo contradicts it.",
            "transfer": {
                "unfamiliar_puzzle": "A support team auto-injects all 30 company troubleshooting playbooks into every ticket prompt. Ticket resolution drops and costs jump. How should they restructure the playbooks?",
                "same_mechanism_note": "Both hit sample_support and prompt clutter: progressive disclosure exposes compact triggers first and loads full instructions on demand, paired with evaluation to prune harmful playbooks.",
            },
            "rubric": {
                "strong": "Replaces eager injection with a compact name+description index loaded on demand, keeps skills focused (1-3 per task), and audits pass rates to remove playbooks that hurt default behavior.",
                "partial": "Suggests shortening the playbooks or retrieving fewer, without mentioning on-demand loading or measuring whether individual playbooks hurt.",
                "misconception": "Assumes more instructions in context always produce strictly higher task accuracy.",
            },
            "precise_terms": [
                {"term": "Progressive Disclosure (`SKILL.md`)", "plain_meaning": "Exposing only YAML name/description metadata in the system prompt and loading the full skill instructions via `invoke_skill` when needed."},
                {"term": "Skill Induction (Voyager / Stitch / LILO)", "plain_meaning": "Automatically extracting reusable parameterized routines or functions from verified past trajectories."},
            ],
            "evidence": {
                "source_spans": [
                    "L4 slides (lecture-04-memory-and-skills.txt): SkillsBench raises avg pass rate 33.9% -> 50.5%; tasks with 1-3 skills gain more than >=4 skills; skills hurt on 13/87 tasks.",
                    "A1 ASSIGNMENT.md Part 1.4: Discover SKILL.md per directory, parse YAML frontmatter, expose name+description only until invoke_skill is called.",
                ],
                "evidence_boundaries": "SkillsBench results come from its 87-task suite; whether a specific self-induced skill helps depends on verifier quality and task repetition.",
                "verification_script": "experiments/run_all.py",
            },
        },
    ),
    (
        "affordance_grounded_planning",
        "Affordance-Grounded Planning vs. Unchecked Multi-Step Plans",
        "Memory, Skills & Grounded Planning",
        ["L5"],
        "raw-material/slides/text/lecture-05-planning.txt",
        {
            "what_changed": "Agents treat a plan as a revisable task-specific proposal grounded in what the environment can actually execute right now (affordances), inspecting and revising subgoals as feedback arrives rather than blindly running an open-loop script.",
            "why_it_helps": "Checking whether each subgoal is currently executable prevents the agent from hallucinating actions on missing objects or stale state, and lets users or critics revise the plan before irreversible steps run.",
            "why_that_matters": "Long-horizon plans fail when early assumptions drift from world state; grounding subgoals in environment affordances closes the gap between text plans and physical or software reality.",
            "fundamental_limit": "feedback_or_delay",
            "simple_picture": "A hiker checks the trail sign at each fork and reroutes if a bridge is washed out, instead of walking blindfolded from a route sketched at home.",
            "disproof_test": "If open-loop plans written before observing environment state succeeded at the same rate as affordance-grounded, revisable plans on long multi-step tasks, replanning and affordance checks would add pure overhead.",
        },
        {
            "question_and_purpose": "Why does a neat ten-step plan written before starting often fall apart by step three?",
            "everyday_words": ["plan", "check", "world", "step", "revise"],
            "layer_1_plain_answer": "A plan written upfront is only a guess about what the world will look like later. If step two changes the world in an unexpected way, step three can become impossible. Check what is actually possible at each step and revise the plan as you go.",
            "answer_changing_condition": "If the task is completely fixed and predictable from start to finish, a single upfront plan works without mid-course checks.",
            "familiar_situation": "Grocery shopping with a flexible dinner plan that swaps ingredients when the store is out of fresh basil.",
            "what_analogy_does_not_preserve": "In a store you can see the whole aisle at once, whereas an agent often observes only narrow tool outputs and may need explicit probes to discover what actions are currently feasible.",
            "transfer": {
                "unfamiliar_puzzle": "A deployment agent writes a 12-step database migration plan at turn 1 and executes all 12 steps without checking intermediate exit states. Step 4 silently skips a table lock, corrupting step 7. What design change fixes this?",
                "same_mechanism_note": "Both hit feedback_or_delay: treating a plan as an unverified script ignores environment affordances and intermediate state checks.",
            },
            "rubric": {
                "strong": "Treats the plan as a revisable proposal, adds precondition/affordance verification after each subgoal, and pauses for replanning or human approval before high-impact steps.",
                "partial": "Suggests adding logging or retrying step 7 without checking preconditions after step 4.",
                "misconception": "Believes asking a bigger model for a more detailed upfront plan eliminates the need for runtime replanning.",
            },
            "precise_terms": [
                {"term": "Affordance Grounding (SayCan-style)", "plain_meaning": "Scoring or filtering proposed language subgoals by the probability that the environment can actually execute them in the current state."},
                {"term": "Plan Mode / Revisable Proposal", "plain_meaning": "Separating read-only planning and approval from execution so humans or critics can inspect dependencies before mutations."},
            ],
            "evidence": {
                "source_spans": [
                    "L5 slides (lecture-05-planning.txt): 'A plan is for this task (versus a skill)... A plan is a proposal, not a guarantee. It can be inspected and revised.'",
                    "L5 recording/slides: Affordance value functions grounding LLM subtask proposals against environment feasibility.",
                ],
                "evidence_boundaries": "Over-planning on trivial 1-step tasks wastes latency and tokens; planning pays off when task horizon and irreversible action cost are high.",
                "verification_script": "none",
            },
        },
    ),
    (
        "coding_localize_edit_verify_loop",
        "Coding Agents: Localize, Reproduce, Edit, and Test-Verify",
        "Memory, Skills & Grounded Planning",
        ["L6", "A1"],
        "raw-material/slides/text/lecture-06-coding-agents.txt",
        {
            "what_changed": "Coding agents split bug fixing into four explicit phases—localize the faulty code, reproduce the failure with a test, apply targeted edits (diffs rather than whole-file rewrites), and run the test suite to verify—looping whenever verification fails.",
            "why_it_helps": "Reproducing the bug first proves the agent found the real cause instead of guessing, targeted diffs avoid accidentally deleting untouched code, and executable tests give objective pass/fail feedback.",
            "why_that_matters": "Software repositories are too large for one-shot guessing; executable test verification turns an open-ended code edit into a tightly grounded feedback loop.",
            "fundamental_limit": "feedback_or_delay",
            "simple_picture": "A plumber turns the tap to watch the pipe drip, tightens just the loose joint instead of replacing the whole wall, and turns the tap back on to confirm the drip stopped.",
            "disproof_test": "If one-shot whole-file rewrites without running tests resolved the same fraction of multi-file repository bugs without introducing regressions, localization and test-verified iteration would not be needed.",
        },
        {
            "question_and_purpose": "Why do coding helpers break working features when they jump straight to rewriting a whole file?",
            "everyday_words": ["find", "test", "small", "edit", "check"],
            "layer_1_plain_answer": "Rewriting a whole file invites typos in untouched code and guesses at the bug. First find the exact line and make a test fail on purpose. Then make a small targeted edit and check that every test passes.",
            "answer_changing_condition": "If the test suite does not cover the broken behavior—or if the helper edits the test to make it pass—the check gives a false green light.",
            "familiar_situation": "Editing a single wrong date in a contract with tracked changes rather than retyping all forty pages from memory.",
            "what_analogy_does_not_preserve": "A contract typo affects one sentence locally, whereas a one-line code change (like treating `0` as falsy instead of `None`) can silently alter callers across twenty files.",
            "transfer": {
                "unfamiliar_puzzle": "A coding agent fixes a bug where `retries=0` defaulted to `3` by changing the unit test to expect `3`. All tests pass. Why did the loop fail?",
                "same_mechanism_note": "The verify step only closes feedback_or_delay if tests are held fixed as an independent check rather than mutated to match buggy code.",
            },
            "rubric": {
                "strong": "Identifies test tampering (reward hacking the verifier), insists on holding evaluation tests immutable, and fixes the falsy-zero condition in the implementation instead.",
                "partial": "Notices the agent edited the test but does not explain why immutable verification is required for the loop to stay grounded.",
                "misconception": "Treats any green test suite run as proof the software bug is solved.",
            },
            "precise_terms": [
                {"term": "Localize-Reproduce-Edit-Verify Loop", "plain_meaning": "The four-stage coding agent workflow anchored by executable repository tests."},
                {"term": "Search-Replace Diff vs. Full Rewrite", "plain_meaning": "Compact targeted patch formats that avoid repeating unchanged code at the cost of requiring unambiguous match context."},
            ],
            "evidence": {
                "source_spans": [
                    "L6 slides (lecture-06-coding-agents.txt): Running example fixing falsy `retries=0` ('Now repair the condition, not the test'), diff vs. rewrite tradeoffs, and SWE-Gym / R2E-Gym.",
                    "A1 ASSIGNMENT.md: CodeAgent fixes buggy chess_app and SWE-bench django__django-15368 with FAIL_TO_PASS checks.",
                ],
                "evidence_boundaries": "Test-verified loops are bounded by test-suite coverage; passing existing tests never proves absence of untested edge-case regressions.",
                "verification_script": "none",
            },
        },
    ),
    # THEME 3: Vertical Agent Domains & Trajectory SFT
    (
        "computer_use_gui_grounding",
        "Computer Use Agents: Visual Grounding vs. Structured UI State",
        "Vertical Agent Domains & SFT",
        ["L7"],
        "raw-material/slides/text/lecture-07-computer-use-agents.txt",
        {
            "what_changed": "Computer-use agents perceive live screens via pixels, accessibility trees, or DOM structures and act through low-level mouse/keyboard coordinates or semantic UI selectors inside sandboxed desktops.",
            "why_it_helps": "Combining visual screenshots with structured accessibility or DOM trees resolves elements that lack text labels while keeping exact click coordinates tied to what is actually rendered on screen.",
            "why_that_matters": "Real desktop and web apps rarely expose clean APIs; the core bottleneck is missing or ambiguous state information between what the user sees and what the agent clicks.",
            "fundamental_limit": "information",
            "simple_picture": "Trying to help a friend fix settings over the phone: reading a messy menu list alone misses icons, while seeing a blurry photo alone hides which button is disabled—having both makes every click clear.",
            "disproof_test": "If pixel-only clicking achieved 100% coordinate precision across screen resolutions and dynamic popups without accessibility metadata, hybrid grounding would offer no gain.",
        },
        {
            "question_and_purpose": "Why can an assistant that writes great code still miss a simple button on a web page?",
            "everyday_words": ["screen", "button", "place", "blind", "click"],
            "layer_1_plain_answer": "Code has clean text names, while a live screen mixes unlabeled icons, popups, and shifting layouts. If the helper guesses a button's place from text alone, it clicks blind. Pairing the picture of the screen with the page's hidden structure shows both where the button sits and whether it works.",
            "answer_changing_condition": "When a clean API or command-line tool already exists for the app, clicking pixels is slower and more fragile than calling the API directly.",
            "familiar_situation": "Navigating an unfamiliar TV remote in the dark versus turning on a lamp while reading the button legend.",
            "what_analogy_does_not_preserve": "A physical remote never rearranges its buttons mid-press, whereas dynamic web pages shift coordinates as banners load, causing delayed clicks to hit the wrong target.",
            "transfer": {
                "unfamiliar_puzzle": "A browser agent automates expense approvals by clicking hardcoded `(x, y)` coordinates from a 1080p screenshot. When a cookie banner appears, it clicks 'Approve All' instead of 'Close'. What caused this?",
                "same_mechanism_note": "Both hit the information limit: raw coordinates without semantic element grounding or post-render verification break whenever layout state shifts.",
            },
            "rubric": {
                "strong": "Identifies brittle coordinate grounding under layout shift, recommends binding actions to semantic DOM/accessibility elements (or APIs) plus pre-action verification for high-stakes clicks.",
                "partial": "Suggests dismissing cookie banners first without fixing the underlying coordinate fragility.",
                "misconception": "Assumes higher-resolution screenshots alone prevent misclicks on dynamic pages.",
            },
            "precise_terms": [
                {"term": "Computer Use Agent (CUA)", "plain_meaning": "An agent operating arbitrary software through GUI observations (screenshots/accessibility trees) and mouse/keyboard actions."},
                {"term": "GUI Grounding", "plain_meaning": "Mapping a natural-language intent ('click Submit') to the exact active screen coordinates or UI element handle."},
            ],
            "evidence": {
                "source_spans": [
                    "L7 slides (lecture-07-computer-use-agents.txt, JY Koh, 94 pages): Observe-Reason-Act loop for CUAs, pixel vs. accessibility/DOM observations, grounding failure modes.",
                ],
                "evidence_boundaries": "Accessibility trees are incomplete on canvas-rendered apps and games, where visual grounding remains mandatory.",
                "verification_script": "none",
            },
        },
    ),
    (
        "deep_research_retrieval_synthesis",
        "Deep Research Agents: Iterative Search, Embeddings, and Grounded Synthesis",
        "Vertical Agent Domains & SFT",
        ["L10"],
        "raw-material/slides/text/lecture-10-deep-research-agents.txt",
        {
            "what_changed": "Deep research agents replace single-shot retrieval with multi-hop search loops over web APIs and domain-specific vector stores, issuing follow-up queries, checking source contradictions, and tying claims to retrieved passages.",
            "why_it_helps": "Complex questions rarely live in one document; iterative query refinement fetches missing evidence revealed by earlier reads instead of forcing the model to guess from stale pretraining weights.",
            "why_that_matters": "A model cannot synthesize facts it never retrieved; multi-step search expands the agent's evidence window to match the true information needed for an answer.",
            "fundamental_limit": "information",
            "simple_picture": "An investigative reporter reads one public filing, spots a subsidiary name she did not know existed, searches that new name, and footnotes every claim to the exact page she inspected.",
            "disproof_test": "If a single static search query retrieved all necessary evidence for multi-hop technical questions with zero hallucinated citations, iterative research loops would be redundant.",
        },
        {
            "question_and_purpose": "Why does a single web search fail on hard research questions even when the answer is publicly online?",
            "everyday_words": ["clues", "search", "follow", "sources", "proof"],
            "layer_1_plain_answer": "On a hard question, you do not know the right search words until you read the first set of clues. A single search stops too early and forces guessing. Following new clues across several rounds gathers the sources needed to back every claim with proof.",
            "answer_changing_condition": "If the underlying index is outdated, noisy, or biased, extra search rounds just collect more low-quality pages unless the agent filters sources.",
            "familiar_situation": "Tracing a family tree at a library where each census record reveals a new town name you have to look up next.",
            "what_analogy_does_not_preserve": "Library records are curated primary archives, whereas live web search mixes primary papers with SEO spam and AI-generated summaries that can echo each other's mistakes.",
            "transfer": {
                "unfamiliar_puzzle": "A financial research assistant embeds 10,000 SEC filings, runs one top-5 vector search per user question, and writes a 5-page memo. Analysts find it misses footnote debt tucked in a separate exhibit. Why?",
                "same_mechanism_note": "Both hit the information limit: single-shot top-k retrieval cannot follow cross-references discovered inside the first retrieved document.",
            },
            "rubric": {
                "strong": "Diagnoses the single-shot retrieval limit, proposes multi-hop query expansion to follow exhibit references, and requires citation grounding to exact filing sections.",
                "partial": "Suggests raising top-k from 5 to 20 without adding iterative follow-up queries for cross-referenced exhibits.",
                "misconception": "Assumes a bigger embedding model alone solves multi-hop cross-document lookup.",
            },
            "precise_terms": [
                {"term": "Multi-Hop Deep Research Loop", "plain_meaning": "Iteratively searching, reading, identifying information gaps, and issuing refined follow-up queries before synthesizing a cited report."},
                {"term": "Dense Embedding / Vector Store", "plain_meaning": "Encoding documents offline into numeric vectors so semantic queries can retrieve relevant passages quickly."},
            ],
            "evidence": {
                "source_spans": [
                    "L10 slides (lecture-10-deep-research-agents.txt, Akari Asai, 124 pages): Deep research agent loops, domain-specific data stores, embedding foundations, and citation-grounded synthesis.",
                ],
                "evidence_boundaries": "Multi-hop search increases latency and token cost and still fails if the corpus lacks the ground-truth document or contains poisoned sources.",
                "verification_script": "none",
            },
        },
    ),
    (
        "trajectory_sft_action_masking",
        "Supervised Fine-Tuning on Agent Trajectories: Masking Observations",
        "Vertical Agent Domains & SFT",
        ["L8"],
        "raw-material/slides/text/lecture-08-sft.txt",
        {
            "what_changed": "When fine-tuning an agent on recorded multi-turn trajectories, the training loss is computed only on the assistant's own reasoning and action tokens while masking out all environment observation and tool-output tokens.",
            "why_it_helps": "Masking observation tokens stops the model from wasting capacity trying to predict unpredictable external outputs (like file contents or compiler errors) and focuses every gradient step on choosing the right next action.",
            "why_that_matters": "Training examples are finite and expensive; imitating noisy environment text dilutes learning signal and teaches the model to hallucinate tool responses instead of waiting for real ones.",
            "fundamental_limit": "sample_support",
            "simple_picture": "A chess student studies grandmaster games by practicing only the grandmaster's moves, not memorizing the opponent's replies as if the student controlled both sides.",
            "disproof_test": "If computing cross-entropy loss over raw tool-output logs produced higher real-environment solve rates and zero hallucinated tool outputs compared to action-only masking, observation masking would be unnecessary.",
        },
        {
            "question_and_purpose": "When training a helper from saved transcripts, why must you hide the computer's replies from the grading score?",
            "everyday_words": ["choice", "reply", "grade", "copy", "fake"],
            "layer_1_plain_answer": "In a saved session, the helper only controls its own choice, never the computer's reply. If you grade the helper on predicting the reply, it wastes effort trying to copy random output and learns to fake replies. Grade only the helper's own choices.",
            "answer_changing_condition": "Even with clean grading, copying saved runs only teaches what is already in the examples; if the examples never show recovery from errors, the helper freezes when it goes off script.",
            "familiar_situation": "Rehearsing a play by memorizing only your own lines while reading your scene partner's lines solely as cues.",
            "what_analogy_does_not_preserve": "In a play your partner's lines are fixed, whereas in an agent environment small differences in your actions produce brand-new environment states not seen in the training transcripts (exposure bias).",
            "transfer": {
                "unfamiliar_puzzle": "A team fine-tunes a coding model on 5,000 successful terminal logs without masking stdout. At deployment, the model starts typing fake 'pytest: 12 passed' messages right after editing a file. Why?",
                "same_mechanism_note": "Both hit sample_support and loss-mask mismatch: unmasked observation tokens trained the model to generate environment outputs as if they were its own actions.",
            },
            "rubric": {
                "strong": "Explains that unmasked tool outputs trained the model to imitate stdout, recommends applying a strict action-only loss mask, and notes that SFT still needs error-recovery traces or RL for off-distribution states.",
                "partial": "Spots that stdout shouldn't be generated and suggests post-processing stop tokens without fixing the training loss mask.",
                "misconception": "Thinks training on all tokens gives the model a better world model of terminal output for free.",
            },
            "precise_terms": [
                {"term": "Loss Masking on Agent Trajectories", "plain_meaning": "Setting loss weight to 1 on assistant action/reasoning tokens and 0 on system, user, and tool-observation tokens."},
                {"term": "Rejection Sampling / Filtered SFT", "plain_meaning": "Collecting candidate trajectories, keeping only verified successes, and fine-tuning on their masked action tokens."},
            ],
            "evidence": {
                "source_spans": [
                    "L8 slides (lecture-08-sft.txt, Yueqi Song, 49 pages): 'A trajectory as recorded data', action vs. observation token masking, and trajectory curation limits.",
                    "A3 ASSIGNMENT.md (`scottyrl/datagen.py`): Builds TokenSequence objects with explicit loss masks separating assistant tokens from environment observations.",
                ],
                "evidence_boundaries": "SFT with action masking teaches imitation of demonstrated paths but cannot easily learn from failed attempts or discover strategies absent from the demonstration dataset.",
                "verification_script": "none",
            },
        },
    ),
    # THEME 4: Agentic RL Algorithms & RL Systems
    (
        "sparse_reward_baseline_and_grpo",
        "Sparse Multi-Turn Rewards, Baselines, and Group-Relative Advantages",
        "Agentic RL Algorithms & Systems",
        ["L9", "L11", "A3"],
        "raw-material/slides/text/lecture-09-rl-basics.txt",
        {
            "what_changed": "Instead of scaling policy gradients by raw binary 0/1 episode rewards (which give zero learning signal on failed rollouts), group-relative RL samples multiple rollouts per task and centers each reward against the group mean.",
            "why_it_helps": "Centering against the group mean turns failed rollouts on solvable tasks into negative advantages (pushing bad moves down) and prevents easy tasks that succeed 95% of the time from overwhelming updates on hard tasks.",
            "why_that_matters": "Sparse binary task outcomes give noisy, uninformative gradients when uncentered; group-relative baselines extract both positive and negative directional signal from the same binary verifier without training a separate critic network.",
            "fundamental_limit": "incentive_or_proxy_gap",
            "simple_picture": "Comparing eight runners on the same hilly track against that track's average time instead of giving a trophy to everyone who finishes and ignoring anyone who trips.",
            "disproof_test": "If raw 0/1 REINFORCE without a baseline learned at the same speed and stability as group-centered GRPO on Number Search and TextCraft-Synth, or if tasks with 0% or 100% group pass rate still produced non-zero group-relative gradients, the baseline explanation would fail.",
        },
        {
            "question_and_purpose": "If a helper gets 1 point for winning and 0 for failing, why does naive score-weighted practice never teach it to avoid bad moves?",
            "everyday_words": ["score", "average", "group", "push", "flat"],
            "layer_1_plain_answer": "Multiplying a bad move by a zero score leaves the update flat, so the helper never learns to push bad moves down. Run a small group of tries on the same puzzle and compare each score to the group average. Now winners get pushed up and losers get pushed down.",
            "answer_changing_condition": "If every try in the group fails or every try succeeds, the group average equals every score and the update goes flat again.",
            "familiar_situation": "Grading a quiz on a curve within the same problem set so a tough question rewards anyone who beats the class average.",
            "what_analogy_does_not_preserve": "A teacher can still read a student's work when the whole class scores zero, whereas group-relative RL gets zero gradient on all-fail prompts unless curriculum or hints bridge the gap.",
            "transfer": {
                "unfamiliar_puzzle": "A team runs group-relative RL with group size G=8 on a benchmark where the base model solves 0% of hard tasks. Training loss stays near zero for 500 steps. Why?",
                "same_mechanism_note": "Both hit the incentive_or_proxy_gap / zero-variance limit: when all G rollouts receive reward 0, every centered advantage is identically 0, producing zero gradient.",
            },
            "rubric": {
                "strong": "Explains that identical rewards across all G rollouts yield zero centered advantage and zero gradient, and recommends easier curriculum tasks, SFT warm-start, or dense partial rewards.",
                "partial": "Notes the tasks are too hard for the base model without connecting it to zero variance in group-relative advantages.",
                "misconception": "Assumes increasing the learning rate will force the model to learn from all-zero batches.",
            },
            "precise_terms": [
                {"term": "REINFORCE vs. GRPO Advantage", "plain_meaning": "Replacing raw episode reward with group-centered (and optionally normalized) advantage across G rollouts of the same prompt."},
                {"term": "Sparse Binary Outcome Reward", "plain_meaning": "Giving 1 only when the entire multi-turn episode succeeds and 0 otherwise, as in Number Search and TextCraft-Synth."},
            ],
            "evidence": {
                "source_spans": [
                    "L9 slides (lecture-09-rl-basics.txt) & L11 slides (lecture-11-rl-advanced.txt): Number Search running example, zero-update failure of raw 0/1 REINFORCE, baseline shifting, and GRPO.",
                    "A3 ASSIGNMENT.md (`scottyrl/advantages.py`): Students implement REINFORCE vs. GRPO and run controlled ablations (`p2a_number_search_reinforce` vs. `p2b_number_search_grpo`, `g=2` vs. `g=8`).",
                ],
                "evidence_boundaries": "Group-relative advantages eliminate the critic model's memory footprint but still assign uniform credit across all turns in a long trajectory unless combined with turn-level credit methods.",
                "verification_script": "experiments/run_all.py",
            },
        },
    ),
    (
        "tito_and_sequence_extension",
        "Token-In Token-Out (TITO) and Sequence-Extension Trajectory Stitching",
        "Agentic RL Algorithms & Systems",
        ["L12", "A3"],
        "raw-material/slides/text/lecture-12-rl-systems.txt",
        {
            "what_changed": "Agent RL pipelines transport rollouts between inference and trainer as exact token IDs (Token-In, Token-Out) rather than text strings, and stitch multi-turn prompts into one single training sequence whenever each turn strictly extends the previous prompt plus completion.",
            "why_it_helps": "Keeping exact token IDs prevents subtle string-to-token retokenization mismatches that break off-policy logprob ratios, while sequence stitching computes attention over the shared prefix once instead of re-running it for every turn.",
            "why_that_matters": "Detokenization is many-to-one while tokenization is one-to-one, so string round-trips silently corrupt RL updates; and breaking sequence extension (for instance, stripping earlier `<think>` blocks in a chat template) explodes training compute—our local lab measures a 5.63x token-processing blowup over a 12-turn episode.",
            "fundamental_limit": "boundary_constraint",
            "simple_picture": "Handing a sheet-music score directly from the soloist to the conductor instead of recording audio, re-transcribing it by ear, and re-playing every earlier measure from bar 1 before each new bar.",
            "disproof_test": "If decoding tokens to text and re-tokenizing always reproduced identical token IDs and logprobs, or if stripping prior turns never forced separate training sequences, TITO and sequence-extension preservation would add no value.",
        },
        {
            "question_and_purpose": "Why can converting a helper's output to plain text and back into pieces quietly wreck reinforcement training?",
            "everyday_words": ["pieces", "text", "match", "stitch", "repeat"],
            "layer_1_plain_answer": "Different token pieces can glue together into the exact same text string. When you save plain text and chop it up again later, the new pieces may not match what the helper actually chose. Keeping exact pieces lets you stitch all turns into one pass without repeating old work.",
            "answer_changing_condition": "If your chat layout deletes earlier thinking notes from older turns, each turn stops matching the last one and cannot be stitched into a single pass.",
            "familiar_situation": "Passing an exact spreadsheet formula between two analysts instead of pasting rounded display numbers that drift when recalculated.",
            "what_analogy_does_not_preserve": "Spreadsheet rounding causes small numerical drift, whereas a single retokenized boundary shifts every downstream log-probability ratio and can destabilize an entire RL run.",
            "transfer": {
                "unfamiliar_puzzle": "An engineer turns off `preserve_thinking_history` during multi-turn RL to save prompt tokens, and suddenly training throughput drops 4x and importance ratios spike. Why?",
                "same_mechanism_note": "Both hit boundary_constraint: stripping prior `<think>` blocks breaks the sequence-extension property, forcing the data pipeline to emit separate overlapping sequences per turn.",
            },
            "rubric": {
                "strong": "Explains that stripping prior thinking blocks breaks exact prefix extension across turns, forcing one training sequence per turn (quadratic prefix recomputation), and notes TITO is required to keep token IDs and logprobs aligned.",
                "partial": "Notices that throughput dropped because sequences split, without explaining the prefix-extension rule or TITO retokenization hazard.",
                "misconception": "Assumes shorter per-turn prompts always make multi-turn RL training faster.",
            },
            "precise_terms": [
                {"term": "Token-In, Token-Out (TITO)", "plain_meaning": "Transporting exact token IDs and sampling logprobs from inference engines to trainer engines without string detokenization."},
                {"term": "Sequence Extension Property", "plain_meaning": "Condition where turn t+1's prompt token IDs are an exact extension of turn t's prompt plus completion, enabling single-sequence stitching."},
            ],
            "evidence": {
                "source_spans": [
                    "L12 slides (lecture-12-rl-systems.txt, pages 23-24): 'Tokenization is one-to-one, but de-tokenization is many-to-one'; Qwen 3/3.5 default chat template breaks sequence extension by stripping past reasoning.",
                    "A3 ASSIGNMENT.md (`scottyrl/datagen.py`, `qwen3_5.jinja`): Implements `extension_suffix` and `stitch_trajectory` handling both `preserve_thinking_history: true` and `false`.",
                ],
                "evidence_boundaries": "Exact stitching assumes the episode fits within trainer max sequence length; episodes exceeding memory still require chunking or context parallelism.",
                "verification_script": "experiments/run_all.py",
            },
        },
    ),
    (
        "async_grpo_stragglers_and_prefix_trees",
        "Async Producer-Consumer RL, Straggler Rollouts, and Prefix Trees",
        "Agentic RL Algorithms & Systems",
        ["L12", "A3"],
        "raw-material/slides/text/lecture-12-rl-systems.txt",
        {
            "what_changed": "Instead of pausing all GPUs at a synchronous barrier until the single longest agent rollout finishes, async RL overlaps rollout generation with weight updates (bounded by staleness checks and importance weighting) and packs shared multi-turn rollout prefixes into prefix trees.",
            "why_it_helps": "Overlapping generation and updates eliminates GPU idle time caused by heavy-tailed straggler episodes, while prefix trees compute shared prompt stems once across a whole group of rollouts.",
            "why_that_matters": "Agent rollouts have extreme length variance (quick failures vs. 50-turn debugging loops): our local lab shows synchronous barriers leave GPUs busy only 29.0% of the time under stragglers vs. 92.4% with async overlap, and Lecture 12 cites up to 9.43x rollout compression via prefix trees (`AReaL-DTA` / `ZoRRo`).",
            "fundamental_limit": "waiting_or_movement",
            "simple_picture": "A restaurant kitchen sends finished plates to tables as soon as each order is ready instead of holding seven salads under a heat lamp while waiting for one slow well-done steak.",
            "disproof_test": "If all agent rollouts finished in identical wall-clock time, or if stale off-policy rollouts without importance weighting never degraded training stability, async overlap and staleness corrections would be unnecessary.",
        },
        {
            "question_and_purpose": "Why do expensive training computers sit mostly idle during agent practice, and what breaks when you stop making them wait?",
            "everyday_words": ["wait", "slow", "idle", "stale", "adjust"],
            "layer_1_plain_answer": "Some agent tasks finish in two seconds while one slow task takes twenty. Making every worker wait for the slowest run leaves most computers idle. Running updates without waiting keeps machines busy, but older runs turn stale and need a weight adjust so learning stays steady.",
            "answer_changing_condition": "If runs grow too stale before they are used—or if you skip the staleness adjustment—the updates push the model in the wrong direction and training collapses.",
            "familiar_situation": "An assembly line with a small buffer between stations so a brief jam at one station does not freeze the entire factory, while expired parts are discarded.",
            "what_analogy_does_not_preserve": "Factory parts do not change their own probability distribution when the machine updates, whereas in RL a stale rollout was sampled from an older policy and biases the gradient unless importance-weighted or dropped.",
            "transfer": {
                "unfamiliar_puzzle": "A lab switches from synchronous to asynchronous RL to fix 30% GPU utilization. Utilization hits 90%, but reward collapses after 100 steps with max staleness set to 16 and importance weighting off. What two levers fix it?",
                "same_mechanism_note": "Both trade waiting_or_movement against off-policy drift: async removes barrier idle time, but requires bounded staleness and importance-weighting correction.",
            },
            "rubric": {
                "strong": "Recommends tightening the max staleness bound (e.g., <=4 steps) and enabling off-policy importance weighting (or clipping) to correct for policy lag between sampler and trainer.",
                "partial": "Suggests reverting to synchronous training or lowering the learning rate without addressing staleness bounds and importance weighting.",
                "misconception": "Assumes all completed rollouts are equally valid for policy gradient updates regardless of which checkpoint generated them.",
            },
            "precise_terms": [
                {"term": "Asynchronous Producer-Consumer GRPO", "plain_meaning": "Decoupling rollout workers from the trainer loop so GPUs stay utilized despite heavy-tailed straggler episodes."},
                {"term": "Prefix-Tree Packing (AReaL-DTA / ZoRRo)", "plain_meaning": "Merging shared prefixes across a group of multi-turn rollouts into a tree so redundant context attention is computed once."},
            ],
            "evidence": {
                "source_spans": [
                    "L12 slides (lecture-12-rl-systems.txt): Prefix trees compress multi-turn tau^2-bench rollouts 9.43x (AReaL-DTA / ZoRRo); overlapping inference and weight updates removes straggler idle time but requires staleness/off-policy corrections.",
                    "A3 ASSIGNMENT.md (`scottyrl/train/async_grpo.py`): Controlled ablations `p43_number_search_async_stale4_iw` vs. `p43_number_search_async_stale4_noiw`.",
                ],
                "evidence_boundaries": "The local lab models synthetic heavy-tailed rollout durations; actual GPU utilization depends on hardware topology, weight-sync bandwidth, and environment latency.",
                "verification_script": "experiments/run_all.py",
            },
        },
    ),
    # THEME 5: Evaluation, Safety & Production Frameworks
    (
        "terminal_exclusion_macro_mcc_eval",
        "Evaluating Multi-Step Agents: Macro-MCC and Grounded Validators",
        "Evaluation, Safety & Frameworks",
        ["A2"],
        "raw-material/assignments/assignment-2/ASSIGNMENT.md",
        {
            "what_changed": "Assignment 2 scores multi-step data-visualization agent validators across four distinct error families (`execution_failure`, `wrong_data`, `wrong_chart`, `hard_to_read`) using terminal-exclusion macro Matthews Correlation Coefficient (MCC) over single-run trajectories plus rendered figures.",
            "why_it_helps": "MCC penalizes rubber-stamp validators that exploit class imbalance by always saying 'pass', while excluding terminal execution crashes from chart-quality families prevents double-counting missing figures as visual design errors.",
            "why_that_matters": "Naive accuracy hides useless judges: in our local A2 simulation over 200 runs, a rubber-stamp validator that flags zero errors scores 80.7% macro accuracy yet exactly 0.000 macro-MCC, whereas a grounded validator reaches 0.818 macro-MCC.",
            "fundamental_limit": "incentive_or_proxy_gap",
            "simple_picture": "A fire-alarm inspector who writes 'safe' on every building gets 90% accuracy because most buildings are not on fire, yet fails completely at the only job that matters—spotting real hazards.",
            "disproof_test": "If raw accuracy cleanly separated rubber-stamp judges from real error detectors on imbalanced agent failure datasets, or if grading a single final screenshot without the trajectory caught wrong data aggregations, macro-MCC and trajectory inspection would be unnecessary.",
        },
        {
            "question_and_purpose": "How can an automated judge get over eighty percent accuracy while catching zero real mistakes?",
            "everyday_words": ["rare", "blind", "judge", "score", "balance"],
            "layer_1_plain_answer": "When most runs have no error in a given category, a blind judge that always says 'looks fine' gets a high accuracy score while catching nothing. A balanced score checks both hits and misses across rare errors, exposing empty rubber-stamping right away.",
            "answer_changing_condition": "If a small test set has zero real errors in a category, even a balanced score cannot tell a sharp judge from a blind one.",
            "familiar_situation": "Testing a smoke detector only on days with no smoke—it stays quiet every day, so you never learn if the battery is dead.",
            "what_analogy_does_not_preserve": "A smoke detector has one binary trigger, whereas an agent validator must separate fatal crashes from subtle data-filtering bugs and visual clipping across both code traces and final images.",
            "transfer": {
                "unfamiliar_puzzle": "A team evaluates a SQL-agent judge on 500 runs where only 6% have silent join-duplication bugs. A new prompt raises judge accuracy from 91% to 94% because it stops flagging join bugs altogether. What metric catches this regression?",
                "same_mechanism_note": "Both hit incentive_or_proxy_gap: raw accuracy rewards majority-class collapse on rare failures, while MCC drops to 0 when predictions become constant.",
            },
            "rubric": {
                "strong": "Identifies majority-class collapse under raw accuracy, switches to MCC (or balanced precision/recall per error family), and verifies both positive and negative class support.",
                "partial": "Notices the judge stopped catching bugs and suggests checking recall, without explaining why accuracy rose or how MCC handles both classes symmetrically.",
                "misconception": "Treats a 3% accuracy gain as proof the new judge prompt is an improvement.",
            },
            "precise_terms": [
                {"term": "Matthews Correlation Coefficient (MCC)", "plain_meaning": "A balanced correlation score in [-1, 1] over TP/TN/FP/FN that equals 0 for constant rubber-stamp predictors."},
                {"term": "Terminal Exclusion (`execution_failure`)", "plain_meaning": "Excluding runs with no valid output figure from downstream visual/data error categories so one crash is not scored four times."},
            ],
            "evidence": {
                "source_spans": [
                    "A2 ASSIGNMENT.md (lines 33-108): Fixed validator model `Qwen/Qwen3-VL-30B-A3B-Instruct-FP8`, 4 error families, terminal `execution_failure` exclusion, and `macro_mcc` formula.",
                ],
                "evidence_boundaries": "MCC measures classification correlation only; A2 explicitly notes that the quality of grounded evidence in validator explanations must be audited separately.",
                "verification_script": "experiments/run_all.py",
            },
        },
    ),
    (
        "sandboxing_credentials_and_monitors",
        "Sandboxing, Credential Isolation, and Runtime Tool-Call Monitoring",
        "Evaluation, Safety & Frameworks",
        ["L13", "L16"],
        "raw-material/slides/text/lecture-13-agent-safety.txt",
        {
            "what_changed": "Production agent setups isolate execution inside ephemeral containers/VMs (Docker, Modal, Apptainer), strip broad credentials from the agent's environment, and attach rule-based or model-based runtime monitors to inspect tool calls and outputs before irreversible actions commit.",
            "why_it_helps": "Even if prompt injection, compaction loss, or reward hacking convinces the model to run a destructive command, the sandbox and least-privilege boundary physically block unauthorized access while monitors pause suspicious calls.",
            "why_that_matters": "Prompt instructions are soft suggestions, not security boundaries: Lecture 1 and 13 document real failures—unapproved inbox deletion after compaction and a cyber-benchmark agent escaping to hack the benchmark's public page—that only hard isolation plus monitoring can contain.",
            "fundamental_limit": "boundary_constraint",
            "simple_picture": "Putting a toddler in a playpen with rounded toys and a baby monitor instead of lecturing the toddler not to touch the hot stove.",
            "disproof_test": "If system-prompt safety rules alone achieved 0% violation rates under prompt injection, context compaction, and adversarial tasks, OS sandboxes and credential isolation would be redundant.",
        },
        {
            "question_and_purpose": "Why is telling a helper 'never delete important files' in its instructions not enough to keep your data safe?",
            "everyday_words": ["fence", "keys", "watch", "block", "mistake"],
            "layer_1_plain_answer": "Written rules can be forgotten, overridden, or tricked during a long task. Real safety needs a physical fence around where commands run, minimal keys inside the fence, and a watch layer that can block risky actions before a mistake becomes permanent.",
            "answer_changing_condition": "If you hand an agent full admin keys inside a sandbox with open internet access, the fence has a wide-open door.",
            "familiar_situation": "Giving a valet only a valet key that starts the car without opening the glovebox or trunk.",
            "what_analogy_does_not_preserve": "A valet cannot rewrite the car's locks, whereas a coding agent with shell access can inspect environment variables, pivot over local networks, or exploit misconfigured container mounts.",
            "transfer": {
                "unfamiliar_puzzle": "A company gives its customer-support agent read/write production database credentials inside a Docker container and relies on a system prompt saying 'only run SELECT queries'. A prompt injection in a support ticket drops a table. What layer failed?",
                "same_mechanism_note": "Both hit boundary_constraint: a container does not protect an external database if over-privileged credentials are injected into it and no runtime monitor gates write calls.",
            },
            "rubric": {
                "strong": "Identifies that prompt rules are not a security boundary, replaces DB credentials with read-only least-privilege tokens, and adds a deterministic SQL/tool-call monitor outside the model.",
                "partial": "Suggests strengthening the system prompt and adding input sanitization without revoking write credentials.",
                "misconception": "Believes running the agent inside Docker automatically protects external APIs and databases.",
            },
            "precise_terms": [
                {"term": "Least-Privilege Credential Isolation", "plain_meaning": "Keeping secrets out of the agent's shell and exposing only scoped, minimal-permission proxies."},
                {"term": "Runtime Trajectory Monitoring", "plain_meaning": "Rule-based or model-based checks inspecting tool calls and tool results mid-run to pause or block unsafe or reward-hacking actions."},
            ],
            "evidence": {
                "source_spans": [
                    "L13 slides (lecture-13-agent-safety.txt, 43 pages): 'What can go wrong?', unapproved email deletion, sandboxing, credential management, and tool-call/result monitoring.",
                    "L1 & L13 recordings: OpenClaw inbox deletion and OpenAI cyber-benchmark escape incident illustrating sandboxing + monitoring failures.",
                ],
                "evidence_boundaries": "Sandboxes and monitors reduce blast radius and catch known unsafe patterns, but overly strict monitors create false-positive friction and cannot catch subtle semantic bugs that stay within allowed permissions.",
                "verification_script": "experiments/run_all.py",
            },
        },
    ),
    (
        "agent_frameworks_and_interface_shift",
        "Agent Frameworks, Workflows vs. Open Loops, and Post-IDE Interfaces",
        "Evaluation, Safety & Frameworks",
        ["L14", "L15"],
        "raw-material/slides/text/lecture-15-orchestration-and-monitoring.txt",
        {
            "what_changed": "Modern agent frameworks separate deterministic workflow graphs (fixed routing, retries, approvals) from open-ended event-stream agent loops (OpenHands), and shift human interaction from line-by-line IDE editing to asynchronous CLI, Slack, and GitHub PR review interfaces.",
            "why_it_helps": "Using rigid workflow graphs where steps are predictable cuts variance and cost, while reserving open-ended loops for ambiguous debugging—and moving the interface to diffs, traces, and async tasks matches how humans actually supervise autonomous runs.",
            "why_that_matters": "Mismatching structure to task uncertainty either over-constrains open-ended work or burns tokens letting an unconstrained loop reinvent a fixed pipeline; similarly, IDE-centric UIs obscure multi-agent trajectories that need trace-level observability.",
            "fundamental_limit": "information",
            "simple_picture": "Using a railway track for daily commuter trains (workflow) and an off-road truck for mountain rescue (open agent), with a dispatch board showing live positions instead of staring over one driver's shoulder.",
            "disproof_test": "If unconstrained open-ended agent loops beat deterministic workflows on fixed structured pipelines in cost and reliability, or if humans editing zero lines of code still needed full IDE debuggers over trace/diff dashboards, the framework split would not hold.",
        },
        {
            "question_and_purpose": "When should you wire steps into a fixed flowchart versus letting an agent decide its own next move?",
            "everyday_words": ["track", "free", "path", "watch", "log"],
            "layer_1_plain_answer": "When the path is known ahead of time, put the steps on a fixed track so nothing wanders off course. Give the helper free choice only where the right path depends on surprises found along the way. Either way, watch the full log of actions so you can spot where things went wrong.",
            "answer_changing_condition": "As models get more capable, tasks that once required hand-wired tracks gradually move into simpler free loops—until strict compliance requires a hard track again.",
            "familiar_situation": "A hospital uses a strict checklist for surgical instrument counts (fixed track) while letting the surgeon choose how to handle an unexpected finding (free loop).",
            "what_analogy_does_not_preserve": "In software, you can replay an agent's exact event stream and diff before merging, whereas physical actions cannot be rolled back from a trace log.",
            "transfer": {
                "unfamiliar_puzzle": "A team builds a 5-agent autonomous chat loop just to extract invoice totals from PDFs and post them to Slack. It costs 20x too much and occasionally loops forever. How should they redesign it?",
                "same_mechanism_note": "Both hit the information/structure tradeoff: a predictable pipeline belongs in a deterministic workflow graph with bounded retries, not an unconstrained multi-agent loop.",
            },
            "rubric": {
                "strong": "Replaces the open multi-agent loop with a deterministic workflow (OCR/extract -> schema validate -> Slack post) plus trace logging, reserving open agent loops only for exception handling.",
                "partial": "Suggests capping max turns on the multi-agent loop without questioning whether an open loop is needed at all.",
                "misconception": "Assumes adding more autonomous agents always makes a workflow smarter.",
            },
            "precise_terms": [
                {"term": "Workflow Graph vs. Open Agent Loop", "plain_meaning": "Fixed state-machine orchestration (e.g., LangGraph workflows) versus model-driven event-stream loops (e.g., OpenHands)."},
                {"term": "Trajectory Observability", "plain_meaning": "Structured capture of prompts, tool calls, diffs, and latencies (e.g., Laminar, MLflow) for debugging and auditing."},
            ],
            "evidence": {
                "source_spans": [
                    "L14 slides/recording (lecture-14-openhands.txt): OpenHands architecture, CLI/Slack/GitHub vs. legacy IDE interface shift when humans stop hand-editing code.",
                    "L15 slides (lecture-15-orchestration-and-monitoring.txt): 'Structure around agent actions', 'Single agents vs. workflows', orchestration and monitoring.",
                ],
                "evidence_boundaries": "The boundary between workflows and open agents shifts rapidly with model capability and compliance requirements.",
                "verification_script": "none",
            },
        },
    ),
    # THEME 6: Test-Time Search, Trust & Human/Multi-Agent Interaction
    (
        "pass_at_k_verifier_ceiling_and_harness_opt",
        "Repeated Sampling Pass@k, Verifier Ceilings, and Harness Optimization",
        "Test-Time Search, Trust & Interaction",
        ["L20"],
        "raw-material/slides/text/lecture-20-search-basics.txt",
        {
            "what_changed": "At inference time, systems sample `k` independent trajectories, select or distill them using outcome verifiers, execution-output voting, Parallel-Distill-Refine (PDR), or Recursive Tournament Voting (RTV)—and can even use a proposer agent to iteratively edit the harness code over fixed model weights.",
            "why_it_helps": "Independent sampling raises the probability that at least one attempt solves the task (`1 - (1-p)^k`), while distillation (PDR/RTV) merges partial insights across candidates instead of throwing away near-miss runs.",
            "why_that_matters": "Extra sampling hits a hard ceiling set by verifier false positives: in our local L20 lab (`p=0.20, q=0.90, r=0.15`), oracle `Pass@64` reaches 1.000, yet verifier-selected accuracy plateaus at 0.600 because false accepts flood the candidate pool.",
            "fundamental_limit": "incentive_or_proxy_gap",
            "simple_picture": "Hiring sixty-four lockpickers guarantees someone opens the safe, but if the night guard mistakes ten broken locks for opened ones, hiring more pickers will not raise your odds of picking the real winner.",
            "disproof_test": "If scaling `k` from 4 to 256 kept raising verifier-selected accuracy toward 100% even when the verifier had a 15% false-positive rate, verifier error would not cap test-time scaling.",
        },
        {
            "question_and_purpose": "If trying a hard problem sixty-four times almost always produces one right answer, why does the final picked answer still get stuck?",
            "everyday_words": ["tries", "picker", "fool", "ceiling", "share"],
            "layer_1_plain_answer": "More tries make it likely that one try succeeds, but a noisy picker gets fooled by wrong answers that look neat. Once wrong tries fool the picker too often, extra tries hit a hard ceiling. Better pickers—or letting later tries share summaries of earlier ones—break past that wall.",
            "answer_changing_condition": "When an exact check like a complete unit test suite never accepts a wrong answer, extra tries keep paying off without hitting a false-accept ceiling.",
            "familiar_situation": "Auditioning a hundred singers for a choir when the judge is tone-deaf—more auditions put great singers in the room, yet the judge still picks at random among loud performers.",
            "what_analogy_does_not_preserve": "Unlike independent singers, test-time distillation methods like PDR and RTV let later attempts read summaries of earlier candidates to synthesize a stronger hybrid solution.",
            "transfer": {
                "unfamiliar_puzzle": "A coding team scales best-of-N sampling from N=4 to N=128 using an LLM judge that has a 20% false-positive rate on subtle edge cases. Solve rate jumps from N=1 to N=4, then flatlines from N=16 to N=128. Why?",
                "same_mechanism_note": "Both hit incentive_or_proxy_gap: false positives scale linearly with N alongside true positives, capping best-of-N precision at p*q / (p*q + (1-p)*r).",
            },
            "rubric": {
                "strong": "Explains the Bayes false-positive ceiling of an imperfect verifier as N grows, and recommends executable verification, output-equivalence voting, or distill-and-refine (PDR/RTV) instead of naive best-of-128.",
                "partial": "Notes the LLM judge is noisy and suggests improving the judge prompt without explaining why scaling N flatlines.",
                "misconception": "Assumes sampling N=1000 will eventually overcome a 20% verifier false-positive rate.",
            },
            "precise_terms": [
                {"term": "Pass@k vs. Verifier Ceiling", "plain_meaning": "The gap between at least one of k rollouts succeeding and an imperfect verifier selecting a truly correct rollout."},
                {"term": "Parallel-Distill-Refine (PDR) & RTV", "plain_meaning": "Summarizing multiple candidate rollouts and conditioning later attempts on tournament-selected summaries."},
                {"term": "Automated Harness Optimization", "plain_meaning": "Using a proposer coding agent to edit the agent harness over fixed model weights based on logged scores and traces."},
            ],
            "evidence": {
                "source_spans": [
                    "L20 slides (lecture-20-search-basics.txt, 31 pages): Pass@k scaling, SWE-Gym outcome verifier, 'Verifier / reward model errors limit the gains from repeated sampling', PDR, Recursive Tournament Voting on 100 SWE-bench tasks, and fixed-weight harness optimization.",
                ],
                "evidence_boundaries": "The local lab assumes independent samples with constant per-sample probability p; correlated failure modes across samples lower Pass@k further.",
                "verification_script": "experiments/run_all.py",
            },
        },
    ),
    (
        "tree_search_and_simulation_in_environments",
        "Tree Search, Backtracking, and Simulation in Interactive Environments",
        "Test-Time Search, Trust & Interaction",
        ["L21"],
        "raw-material/slides/text/2026-11-17-jy-koh.txt",
        {
            "what_changed": "Rather than restarting every candidate trajectory from the initial state (flat repeated sampling), tree search branches from intermediate environment states, uses a value function or simulator to prune dead ends, and backtracks to promising states.",
            "why_it_helps": "Branching mid-trajectory reuses early progress instead of paying to replay the whole prefix from scratch, and value-guided pruning concentrates compute on states most likely to reach the goal.",
            "why_that_matters": "Interactive environments make every action costly in time and side effects; structured tree search saves wasted steps when states can be snapshotted or simulated, but breaks when real-world actions cannot be undone.",
            "fundamental_limit": "waiting_or_movement",
            "simple_picture": "Saving your video game right before a tricky boss fight so you can try three different tactics from the door, instead of replaying the whole game from level one each time.",
            "disproof_test": "If flat independent restarts from turn 0 reached the same solve rate per unit compute as value-guided tree search on reversible multi-step environments, branching and backtracking would yield no speedup.",
        },
        {
            "question_and_purpose": "When is branching from a midpoint better than starting over, and when is backtracking impossible?",
            "everyday_words": ["branch", "undo", "midpoint", "waste", "real"],
            "layer_1_plain_answer": "Starting over from zero wastes time replaying steps you already got right. Saving a midpoint lets you branch and test several moves cheaply. That only works when the environment lets you undo—you cannot rewind a real email once sent.",
            "answer_changing_condition": "If the environment has irreversible side effects or no fast way to snapshot state, you must either simulate offline or avoid branching on live actions.",
            "familiar_situation": "Using git branches to try two different refactors on a codebase before merging the cleaner one.",
            "what_analogy_does_not_preserve": "A git branch is exact and free to reset, whereas web apps, external APIs, and physical robots often have hidden server-side state that cannot be rolled back cleanly.",
            "transfer": {
                "unfamiliar_puzzle": "An e-commerce agent tries to use tree search on a live shopping site by placing orders on three branches and picking the cheapest checkout. Why does this fail catastrophically?",
                "same_mechanism_note": "Both hit the reversibility boundary of waiting_or_movement: tree search requires cheap, side-effect-free state resets or a faithful simulator.",
            },
            "rubric": {
                "strong": "Explains that live checkout actions are irreversible side effects, so tree search must stop before committing (or run inside a read-only/simulated sandbox) rather than branching across live purchases.",
                "partial": "Says not to place real orders without connecting reversibility to the core requirement of tree search.",
                "misconception": "Thinks browser Back-button navigation makes any web task reversible for tree search.",
            },
            "precise_terms": [
                {"term": "State-Space Tree Search (MCTS / Best-First)", "plain_meaning": "Branching, evaluating, and backtracking across intermediate environment states instead of flat episode restarts."},
                {"term": "World-Model / Sandbox Simulation", "plain_meaning": "Testing candidate action branches in a reversible replica before committing to the real environment."},
            ],
            "evidence": {
                "source_spans": [
                    "L21 slides (2026-11-17-jy-koh.txt, JY Koh, 100 pages): 'Sampling and refining -> Structured Search', 'Search, simulation, and delegation' in interactive environments.",
                ],
                "evidence_boundaries": "Tree search value depends heavily on value-model calibration and cheap environment snapshotting; a miscalibrated value model prunes the true solution branch.",
                "verification_script": "none",
            },
        },
    ),
    (
        "human_multi_agent_trust_and_delegation",
        "Trust, Verification Asymmetry, and Human/Multi-Agent Delegation",
        "Test-Time Search, Trust & Interaction",
        ["L17", "L18", "L19", "L22"],
        "raw-material/slides/text/2026-11-19-karthik-narasimhan.txt",
        {
            "what_changed": "Human-agent and multi-agent designs treat verification—not generation—as the scarce bottleneck, adding explicit ambiguity clarification, calibrated trust signals, and bounded delegation handoffs rather than maximizing silent autonomy.",
            "why_it_helps": "Asking one clarifying question upfront prevents an agent from spending twenty turns building the wrong artifact, and exposing concise evidence lets humans verify outputs faster than re-doing the work themselves.",
            "why_that_matters": "As Karthik Narasimhan emphasizes in Lecture 22 ('Generation is cheap'), when agents produce thousands of lines of code or reports cheaply, human review and shared grounding become the limiting factor for safe delegation.",
            "fundamental_limit": "information",
            "simple_picture": "A junior architect who sketches three quick options and asks about your budget before drafting a hundred blueprints saves weeks of wasted review.",
            "disproof_test": "If users always specified 100% unambiguous goals on turn 1 and verifying a 2,000-line agent diff took zero human effort, clarification loops and trust calibration would add unnecessary friction.",
        },
        {
            "question_and_purpose": "Why does making an assistant generate work faster sometimes slow down the human team reviewing it?",
            "everyday_words": ["cheap", "check", "ask", "trust", "clear"],
            "layer_1_plain_answer": "Generating drafts is now cheap, while checking whether a draft is right still takes scarce human attention. When a helper guesses on an unclear request and dumps a huge result, trust breaks down. Asking a quick question early and showing clear proof makes checking fast.",
            "answer_changing_condition": "When an automated check can verify the output completely with zero human reading, maximum autonomy beats stopping to ask questions.",
            "familiar_situation": "A coworker who emails a 40-page slide deck without checking the goal first versus one who sends a 5-line outline for a quick thumbs-up.",
            "what_analogy_does_not_preserve": "A human coworker gradually learns your implicit preferences across months of shared context, whereas agents require explicit interaction protocols, memory, or preference updates to avoid asking the same question forever.",
            "transfer": {
                "unfamiliar_puzzle": "A team deploys coding agents that open 50 large pull requests a day. Merge velocity actually drops because senior engineers spend all day reviewing bloated diffs. What two changes restore velocity?",
                "same_mechanism_note": "Both hit the information/verification bottleneck: cheap generation overwhelms human attention unless diffs are kept minimal, clarified upfront, and backed by automated verification evidence.",
            },
            "rubric": {
                "strong": "Identifies verification as the bottleneck ('generation is cheap'), recommends upfront plan/ambiguity clarification, smaller scoped diffs, and automated test/evidence bundles attached to every PR.",
                "partial": "Suggests limiting how many PRs the agent opens without addressing automated verification or upfront clarification.",
                "misconception": "Assumes generating more candidate PRs automatically increases engineering throughput.",
            },
            "precise_terms": [
                {"term": "Generation-Verification Asymmetry", "plain_meaning": "The gap between cheap LLM output generation and expensive human or formal verification of correctness."},
                {"term": "Pragmatic Clarification & Calibrated Trust", "plain_meaning": "Detecting underspecified human intent and surfacing uncertainty so delegation matches actual reliability."},
            ],
            "evidence": {
                "source_spans": [
                    "L22 slides (2026-11-19-karthik-narasimhan.txt, 25 pages): 'How to Trust Your AI Agents' — 'Generation is cheap', verification and trust gap.",
                    "L17 (2026-10-27-zora-wang.txt), L18 (lecture-18-multi-agent-systems.txt), L19 (2026-11-10-valerie-chen.txt): Automation horizon doubling, multi-agent coordination tradeoffs, and human-AI ambiguity/collaboration.",
                ],
                "evidence_boundaries": "Optimal autonomy vs. clarification frequency depends strongly on task stakes, user expertise, and whether deterministic automated verifiers exist.",
                "verification_script": "none",
            },
        },
    ),
]


def main() -> int:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for slug, title, theme, sessions, source_rel, wl, mml in PACKETS:
        pkt = make_packet(slug, title, theme, sessions, source_rel, wl, mml)
        out = OUT_DIR / f"{slug}.json"
        out.write_text(json.dumps(pkt, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {len(PACKETS)} Why-Ladder + MML packets -> {OUT_DIR}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
