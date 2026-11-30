# Computer Use Agents: Visual Grounding vs. Structured UI State

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:computer_use_gui_grounding`
- **Kind:** `course_concept`
- **Source:** `raw-material/slides/text/lecture-07-computer-use-agents.txt`
- **SHA-256:** `3d755a216dcad5d995fd9d72378b873e776318190e7e9a4f24db70356737dc96`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Computer-use agents perceive live screens via pixels, accessibility trees, or DOM structures and act through low-level mouse/keyboard coordinates or semantic UI selectors inside sandboxed desktops.
2. **Why it helps:** Combining visual screenshots with structured accessibility or DOM trees resolves elements that lack text labels while keeping exact click coordinates tied to what is actually rendered on screen.
3. **Why that matters (`information` limit):** Real desktop and web apps rarely expose clean APIs; the core bottleneck is missing or ambiguous state information between what the user sees and what the agent clicks.
4. **Simple picture:** Trying to help a friend fix settings over the phone: reading a messy menu list alone misses icons, while seeing a blurry photo alone hides which button is disabled—having both makes every click clear.
5. **Disproof test:** If pixel-only clicking achieved 100% coordinate precision across screen resolutions and dynamic popups without accessibility metadata, hybrid grounding would offer no gain.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `screen`, `button`, `place`, `blind`, `click`
- **Question & purpose:** Why can an assistant that writes great code still miss a simple button on a web page?
- **Plain answer:** Code has clean text names, while a live screen mixes unlabeled icons, popups, and shifting layouts. If the helper guesses a button's place from text alone, it clicks blind. Pairing the picture of the screen with the page's hidden structure shows both where the button sits and whether it works.
- **Answer-changing condition:** When a clean API or command-line tool already exists for the app, clicking pixels is slower and more fragile than calling the API directly.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Navigating an unfamiliar TV remote in the dark versus turning on a lamp while reading the button legend.
- **What the analogy does NOT preserve:** A physical remote never rearranges its buttons mid-press, whereas dynamic web pages shift coordinates as banners load, causing delayed clicks to hit the wrong target.
- **Unfamiliar transfer puzzle:** A browser agent automates expense approvals by clicking hardcoded `(x, y)` coordinates from a 1080p screenshot. When a cookie banner appears, it clicks 'Approve All' instead of 'Close'. What caused this?
- **Same mechanism:** Both hit the information limit: raw coordinates without semantic element grounding or post-render verification break whenever layout state shifts.

### Transfer Rubric

- **Strong:** Identifies brittle coordinate grounding under layout shift, recommends binding actions to semantic DOM/accessibility elements (or APIs) plus pre-action verification for high-stakes clicks.
- **Partial:** Suggests dismissing cookie banners first without fixing the underlying coordinate fragility.
- **Misconception:** Assumes higher-resolution screenshots alone prevent misclicks on dynamic pages.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Computer Use Agent (CUA)** | An agent operating arbitrary software through GUI observations (screenshots/accessibility trees) and mouse/keyboard actions. |
| **GUI Grounding** | Mapping a natural-language intent ('click Submit') to the exact active screen coordinates or UI element handle. |

### Evidence Boundaries

- **Boundaries:** Accessibility trees are incomplete on canvas-rendered apps and games, where visual grounding remains mandatory.
- **Verification script:** `none`
- **Source spans:**
  - L7 slides (lecture-07-computer-use-agents.txt, JY Koh, 94 pages): Observe-Reason-Act loop for CUAs, pixel vs. accessibility/DOM observations, grounding failure modes.
