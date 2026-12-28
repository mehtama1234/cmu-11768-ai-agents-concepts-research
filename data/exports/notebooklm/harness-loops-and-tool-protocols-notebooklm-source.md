# cmu-11768-ai-agents-concepts-research — Why wrap a language model in a typed tool loop before retraining its weights?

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
- **`[2210.03629]` (2022-10-06) ReAct** — *ReAct: Synergizing Reasoning and Acting in Language Models* (Shunyu Yao, Jeffrey Zhao, Dian Yu): Interleaves reasoning traces with environment actions so models can update plans from live observations.
- **`[2411.15100]` (2024-11-22) XGrammar** — *XGrammar: Flexible and Efficient Structured Generation Engine for Large Language Models* (Yixin Dong, Charlie F. Ruan, Yaxing Cai): Uses pushdown-automaton masks and precomputed caches to enforce structured output grammars during generation.
- **`[2302.04761]` (2023-02-09) Toolformer** — *Toolformer: Language Models Can Teach Themselves to Use Tools* (Timo Schick, Jane Dwivedi-Yu, Roberto Dessì): Trains models to decide when and how to invoke external APIs through self-supervised tool calls.
- **`[2402.01030]` (2024-02-01) CodeAct** — *Executable Code Actions Elicit Better LLM Agents* (Xingyao Wang, Yangyi Chen, Lifan Yuan): Uses executable Python code as the unified action space for multi-tool control flow.
- **`[2406.12045]` (2024-06-17) τ-bench** — *$\tau$-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains* (Shunyu Yao, Noah Shinn, Pedram Razavi): Tests multi-turn tool-use agents on user interaction and strict domain-rule compliance.

---

# Why wrap a language model in a typed tool loop before retraining its weights?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** loop, slot, error, retry, check

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How do you let a text writer press real computer buttons without crashing on typos or waiting weeks to retrain?

Wrap the writer in an outer loop with a shaped output slot so only valid button commands pass through. When a command still fails, hand the error note back so the writer can retry right away. Just remember a neat slot checks shape only, never whether the button choice is safe.

## 5-Rung Why-Ladder (Fundamental Limit: `boundary_constraint`)
1. **What changed:** Agents wrap frozen language models in a ReAct loop with typed tool schemas, pushdown-automaton grammar masks, recoverable error observations, and sandboxed code-as-action turns.
2. **Why it helps:** Grammar masks block syntax-breaking tokens mid-generation, returning bad tool calls as text observations lets the model self-correct instead of crashing, and code execution composes several actions in one turn.
3. **Why that matters:** It enforces the hard boundary_constraint between free-form text and typed external systems while delivering instant error recovery without waiting weeks for model retraining.
4. **Simple picture:** A bank teller window with a slot cut strictly to fit valid deposit slips: a crumpled napkin cannot enter, and if a line is blank the clerk hands it back with a sticky note instead of locking the vault.
5. **What would disprove it:** If unconstrained free-text tool calls parsed with 0% syntax errors and zero wrong arguments, or if strict JSON grammar masking alone prevented unauthorized destructive actions, typed harnesses and separate permission checks would be unnecessary.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** An online tax form that blocks letters inside a numeric box and highlights missing fields for a quick retry instead of deleting your entire return.
- **Where the analogy breaks:** A web form checks whole fields after you submit them, whereas token-level grammar masking tracks nested syntax stacks on every partial subword token because one token can span multiple grammar symbols.
- **Boundary / counterexample:** Grammar masks guarantee form only—never factual truth, safe permissions, or optimal tool choice—so destructive tools still require sandboxing and authorization.
- **Transfer puzzle:** A platform team locks its database agent to a strict JSON schema so SQL tool calls never fail to parse, then removes human approval on DELETE operations. *Why does strict schema locking fail to make DELETE safe, and what two guards are still missing?*
  - *Strong answer:* Explains that schema constraints guarantee syntactic form only—not intent, truth, or authorization—and adds least-privilege read/write separation plus a runtime approval/sandbox gate.
  - *Common misconception:* Assumes strict JSON schema enforcement guarantees safe and correct tool execution.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **ReAct Agent Harness** (Outer observe-think-act loop around a frozen model), **PDA Constrained Decoding** (Token-level output slot blocking syntax-breaking tokens), **Programmatic Tool Calling (CodeAct)** (Using sandboxed code scripts to compose multiple tool actions in one turn)
- **Source:** `research/deep-surveys/harness-loops-and-tool-protocols.md` (SHA-256: `5fa5577888e3ccc3…`)
- **What proof does not establish:** Grammar masks guarantee form only—never factual truth, safe permissions, or optimal tool choice—so destructive tools still require sandboxing and authorization.
