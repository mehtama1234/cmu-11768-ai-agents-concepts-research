# Deep Survey: Vertical Agent Grounding — Coding, GUI & Deep Research (CMU 11-768 L6, L7, L10)

## Verified Local Sources
- `raw-material/slides/text/lecture-06-coding-agents.txt` (82 pages — Code pretraining/infilling, localize-reproduce-edit-verify loop, falsy `retries=0` example, diff vs. full rewrite, `SWE-Gym` / `R2E-Gym`)
- `raw-material/slides/text/lecture-07-computer-use-agents.txt` (94 pages, JY Koh — Computer Use Agents, pixel vs. accessibility/DOM grounding, Observe-Reason-Act over desktop/web GUIs)
- `raw-material/slides/text/lecture-10-deep-research-agents.txt` (124 pages, Akari Asai — Multi-hop deep research loops, offline embedding stores, domain search APIs, citation-grounded synthesis)
- `analysis/why-ladder/coding_localize_edit_verify_loop.json`
- `analysis/why-ladder/computer_use_gui_grounding.json`
- `analysis/why-ladder/deep_research_retrieval_synthesis.json`

## Core Technical Findings (Grounded in Local Files)
1. **Coding Agents (L6):** Software environments provide deterministic compilers and test suites. Reliable coding agents follow **localize → reproduce → targeted diff edit → test-verify** (repairing the faulty condition rather than tampering with the test).
2. **Computer Use Agents (L7):** Live GUIs rarely expose clean APIs. Pixel-only clicking breaks under layout shifts and banners; combining visual screenshots with structured DOM/accessibility trees resolves both unlabeled visual icons and semantic click targets.
3. **Deep Research Agents (L10):** Single-shot RAG fails on multi-hop technical questions because key search terms are unknown until the first round of documents is read. Iterative query expansion over domain vector stores and web APIs gathers cross-referenced evidence tied to exact citations.
4. **Cross-Domain Pattern:** Across all three verticals, agent reliability is bounded by **observation grounding**—whether the agent's action space and feedback channel carry enough accurate state information to verify progress.

## Evidence Boundaries
- Executable test suites bound coding agents only up to test coverage; accessibility trees are incomplete on canvas apps; multi-hop search still fails if the underlying corpus omits the truth or contains SEO spam.
