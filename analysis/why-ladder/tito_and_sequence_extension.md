# Token-In Token-Out (TITO) and Sequence-Extension Trajectory Stitching

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:tito_and_sequence_extension`
- **Kind:** `course_concept`
- **Source:** `raw-material/slides/text/lecture-12-rl-systems.txt`
- **SHA-256:** `5e34e9b7aca64dbc1696e2f0c940ee61a258fcf4602b77096cdb6004958bf4fc`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Agent RL pipelines transport rollouts between inference and trainer as exact token IDs (Token-In, Token-Out) rather than text strings, and stitch multi-turn prompts into one single training sequence whenever each turn strictly extends the previous prompt plus completion.
2. **Why it helps:** Keeping exact token IDs prevents subtle string-to-token retokenization mismatches that break off-policy logprob ratios, while sequence stitching computes attention over the shared prefix once instead of re-running it for every turn.
3. **Why that matters (`boundary_constraint` limit):** Detokenization is many-to-one while tokenization is one-to-one, so string round-trips silently corrupt RL updates; and breaking sequence extension (for instance, stripping earlier `<think>` blocks in a chat template) explodes training compute—our local lab measures a 5.63x token-processing blowup over a 12-turn episode.
4. **Simple picture:** Handing a sheet-music score directly from the soloist to the conductor instead of recording audio, re-transcribing it by ear, and re-playing every earlier measure from bar 1 before each new bar.
5. **Disproof test:** If decoding tokens to text and re-tokenizing always reproduced identical token IDs and logprobs, or if stripping prior turns never forced separate training sequences, TITO and sequence-extension preservation would add no value.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `pieces`, `text`, `match`, `stitch`, `repeat`
- **Question & purpose:** Why can converting a helper's output to plain text and back into pieces quietly wreck reinforcement training?
- **Plain answer:** Different token pieces can glue together into the exact same text string. When you save plain text and chop it up again later, the new pieces may not match what the helper actually chose. Keeping exact pieces lets you stitch all turns into one pass without repeating old work.
- **Answer-changing condition:** If your chat layout deletes earlier thinking notes from older turns, each turn stops matching the last one and cannot be stitched into a single pass.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Passing an exact spreadsheet formula between two analysts instead of pasting rounded display numbers that drift when recalculated.
- **What the analogy does NOT preserve:** Spreadsheet rounding causes small numerical drift, whereas a single retokenized boundary shifts every downstream log-probability ratio and can destabilize an entire RL run.
- **Unfamiliar transfer puzzle:** An engineer turns off `preserve_thinking_history` during multi-turn RL to save prompt tokens, and suddenly training throughput drops 4x and importance ratios spike. Why?
- **Same mechanism:** Both hit boundary_constraint: stripping prior `<think>` blocks breaks the sequence-extension property, forcing the data pipeline to emit separate overlapping sequences per turn.

### Transfer Rubric

- **Strong:** Explains that stripping prior thinking blocks breaks exact prefix extension across turns, forcing one training sequence per turn (quadratic prefix recomputation), and notes TITO is required to keep token IDs and logprobs aligned.
- **Partial:** Notices that throughput dropped because sequences split, without explaining the prefix-extension rule or TITO retokenization hazard.
- **Misconception:** Assumes shorter per-turn prompts always make multi-turn RL training faster.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Token-In, Token-Out (TITO)** | Transporting exact token IDs and sampling logprobs from inference engines to trainer engines without string detokenization. |
| **Sequence Extension Property** | Condition where turn t+1's prompt token IDs are an exact extension of turn t's prompt plus completion, enabling single-sequence stitching. |

### Evidence Boundaries

- **Boundaries:** Exact stitching assumes the episode fits within trainer max sequence length; episodes exceeding memory still require chunking or context parallelism.
- **Verification script:** `experiments/run_all.py`
- **Source spans:**
  - L12 slides (lecture-12-rl-systems.txt, pages 23-24): 'Tokenization is one-to-one, but de-tokenization is many-to-one'; Qwen 3/3.5 default chat template breaks sequence extension by stripping past reasoning.
  - A3 ASSIGNMENT.md (`scottyrl/datagen.py`, `qwen3_5.jinja`): Implements `extension_suffix` and `stitch_trajectory` handling both `preserve_thinking_history: true` and `false`.
