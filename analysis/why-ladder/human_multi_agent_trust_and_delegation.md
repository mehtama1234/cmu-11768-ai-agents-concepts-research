# Trust, Verification Asymmetry, and Human/Multi-Agent Delegation

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:human_multi_agent_trust_and_delegation`
- **Kind:** `course_concept`
- **Source:** `raw-material/slides/text/2026-11-19-karthik-narasimhan.txt`
- **SHA-256:** `ea859914c6bd4ac9ecbfbe78fb5a00d07f4da2ada19f58ea2ad8f4e549cb283a`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Human-agent and multi-agent designs treat verification—not generation—as the scarce bottleneck, adding explicit ambiguity clarification, calibrated trust signals, and bounded delegation handoffs rather than maximizing silent autonomy.
2. **Why it helps:** Asking one clarifying question upfront prevents an agent from spending twenty turns building the wrong artifact, and exposing concise evidence lets humans verify outputs faster than re-doing the work themselves.
3. **Why that matters (`information` limit):** As Karthik Narasimhan emphasizes in Lecture 22 ('Generation is cheap'), when agents produce thousands of lines of code or reports cheaply, human review and shared grounding become the limiting factor for safe delegation.
4. **Simple picture:** A junior architect who sketches three quick options and asks about your budget before drafting a hundred blueprints saves weeks of wasted review.
5. **Disproof test:** If users always specified 100% unambiguous goals on turn 1 and verifying a 2,000-line agent diff took zero human effort, clarification loops and trust calibration would add unnecessary friction.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `cheap`, `check`, `ask`, `trust`, `clear`
- **Question & purpose:** Why does making an assistant generate work faster sometimes slow down the human team reviewing it?
- **Plain answer:** Generating drafts is now cheap, while checking whether a draft is right still takes scarce human attention. When a helper guesses on an unclear request and dumps a huge result, trust breaks down. Asking a quick question early and showing clear proof makes checking fast.
- **Answer-changing condition:** When an automated check can verify the output completely with zero human reading, maximum autonomy beats stopping to ask questions.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** A coworker who emails a 40-page slide deck without checking the goal first versus one who sends a 5-line outline for a quick thumbs-up.
- **What the analogy does NOT preserve:** A human coworker gradually learns your implicit preferences across months of shared context, whereas agents require explicit interaction protocols, memory, or preference updates to avoid asking the same question forever.
- **Unfamiliar transfer puzzle:** A team deploys coding agents that open 50 large pull requests a day. Merge velocity actually drops because senior engineers spend all day reviewing bloated diffs. What two changes restore velocity?
- **Same mechanism:** Both hit the information/verification bottleneck: cheap generation overwhelms human attention unless diffs are kept minimal, clarified upfront, and backed by automated verification evidence.

### Transfer Rubric

- **Strong:** Identifies verification as the bottleneck ('generation is cheap'), recommends upfront plan/ambiguity clarification, smaller scoped diffs, and automated test/evidence bundles attached to every PR.
- **Partial:** Suggests limiting how many PRs the agent opens without addressing automated verification or upfront clarification.
- **Misconception:** Assumes generating more candidate PRs automatically increases engineering throughput.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Generation-Verification Asymmetry** | The gap between cheap LLM output generation and expensive human or formal verification of correctness. |
| **Pragmatic Clarification & Calibrated Trust** | Detecting underspecified human intent and surfacing uncertainty so delegation matches actual reliability. |

### Evidence Boundaries

- **Boundaries:** Optimal autonomy vs. clarification frequency depends strongly on task stakes, user expertise, and whether deterministic automated verifiers exist.
- **Verification script:** `none`
- **Source spans:**
  - L22 slides (2026-11-19-karthik-narasimhan.txt, 25 pages): 'How to Trust Your AI Agents' — 'Generation is cheap', verification and trust gap.
  - L17 (2026-10-27-zora-wang.txt), L18 (lecture-18-multi-agent-systems.txt), L19 (2026-11-10-valerie-chen.txt): Automation horizon doubling, multi-agent coordination tradeoffs, and human-AI ambiguity/collaboration.
