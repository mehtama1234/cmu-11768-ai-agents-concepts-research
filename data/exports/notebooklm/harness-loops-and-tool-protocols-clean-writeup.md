# Why wrap a language model in a typed tool loop before retraining its weights? — Clean Companion Writeup

> **Domain:** `cmu-11768-ai-agents-concepts-research` · **Fundamental Limit:** `boundary_constraint` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** How do you let a text writer press real computer buttons without crashing on typos or waiting weeks to retrain?

Wrap the writer in an outer loop with a shaped output slot so only valid button commands pass through. When a command still fails, hand the error note back so the writer can retry right away. Just remember a neat slot checks shape only, never whether the button choice is safe.

## 2. 5-Rung Why-Ladder
1. **What changed:** Agents wrap frozen language models in a ReAct loop with typed tool schemas, pushdown-automaton grammar masks, recoverable error observations, and sandboxed code-as-action turns.
2. **Why it helps:** Grammar masks block syntax-breaking tokens mid-generation, returning bad tool calls as text observations lets the model self-correct instead of crashing, and code execution composes several actions in one turn.
3. **Why that matters:** It enforces the hard boundary_constraint between free-form text and typed external systems while delivering instant error recovery without waiting weeks for model retraining.
4. **Simple picture:** A bank teller window with a slot cut strictly to fit valid deposit slips: a crumpled napkin cannot enter, and if a line is blank the clerk hands it back with a sticky note instead of locking the vault.
5. **What would disprove it:** If unconstrained free-text tool calls parsed with 0% syntax errors and zero wrong arguments, or if strict JSON grammar masking alone prevented unauthorized destructive actions, typed harnesses and separate permission checks would be unnecessary.

## 3. Analogy & Where It Breaks
- **Familiar example:** An online tax form that blocks letters inside a numeric box and highlights missing fields for a quick retry instead of deleting your entire return.
- **Where it breaks:** A web form checks whole fields after you submit them, whereas token-level grammar masking tracks nested syntax stacks on every partial subword token because one token can span multiple grammar symbols.

## 4. Active-Recall Transfer Check
- **Scenario:** A platform team locks its database agent to a strict JSON schema so SQL tool calls never fail to parse, then removes human approval on DELETE operations.
- **Question:** *Why does strict schema locking fail to make DELETE safe, and what two guards are still missing?*
- **Strong answer:** Explains that schema constraints guarantee syntactic form only—not intent, truth, or authorization—and adds least-privilege read/write separation plus a runtime approval/sandbox gate.
- **Common misconception:** Assumes strict JSON schema enforcement guarantees safe and correct tool execution.
