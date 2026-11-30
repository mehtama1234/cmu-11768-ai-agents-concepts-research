# Deep Research Agents: Iterative Search, Embeddings, and Grounded Synthesis

> **Review status:** `draft_awaiting_meaning_review` | **Claims allowed:** `false`

## Provenance

- **Packet ID:** `course_concept:deep_research_retrieval_synthesis`
- **Kind:** `course_concept`
- **Source:** `raw-material/slides/text/lecture-10-deep-research-agents.txt`
- **SHA-256:** `bc8314a82932835bfa40ddb5f7b3112edac0d3692ed70d06028a4ab865f3c00a`
- **Inspection scope:** `selected_sections_read`

## 5-Rung Why-Ladder

1. **What changed:** Deep research agents replace single-shot retrieval with multi-hop search loops over web APIs and domain-specific vector stores, issuing follow-up queries, checking source contradictions, and tying claims to retrieved passages.
2. **Why it helps:** Complex questions rarely live in one document; iterative query refinement fetches missing evidence revealed by earlier reads instead of forcing the model to guess from stale pretraining weights.
3. **Why that matters (`information` limit):** A model cannot synthesize facts it never retrieved; multi-step search expands the agent's evidence window to match the true information needed for an answer.
4. **Simple picture:** An investigative reporter reads one public filing, spots a subsidiary name she did not know existed, searches that new name, and footnotes every claim to the exact page she inspected.
5. **Disproof test:** If a single static search query retrieved all necessary evidence for multi-hop technical questions with zero hallucinated citations, iterative research loops would be redundant.

## MML Layer 1 — Everyday Words First

- **Everyday words:** `clues`, `search`, `follow`, `sources`, `proof`
- **Question & purpose:** Why does a single web search fail on hard research questions even when the answer is publicly online?
- **Plain answer:** On a hard question, you do not know the right search words until you read the first set of clues. A single search stops too early and forces guessing. Following new clues across several rounds gathers the sources needed to back every claim with proof.
- **Answer-changing condition:** If the underlying index is outdated, noisy, or biased, extra search rounds just collect more low-quality pages unless the agent filters sources.

## MML Layer 2 — Analogy, Boundary & Transfer

- **Familiar situation:** Tracing a family tree at a library where each census record reveals a new town name you have to look up next.
- **What the analogy does NOT preserve:** Library records are curated primary archives, whereas live web search mixes primary papers with SEO spam and AI-generated summaries that can echo each other's mistakes.
- **Unfamiliar transfer puzzle:** A financial research assistant embeds 10,000 SEC filings, runs one top-5 vector search per user question, and writes a 5-page memo. Analysts find it misses footnote debt tucked in a separate exhibit. Why?
- **Same mechanism:** Both hit the information limit: single-shot top-k retrieval cannot follow cross-references discovered inside the first retrieved document.

### Transfer Rubric

- **Strong:** Diagnoses the single-shot retrieval limit, proposes multi-hop query expansion to follow exhibit references, and requires citation grounding to exact filing sections.
- **Partial:** Suggests raising top-k from 5 to 20 without adding iterative follow-up queries for cross-referenced exhibits.
- **Misconception:** Assumes a bigger embedding model alone solves multi-hop cross-document lookup.

## MML Layer 3 — Precise Terms & Evidence

| Formal term | Everyday anchor |
|---|---|
| **Multi-Hop Deep Research Loop** | Iteratively searching, reading, identifying information gaps, and issuing refined follow-up queries before synthesizing a cited report. |
| **Dense Embedding / Vector Store** | Encoding documents offline into numeric vectors so semantic queries can retrieve relevant passages quickly. |

### Evidence Boundaries

- **Boundaries:** Multi-hop search increases latency and token cost and still fails if the corpus lacks the ground-truth document or contains poisoned sources.
- **Verification script:** `none`
- **Source spans:**
  - L10 slides (lecture-10-deep-research-agents.txt, Akari Asai, 124 pages): Deep research agent loops, domain-specific data stores, embedding foundations, and citation-grounded synthesis.
