---
course: cmu-11768-ai-agents-concepts-research
fundamental_limit: boundary_constraint
review_status: draft_awaiting_meaning_review
claims_allowed: false
---

# AI Agents From First Principles

> Reliable software agents do not come from longer unchecked plans; they come from tight action-and-check loops, structured tool state, and hard permission boundaries.

## Grounded Action Loops Beat Long Unchecked Plans
<!-- section:core -->
*An agent that plans ten steps blindly fails on step two; an agent that acts, checks real feedback, and verifies state stays on track.*

**The Question:** Why do multi-step AI agents look smart on single questions yet lose the plot when editing real code, clicking live screens, or researching across many pages?

Real environments change after every action. A button moves, a test fails for an unexpected reason, or a search page contradicts an earlier guess. When an agent writes a long rigid plan up front without checking what actually happened after each step, small errors compound into dead ends. Grounding every step in live state — locating the exact bug, reproducing it, making one small edit, running a real test, and checking citations — keeps multi-step work honest.

## Five Whys: From Fragile Multi-Step Agents Down to Grounding and Boundary Limits
<!-- section:whys -->
*Five steps from smooth chat demos down to live execution reality.*

1. **Why do AI agents that pass single-turn quizzes fail on real multi-step jobs?**
   A single wrong assumption early in a ten-step job corrupts every step after it unless real environment feedback corrects the mistake immediately.
2. **Why do screen-clicking agents struggle more than structured tool agents?**
   Reading raw screen pixels leaves the agent guessing which button is active, whereas structured interface state exposes exact fields and legal actions directly.
3. **Why do coding agents succeed far more often when forced to reproduce a bug before editing?**
   A failing test turns a vague complaint into an exact pass-fail target that catches broken edits automatically.
4. **Why do open-ended research agents still invent claims even when given web search?**
   Summarizing dozens of noisy pages without pinning each claim to an exact retrieved passage lets fluent wording override real facts.
5. **What hard limit sits at the bottom?**
   Unchecked plans drift away from live reality: without strict per-step checks, grounded state, and hard tool boundaries, longer autonomy multiplies silent failure.

## Where Agent Loops Work — and Where They Stop
<!-- section:boundary -->
*The exact conditions that separate dependable automation from runaway loops.*

- **What Works Today:** Localize-reproduce-edit-test loops for software, structured state instead of raw pixel guessing, source-pinned search synthesis, and strict tool permission locks.
- **Physical Reality:** Running a real unit test after one small file edit proves immediately whether the bug is fixed, whereas guessing five edits in a row without running tests hides which change broke the build.
- **Where This Rule Stops:** When a task has no clear pass-fail check, irreversible real-world side effects, or hidden unstated preferences, open-ended agent loops must pause for human approval.
- **What Would Prove This Wrong:** If an unchecked open-loop agent planning twenty steps ahead without intermediate test or state checks beat a step-verified agent on real multi-file bug fixes, grounded loops would not matter.

*Draft under human review.*
