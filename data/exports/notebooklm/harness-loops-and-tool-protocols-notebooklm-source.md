# cmu-11768-ai-agents-concepts-research — Why wrap a language model in a typed tool loop before retraining its weights?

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
- **`[2302.04761]` (2023-02-09) Toolformer** — *Toolformer: Language Models Can Teach Themselves to Use Tools* (Timo Schick, Jane Dwivedi-Yu, Roberto Dessì): Language models (LMs) exhibit remarkable abilities to solve new tasks from just a few examples or textual instructions, especially at scale. They also, paradoxically, struggle with basic functionality, such as arithmetic…
- **`[2402.01030]` (2024-02-01) CodeAct** — *Executable Code Actions Elicit Better LLM Agents* (Xingyao Wang, Yangyi Chen, Lifan Yuan): Large Language Model (LLM) agents, capable of performing a broad range of actions, such as invoking tools and controlling robots, show great potential in tackling real-world challenges. LLM agents are typically prompted…
- **`[2406.12045]` (2024-06-17) τ-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains** — *$τ$-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains* (Shunyu Yao, Noah Shinn, Pedram Razavi): Existing benchmarks do not test language agents on their interaction with human users or ability to follow domain-specific rules, both of which are vital for deploying them in real world applications. We propose $τ$-benc…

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
