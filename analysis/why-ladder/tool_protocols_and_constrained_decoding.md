# Tool Protocols, Grammar Masks, and Code as a Meta-Tool

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:tool_protocols_and_constrained_decoding`
- **Kind:** `course_concept`
- **Source:** `raw-material/slides/text/lecture-02-tool-use.txt`
- **SHA-256:** `10ece7857e1f443fb1a0d27743f99a50da934ca19b2161533410fecaf56c5f25`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Agents expose typed tool schemas, enforce valid JSON/grammar structure at token sampling time via pushdown-automaton (PDA) masks, return malformed calls as recoverable observations, and compose multi-step calls inside executable code.
2. **Why it helps:** Grammar masks block syntax-breaking tokens before they are sampled, while turning bad tool calls into text observations lets the model self-correct instead of crashing the run.
3. **Why that matters (`boundary_constraint` limit):** It enforces the hard syntactic boundary between free-form text and typed external systems, while cutting multi-turn round-trips when code composes several tool calls at once.
4. **Simple picture:** A bank teller window with a slot shaped only for valid deposit slips: a crumpled napkin cannot enter, and if a line is blank the clerk hands it back with a sticky note instead of closing the bank.
5. **Disproof test:** If unconstrained free-text tool calls parsed with zero errors and never triggered wrong arguments, or if constrained decoding guaranteed factual correctness and safe permissions, grammar masking would be unnecessary or sufficient on its own.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `slot`, `format`, `buttons`, `error`, `retry`
- **Question & purpose:** How do you let a text writer press real buttons on a computer without crashing the machine on a missing bracket?
- **Plain answer:** Shape the output slot so only valid button commands fit through it. When a command still fails, hand the error message back so the writer can retry. Just remember that a neat format never proves the button choice is wise.
- **Answer-changing condition:** Format locks stop broken brackets, but they cannot stop a valid command from deleting the wrong file or using a false number.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** An online tax form that refuses letters in a phone-number box and highlights missing fields instead of deleting your whole return.
- **What the analogy does NOT preserve:** A web form checks whole fields after you type them, whereas token-level grammar masking checks every partial word piece mid-generation because one token can span multiple syntax symbols.
- **Unfamiliar transfer puzzle:** A team adds strict JSON schema locking to its database assistant so queries never fail to parse, then removes human approval on DELETE calls. Why is the system still unsafe?
- **Same mechanism:** Both hit boundary_constraint: syntactic validity constrains form only, not truth, permissions, or task intent.

### Transfer Rubric

- **Strong:** Explains that schema locking guarantees valid syntax only, not safe intent or permissions, so destructive actions still require separate authorization and sandboxing.
- **Partial:** Notes that DELETE is risky but conflates valid JSON with validated business logic.
- **Misconception:** Believes strict schema enforcement eliminates the need for permission checks.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Constrained Decoding (PDA Masking)** | Masking out invalid next tokens using a pushdown automaton stack so generated tool calls always match a grammar. |
| **Programmatic Tool Calling (CodeAct)** | Letting the agent write short code scripts that invoke and compose multiple tools inside one sandboxed turn. |

### Evidence Boundaries

- **Boundaries:** Grammar masks guarantee syntax compliance only and add CPU-side stack maintenance overhead that must be cached and overlapped with GPU inference.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - L2 slides (lecture-02-tool-use.txt): Explains PDA stack tracking across token boundaries and explicitly states 'Constraints ensure form—not truth, permissions, tool choice, or task success.'
  - A1 ASSIGNMENT.md Part 1.3 & 3: Parallel tool calls with recoverable JSON/unknown-tool observations and sandboxed run_python ChessAgent.
