# cmu-11768-ai-agents-concepts-research — How does the environment's feedback channel reshape coding, GUI, and research agents?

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
<!-- DEEP-ENRICHMENT -->
## Code-Level Walkthrough (`raw-material/assignments/code/assignment-1/src/assignment/agent/code_agent.py`)
- **`CodeAgent` Sandbox Execution:** Every shell command runs remotely inside an ephemeral Modal container with `<system_information>` (machine, release, system, version) injected verbatim into the system prompt so the agent grounds environment-specific commands before editing and running `FAIL_TO_PASS` tests.

## Primary arXiv Literature (Pinned from `raw-material/readings/arxiv-papers-digest.json`)
- **`[2511.19399]` (2025-11-24) DR Tulu** — *DR Tulu: Reinforcement Learning with Evolving Rubrics for Deep Research* (Rulin Shao, Akari Asai, Shannon Zejiang Shen): Deep research agents perform multi-step research to produce long-form, well-attributed answers. However, most open deep research agents are trained on easily verifiable short-form QA tasks via reinforcement learning with…
- **`[2604.16529]` (2026-04-16) Scaling Test-Time Compute for Agentic Coding** — *Scaling Test-Time Compute for Agentic Coding* (Joongwon Kim, Wannan Yang, Kelvin Niu): Test-time scaling has become a powerful way to improve large language models. However, existing methods are best suited to short, bounded outputs that can be directly compared, ranked or refined. Long-horizon coding agen…
- **`[2207.01206]` (2022-07-04) WebShop: Towards Scalable Real-World Web Interaction with Grounded Language Agents** — *WebShop: Towards Scalable Real-World Web Interaction with Grounded Language Agents* (Shunyu Yao, Howard Chen, John Yang): Existing benchmarks for grounding language in interactive environments either lack real-world linguistic elements, or prove difficult to scale up due to substantial human involvement in the collection of data or feedback…
- **`[2310.06770]` (2023-10-10) SWE-bench: Can Language Models Resolve Real-World GitHub Issues?** — *SWE-bench: Can Language Models Resolve Real-World GitHub Issues?* (Carlos E. Jimenez, John Yang, Alexander Wettig): Language models have outpaced our ability to evaluate them effectively, but for their future development it is essential to study the frontier of their capabilities. We find real-world software engineering to be a rich,…
- **`[2503.15478]` (2025-03-19) SWEET-RL: Training Multi-Turn LLM Agents on Collaborative Reasoning Tasks** — *SWEET-RL: Training Multi-Turn LLM Agents on Collaborative Reasoning Tasks* (Yifei Zhou, Song Jiang, Yuandong Tian): Large language model (LLM) agents need to perform multi-turn interactions in real-world tasks. However, existing multi-turn RL algorithms for optimizing LLM agents fail to perform effective credit assignment over multipl…
- **`[2508.09123]` (2025-08-12) OpenCUA** — *OpenCUA: Open Foundations for Computer-Use Agents* (Xinyuan Wang, Bowen Wang, Dunjie Lu): Vision-language models have demonstrated impressive capabilities as computer-use agents (CUAs) capable of automating diverse computer tasks. As their commercial potential grows, critical details of the most capable CUA s…
- **`[2603.04384]` (2026-03-04) AgentIR** — *AgentIR: Reasoning-Aware Retrieval for Deep Research Agents* (Zijian Chen, Xueguang Ma, Shengyao Zhuang): Deep Research agents are rapidly emerging as primary consumers of modern retrieval systems. Unlike human users who issue and refine queries without documenting their intermediate thought processes, Deep Research agents g…

---

# How does the environment's feedback channel reshape coding, GUI, and research agents?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** clues, screen, test, shift, proof

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why does an agent that fixes code smoothly still click the wrong web button or miss a hidden research footnote?

Code gives a clear test check after every small edit, while a live screen shifts layouts and a research question hides clues across several documents. Each domain fails when the helper acts without enough grounded clues. Pairing visual screens with page structure and running multi-round searches brings the missing proof into view.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** Vertical agents tailor observation and action grounding to each environment: localize-reproduce-diff-verify loops for code, hybrid pixel+DOM selectors for GUIs, and multi-hop citation-bound search loops for deep research.
2. **Why it helps:** Targeted diffs plus executable tests ground code edits, hybrid UI trees anchor clicks when banners shift coordinates, and follow-up queries fetch cross-referenced facts invisible at turn 1.
3. **Why that matters:** It directly attacks the information limit: an agent cannot reliably edit code, click a shifting UI element, or cite a buried fact that never entered its grounded observation stream.
4. **Simple picture:** A plumber testing a tap before tightening one joint, an electrician reading both a photo and a labeled breaker map, and a reporter following a footnote across three public filings.
5. **What would disprove it:** If one-shot whole-file rewrites without tests, pixel-only clicking under layout shifts, and single-query RAG matched grounded multi-step loops across SWE-bench, OSWorld, and multi-hop QA, domain-specific grounding would add pure latency.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** Navigating a new city with both street-level photos and a live transit map rather than a single outdated postcard.
- **Where the analogy breaks:** Physical streets do not rewrite themselves between steps, whereas dynamic web pages shift button coordinates mid-load and codebases can silently break distant callers from a one-line change.
- **Boundary / counterexample:** Domain grounding is bounded by test-suite coverage (coding), canvas-only apps without DOM metadata (GUIs), and poisoned or incomplete web indexes (research).
- **Transfer puzzle:** A company builds one generic agent that clicks hardcoded `(x, y)` browser coordinates to download quarterly filings and runs a single top-5 vector query to summarize debt risk. *Why will both stages break in production, and how should each be re-grounded?*
  - *Strong answer:* Replaces hardcoded coordinates with direct filing APIs or semantic DOM/accessibility selectors plus pre-action checks, and upgrades single-query RAG to multi-hop retrieval that follows footnote/exhibit cross-references with citations.
  - *Common misconception:* Assumes higher-resolution screenshots and a larger top-k alone solve dynamic layout shifts and multi-hop cross-references.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Localize-Reproduce-Edit-Verify Loop** (Four-step coding workflow anchored by immutable executable tests), **Hybrid GUI Grounding (Visual + Accessibility/DOM)** (Pairing screen images with structured UI trees to survive layout shifts), **Multi-Hop Deep Research Loop** (Iterative query refinement following newly discovered clues to cited proof)
- **Source:** `research/deep-surveys/coding-gui-and-deep-research-domains.md` (SHA-256: `ef6499986ac55b44…`)
- **What proof does not establish:** Domain grounding is bounded by test-suite coverage (coding), canvas-only apps without DOM metadata (GUIs), and poisoned or incomplete web indexes (research).
