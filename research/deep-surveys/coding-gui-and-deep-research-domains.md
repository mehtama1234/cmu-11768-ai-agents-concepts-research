# Observation Grounding Governs Agent Reliability Across Coding, GUI, and Deep Research

- **review_status:** `draft_awaiting_meaning_review`
- **claims_allowed:** `false`
- **Verified Local Sources:**
  - `raw-material/slides/text/lecture-06-coding-agents.txt` (82 pages — Code pretraining/infilling, localize-reproduce-edit-verify loop, falsy `retries=0` example, diff vs. full rewrite, `SWE-Gym` / `R2E-Gym`)
  - `raw-material/slides/text/lecture-07-computer-use-agents.txt` (94 pages, JY Koh — Computer Use Agents, pixel vs. accessibility/DOM grounding, Observe-Reason-Act over desktop/web GUIs)
  - `raw-material/slides/text/lecture-10-deep-research-agents.txt` (124 pages, Akari Asai — Multi-hop deep research loops, offline embedding stores, domain search APIs, citation-grounded synthesis)
  - `analysis/why-ladder/coding_localize_edit_verify_loop.json`
  - `analysis/why-ladder/computer_use_gui_grounding.json`
  - `analysis/why-ladder/deep_research_retrieval_synthesis.json`
- **Verification Lab:** `labs/lab04_coding_gui_and_deep_research_domains.py`

## Why Do Coding, GUI, and Research Agents Fail Whenever Their Observation Channel Lacks Ground Truth?

Across every domain, an agent can only verify progress up to the fidelity of its feedback channel: missing DOM structure causes misclicks under layout shifts, and single-shot search misses facts whose search terms only appear after reading an intermediate document.

1. **Coding Agents (L6):** Software environments provide deterministic compilers and test suites. Reliable coding agents follow **localize → reproduce → targeted diff edit → test-verify** (repairing the faulty condition rather than tampering with the test).
2. **Computer Use Agents (L7):** Live GUIs rarely expose clean APIs. Pixel-only clicking breaks under layout shifts and banners; combining visual screenshots with structured DOM/accessibility trees resolves both unlabeled visual icons and semantic click targets.
3. **Deep Research Agents (L10):** Single-shot search fails on multi-hop technical questions because key search terms are unknown until the first round of documents is read. Iterative query expansion over domain vector stores and web APIs gathers cross-referenced evidence tied to exact citations.
4. **Cross-Domain Pattern:** Across all three verticals, agent reliability is bounded by **observation grounding**—whether the agent's action space and feedback channel carry enough accurate state information to verify progress.

## Deterministic Verification Evidence (`labs/lab04_coding_gui_and_deep_research_domains.py`)
- Across `300` trials (`labs/lab04_coding_gui_and_deep_research_domains.py`), pixel-only GUI clicking succeeds `62.3%` of the time under layout shifts, whereas hybrid DOM + visual grounding reaches `95.0%`.
- On multi-hop research questions, single-hop search achieves `32.0%` recall, while iterative multi-hop search lifts cross-referenced recall to `91.0%`.

## Evidence Boundaries
- Executable test suites bound coding agents only up to test coverage; accessibility trees are incomplete on canvas apps; multi-hop search still fails if the underlying corpus omits the truth or contains SEO spam.

## Code-Level Walkthrough (`raw-material/assignments/code/assignment-1/src/assignment/agent/code_agent.py`)
- **`CodeAgent` Sandbox Execution:** Every shell command runs remotely inside an ephemeral Modal container with `<system_information>` (machine, release, system, version) injected verbatim into the system prompt so the agent grounds environment-specific commands before editing and running `FAIL_TO_PASS` tests.

## Primary arXiv Literature (Pinned from `raw-material/readings/arxiv-papers-digest.json`)
- **`[2511.19399]` (2025-11-24) DR Tulu** — *DR Tulu: Reinforcement Learning with Evolving Rubrics for Deep Research* (Rulin Shao, Akari Asai, Shannon Zejiang Shen): Trains open deep-research agents using reinforcement learning with evolving citation and synthesis rubrics.
- **`[2604.16529]` (2026-04-16) Scaling Test-Time Compute for Agentic Coding** — *Scaling Test-Time Compute for Agentic Coding* (Joongwon Kim, Wannan Yang, Kelvin Niu): Investigates test-time search and compute scaling for long-horizon software engineering agents.
- **`[2207.01206]` (2022-07-04) WebShop** — *WebShop: Towards Scalable Real-World Web Interaction with Grounded Language Agents* (Shunyu Yao, Howard Chen, John Yang): Benchmarks grounded web shopping interactions with real product catalogs and user instructions.
- **`[2310.06770]` (2023-10-10) SWE-bench** — *SWE-bench: Can Language Models Resolve Real-World GitHub Issues?* (Carlos E. Jimenez, John Yang, Alexander Wettig): Evaluates coding agents on real GitHub issues verified by repository test suites.
- **`[2503.15478]` (2025-03-19) SWEET-RL** — *SWEET-RL: Training Multi-Turn LLM Agents on Collaborative Reasoning Tasks* (Yifei Zhou, Song Jiang, Yuandong Tian): Improves multi-turn credit assignment for collaborative reasoning agents.
- **`[2508.09123]` (2025-08-12) OpenCUA** — *OpenCUA: Open Foundations for Computer-Use Agents* (Xinyuan Wang, Bowen Wang, Dunjie Lu): Provides open datasets and grounding foundations for desktop and web computer-use agents.
- **`[2603.04384]` (2026-03-04) AgentIR** — *AgentIR: Reasoning-Aware Retrieval for Deep Research Agents* (Zijian Chen, Xueguang Ma, Shengyao Zhuang): Incorporates agent reasoning traces into document retrieval for multi-hop search.
