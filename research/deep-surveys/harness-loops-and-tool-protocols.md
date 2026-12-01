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
