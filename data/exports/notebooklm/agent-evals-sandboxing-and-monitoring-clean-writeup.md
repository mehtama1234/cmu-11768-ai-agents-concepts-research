# Why do rubber-stamp judges score high accuracy and prompt rules fail to contain agents? — Clean Companion Writeup

> **Domain:** `cmu-11768-ai-agents-concepts-research` · **Fundamental Limit:** `boundary_constraint` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why can a blind agent judge get eighty percent accuracy, and why is a 'be careful' prompt never a real security fence?

When failures are rare, a blind judge that stamps 'good' on every run earns high accuracy while missing every bug—only a balanced hit-and-miss score exposes it. Likewise, written safety rules vanish or get tricked during long runs. Real safety needs a physical fence, minimal keys, and an active watch layer.

## 2. 5-Rung Why-Ladder
1. **What changed:** Evaluation moved from raw accuracy to terminal-exclusion macro-MCC over full trajectories, while safety moved outside prompts into ephemeral OS sandboxes, least-privilege credential proxies, and runtime tool-call monitors.
2. **Why it helps:** Macro-MCC scores constant rubber-stamp judges at 0.000 regardless of class imbalance, while external sandboxes, scoped credentials, and monitors physically block unsafe commands even when the model is tricked or forgets a rule.
3. **Why that matters:** It enforces real boundary_constraint containment around irreversible side effects while preventing uncalibrated judges from masking silent agent failures.
4. **Simple picture:** Giving a valet a valet-only key with a speed limiter instead of a sticky note, and testing a smoke alarm with real smoke instead of counting quiet days as 99% accuracy.
5. **What would disprove it:** If raw accuracy cleanly separated constant rubber-stamp judges from sharp error detectors on imbalanced runs, and if system-prompt rules alone achieved 0% violation rates under prompt injection and compaction, macro-MCC and sandboxes would be unnecessary.

## 3. Analogy & Where It Breaks
- **Familiar example:** Running a chemistry lab inside a vented fume hood with small measured vials and an automatic gas shutoff rather than posting a sign saying 'please do not spill'.
- **Where it breaks:** Chemicals obey fixed physical laws, whereas an agent facing indirect prompt injection can actively probe environment variables, local network ports, or misconfigured container mounts.

## 4. Active-Recall Transfer Check
- **Scenario:** A team puts a support agent in a Docker container with full Stripe API keys, relies on a prompt saying 'no refunds over $50', and grades its judge with raw accuracy on a suite where 92% of runs are clean.
- **Question:** *What two failures will slip through, and how should both evaluation and containment be rebuilt?*
- **Strong answer:** Identifies raw-accuracy majority-class collapse (switches to error-family macro-MCC) and identifies over-privileged keys inside Docker (moves keys behind a deterministic $50-capped proxy + runtime tool-call monitor).
- **Common misconception:** Believes Docker isolation plus a 92%-accurate judge guarantee production safety.
