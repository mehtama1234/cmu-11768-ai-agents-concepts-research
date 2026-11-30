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
