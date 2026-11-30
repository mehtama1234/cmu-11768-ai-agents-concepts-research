# CMU 11-768: AI Agents (Fall 2026) — First-Principles Research

Evidence-pinned 5-Rung Why-Ladder + 3-Layer Plain-Language (MML) concept research, zero-GPU verification labs, and Signal Desk editorial reader for **CMU 11-768: AI Agents (Fall 2026)** taught by **Graham Neubig** and **Daniel Fried**.

## Pinned Primary Sources
- **Course site & syllabus bundle:** `https://www.cmu-agents.com/` (`raw-material/course-site/syllabus-manifest.json` — 30 sessions, 21 slide decks, 14 YouTube recordings, 75 primary readings)
- **YouTube playlist:** `https://www.youtube.com/playlist?list=PLSN0qpDfUvTM`
- **Slide text archive:** `raw-material/slides/text/` + `raw-material/slides/slides-index.json` (21 decks, 1,220 pages, SHA-256 pinned)
- **Public assignments:** `raw-material/assignments/assignment-{1,2,3}/ASSIGNMENT.md` (Harness, Eval, and `scottyrl` Agentic RL)

## 6 Themes · 18 Validated Why-Ladder + MML Briefs
1. **Harness Engineering & Core Primitives** (`L1–L3`, `A1`): Harness-vs-weights loop, tool protocols & PDA constrained decoding, KV-cache prefix stability & 6k-token compaction.
2. **Memory, Skills & Grounded Planning** (`L4–L6`, `A1`): Progressive-disclosure `SKILL.md` & skill induction, affordance-grounded planning, coding localize-reproduce-edit-verify loops.
3. **Vertical Agent Domains & Trajectory SFT** (`L7`, `L8`, `L10`): Computer-use GUI grounding, multi-hop deep research synthesis, trajectory SFT action-only loss masking.
4. **Agentic RL Algorithms & RL Systems** (`L9`, `L11`, `L12`, `A3`): Sparse reward baselines & GRPO, Token-In Token-Out (TITO) & sequence-extension stitching, async producer-consumer GRPO & prefix trees.
5. **Evaluation, Safety & Production Frameworks** (`A2`, `L13–L16`): Terminal-exclusion macro-MCC evaluation, sandboxing/credential isolation/runtime monitoring, workflows vs. open loops & post-IDE interfaces.
6. **Test-Time Search, Trust & Human/Multi-Agent Interaction** (`L17–L22`): Repeated sampling `Pass@k` verifier ceilings & harness optimization, tree search & environment reversibility, generation-verification asymmetry & delegation trust.

## Workflow & Verification
```bash
python3 scripts/ingest_course_sources.py   # Refresh slide text + SHA-256 index
python3 scripts/validate_all.py            # Run 6 zero-GPU labs, validate 18 MML packets, build & verify site/
```

All 18 packets remain `draft_awaiting_meaning_review` (`claims_allowed: false`) until human Meaning Review (`scripts/why_ladder.py review`).
