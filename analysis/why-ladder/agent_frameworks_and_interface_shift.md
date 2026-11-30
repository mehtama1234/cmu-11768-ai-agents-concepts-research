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
- **Source spans:**
  - L14 slides/recording (lecture-14-openhands.txt): OpenHands architecture, CLI/Slack/GitHub vs. legacy IDE interface shift when humans stop hand-editing code.
  - L15 slides (lecture-15-orchestration-and-monitoring.txt): 'Structure around agent actions', 'Single agents vs. workflows', orchestration and monitoring.
