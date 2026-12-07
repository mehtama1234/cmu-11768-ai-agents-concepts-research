# cmu-11768-ai-agents-concepts-research — Collection: research-vision

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-07`) | Files: 5

## Source: `research/vision/CODEX-HANDOFF-SPEC.md`

# Codex Engineering Handoff Specification: Building the 4-Plane Agent OS

Use this document as the **direct build specification** when handing off implementation to Codex (or an engineering team). Every module maps 1-to-1 to the verified first-principles mechanisms in this repository.

---

## 1. Target Monorepo Layout

```text
agent-os-platform/
├── pyproject.toml                   # Python 3.12, uv, FastAPI, Pydantic v2, SQLAlchemy 2, pytest
├── package.json                     # pnpm workspace (Next.js / Vite + React 19 + TypeScript + Tailwind)
├── docker-compose.yml               # Postgres 16 + Redis + API + Frontend
├── packages/
│   ├── core/                        # Shared Pydantic schemas (Run, TITOTurn, Skill, Policy, EvalResult)
│   ├── plane1_execution/
│   │   ├── prompt_compiler.py       # Immutable prefix + KV-cache tracker + 6k pinned-rule compaction
│   │   ├── skill_registry.py        # Progressive SKILL.md YAML loader + invoke_skill + trigger tests
│   │   ├── tool_dispatch.py         # Parallel async tool calls + recoverable error observations
│   │   ├── security_proxy.py        # Least-privilege credential proxy + deterministic policy caps
│   │   ├── runtime_monitor.py       # Rule-based + fast model-based tool-call/result monitor
│   │   └── sandbox_adapter.py       # Local Docker / Modal ephemeral sandbox interface
│   ├── plane2_verification/
│   │   ├── tito_store.py            # Exact token_ids + sampling_logprobs + action_loss_mask logger
│   │   ├── macro_mcc.py             # Terminal-exclusion multi-family MCC scorer + support flags
│   │   ├── distillation.py          # Pass@k tracker, Parallel-Distill-Refine (PDR), RTV selector
│   │   └── verifier_cages/          # Vertical verifier plugins (coding_cage, ops_cage, cite_cage)
│   ├── plane3_flywheel/
│   │   ├── harness_optimizer.py     # Fast loop: proposer agent editing SKILL.md/harness gated by MCC
│   │   ├── sequence_stitcher.py     # extension_suffix + stitch_trajectory (TITO parity)
│   │   ├── advantages.py            # REINFORCE vs. GRPO group-relative advantages + zero-var guard
│   │   └── async_grpo_trainer.py    # Producer-consumer queue, staleness<=4 filter, IS weights
│   └── products/
│       ├── forgeproof/              # Product 1: Localize-Reproduce-Diff-Verify + PR Proof Bundle
│       ├── vaultops/                # Product 2: API-first + Hybrid DOM/Visual CUA + Dry-Run Sim
│       ├── citedesk/                # Product 3: Multi-hop retrieval + Claim-to-Span SHA-256 Verifier
│       └── scottystudio/            # Product 4: TITO Proxy SDK + Eval/Ablation + RL Job Runner
├── apps/
│   ├── api/                         # FastAPI app (REST + SSE /v1/runs/{id}/stream + /v1/proxy/execute)
│   └── web/                         # React 19 + TS Post-IDE Supervision UI (4 product workspaces)
└── tests/
    ├── unit/                        # Offline zero-GPU pytest suite for every invariant below
    ├── integration/                 # FastAPI SSE + Proxy + Verifier Cage integration tests
    └── e2e/                         # Playwright desktop+mobile E2E tests for all 4 workspaces
```

---

## 2. Phased Implementation Plan (Strict Build Order)

### Phase 0 — Contracts, Database & Mock Inference Harness (Days 1–2)
- Define Pydantic v2 schemas in `packages/core/` matching `SYSTEM-DESIGN-BACKEND.md` (`AgentRun`, `TITOTurn`, `CredentialPolicy`, `Skill`, `EvalRun`, `RLJob`).
- Implement `MockPolicy` (zero API cost, deterministic token IDs & logprobs) so **100% of unit and integration tests run offline without GPUs or paid keys**.

### Phase 1 — Plane 1: Execution, Context Economics & Security (Days 3–6)
- Build `prompt_compiler.py`: enforce byte-identical leading prefix (assert zero dynamic timestamps in header) + `maybe_compact_context` at `6,000` tokens preserving pinned rules and latest step verbatim.
- Build `skill_registry.py`: discover `SKILL.md` folders, inject YAML `name`+`description` only, load body on `invoke_skill`.
- Build `security_proxy.py` + `runtime_monitor.py`: zero raw secrets in sandbox; enforce deterministic JSON caps (e.g., `max_amount_cents: 5000`, read-only SQL AST check, immutable test-file lock) and emit `pause_approval` / `block`.

### Phase 2 — Plane 2: TITO Store, Macro-MCC Eval & Distillation (Days 7–10)
- Build `tito_store.py`: persist exact `prompt_token_ids`, `output_token_ids`, `sampling_logprobs`, `action_loss_mask`, and `extends_prev_turn`.
- Build `macro_mcc.py`: exact terminal-exclusion `macro

## Source: `research/vision/PLATFORM-NORTH-STAR.md`

# Platform North Star: Multi-Product Agent OS Company Vision

> **Company Thesis:** *Model intelligence commoditizes every 6 months; **containment, verification, TITO trace data, and human-trust ergonomics** compound forever.*

## 1. Why Single-Vertical Agent Wrappers Die — And Why a 4-Plane Substrate Wins
Most AI agent startups build a thin prompt scaffold around a frontier LLM API for one vertical. Six months later, the foundation lab absorbs that scaffold's tricks into model weights (*Neubig's Harness-to-Weights rule*, CMU 11-768 L1), and the wrapper's moat evaporates.

A **Multi-Product Agent Company** wins by inverting the architecture:
- Build **one durable 4-Plane Agent OS Substrate** grounded in the **6 Fundamental Limits** (`boundary_constraint`, `waiting_or_movement`, `incentive_or_proxy_gap`, `information`, `sample_support`, `feedback_or_delay`).
- Launch **four flagship vertical products** on top of that single substrate, where each vertical plugs in only two domain-specific adapters:
  1. **A Scoped Action Space & Sandbox Runtime** (tools, APIs, containers, credential scopes).
  2. **An Immutable Domain Verifier Cage** (tests, schema checks, policy monitors, citation grounders).
- Every user session across all 4 products feeds **Token-In Token-Out (TITO) verified trajectories** back into the shared Eval & RL Flywheel—making every product faster, safer, and cheaper over time.

## 2. The 4-Plane Agent OS Architecture

```text
================================================================================
                     FOUR NORTH-STAR VERTICAL PRODUCTS
  [1. Verified Software Factory]      [2. Safe Enterprise Ops / CUA]
  [3. Evidence-Pinned Research Desk]  [4. Agent Eval & RL Flywheel Studio]
================================================================================
              | (Domain Action Adapter)          | (Domain Verifier Cage)
              v                                  v
================================================================================
                        SHARED AGENT OS SUBSTRATE
--------------------------------------------------------------------------------
PLANE 4 · POST-IDE TRUST & DELEGATION SURFACE        [Limit: information / delay]
  • Plan-First Ambiguity Clarification Drawer (ask 1 question before 20 turns)
  • Scoped Diff / Action Preview + Attached Verification Proof Bundles
  • Real-Time SSE Trajectory Stream + Interactive Human Approval Interrupts
--------------------------------------------------------------------------------
PLANE 3 · SELF-IMPROVING FLYWHEEL                    [Limit: feedback / support]
  • Fast Loop (Minutes): Proposer-Agent Harness & SKILL.md Optimizer + Regression Gate
  • Slow Loop (Weeks):   TITO Traces -> Action-Masked SFT -> Bounded-Staleness Async GRPO
  • Model-Upgrade Pruning: Auto-ablate old harness patches when base models upgrade
--------------------------------------------------------------------------------
PLANE 2 · VERIFICATION, EVAL & TITO TRACE PLANE      [Limit: incentive_or_proxy_gap]
  • Immutable TITO Trajectory Store (exact token IDs, logprobs, tool I/O, diffs)
  • Error-Family Macro-MCC Calibrated Judges (terminal exclusion; 0.000 on rubber-stamps)
  • Test-Time Distillation Engine (Pass@k + Parallel-Distill-Refine + RTV)
--------------------------------------------------------------------------------
PLANE 1 · EXECUTION, CONTEXT & SECURITY PLANE        [Limit: boundary / waiting]
  • Ephemeral MicroVM / Container Sandboxes (Modal / Firecracker / Docker)
  • Least-Privilege Credential Proxy (zero raw secrets inside agent containers)
  • Deterministic + Model-Based Runtime Tool-Call & Result Monitor
  • KV-Cache-Stable Prompt Compiler + Pinned-Rule Compaction + Progressive SKILL.md
================================================================================
```

## 3. How the Four Products Reinforce Each Other (The Multi-Product Flywheel)
1. **Product 1 (Software Factory)** and **Product 2 (Enterprise Ops)** generate high-volume, high-stakes production trajectories with hard deterministic verifiers (`pytest`, SQL/API schemas, financial caps).
2. **Product 3 (Deep Research Desk)** battles open-ended verification (`information` limit), pushing Plane 2's citation-grounding and PDR/RTV distillation engines to frontier quality.
3. **Product 4 (Eval & RL Flywheel Studio)** starts as our internal platform powering Products 1–3, then ships externally as the **"picks and shovels"** developer platform—mo

## Source: `research/vision/PRODUCT-PORTFOLIO.md`

# Multi-Product Portfolio: Four North-Star Products on One Agent OS

Each product below is built strictly as a **thin vertical configuration** on top of the shared 4-Plane Agent OS Substrate (`PLATFORM-NORTH-STAR.md`). All four share Plane 1 (Sandbox + Cred Proxy + KV-Compiler + Skills), Plane 2 (TITO Store + Macro-MCC Eval), Plane 3 (Fast Harness Opt + Slow Async GRPO), and Plane 4 (Post-IDE Supervision UI).

---

## Product 1 · **ForgeProof** — Verified Software Factory *(Coding Vertical)*
- **Target Buyer:** VP Engineering & Platform Teams at 50–2,000 engineer companies drowning in AI-generated PR review overload.
- **Core Pain Solved:** Generation-verification asymmetry (*"Generation is cheap"*, L22) — coding agents open massive unverified PRs that burn out senior reviewers (`lab08`: 40 bloated PRs/day creates a 31-PR daily backlog).
- **Domain Action Adapter:** Ephemeral repo sandbox (Modal/Docker), AST/ripgrep search, search-replace diff editor (never blind full-file rewrites), immutable test runner.
- **Domain Verifier Cage:** Locked `FAIL_TO_PASS` test harness (agent cannot edit grading tests), static type/lint checks, Authority-Map ADR conflict linter, and minimal-diff budget gate.
- **Post-IDE UX Differentiator:** **PR Proof Bundle** — every PR arrives with (1) the exact reproduction test that failed before the patch, (2) the minimal diff, (3) green execution trace, and (4) a 3-bullet human verification checklist.
- **Compounding Moat:** Repo-specific `SKILL.md` induction (auto-pruned via regression checks) + private TITO coding trajectories graduated into fast, cheap repo-specialized LoRA weights via Async GRPO.
- **90-Day MVP Wedge:** Automated bug-fix & dependency-upgrade PR factory on GitHub with locked reproduction tests and <150-line diff enforcement.
- **Kill Criteria:** Kill if merged-PR reviewer time is not reduced by >=40% vs. baseline Copilot/Claude Code PRs, or if test-tampering/escaped-defect rate exceeds 2%.

---

## Product 2 · **VaultOps** — Safe Enterprise Operations & Computer-Use Agent *(API + GUI Vertical)*
- **Target Buyer:** FinOps, RevOps, IT Ops, and Customer Support Operations leaders who cannot deploy autonomous agents due to security and compliance risk.
- **Core Pain Solved:** Prompt rules fail under compaction/injection (`L1`, `L13` OpenClaw deletion & cyber-escape), and pixel-only GUI agents misclick under dynamic layout shifts (`L7`, `lab04`).
- **Domain Action Adapter:** API-first typed tool registry (MCP / REST) with **hybrid Visual + Accessibility/DOM fallback** only for legacy portals lacking APIs; deterministic workflow graphs for fixed steps (`L15`) + open loops only for exceptions.
- **Domain Verifier Cage:** **Least-Privilege Credential Proxy** (hard deterministic policy caps outside the container—e.g., max \$50 refund, read-only SQL roles), **Runtime Tool-Call Monitor** pausing anomalous writes, and **Reversible Dry-Run Simulator** before irreversible commits (`L21`).
- **Post-IDE UX Differentiator:** **One-Click Risk-Tiered Approval Queue** — low-risk read/draft actions auto-execute; medium/high-risk mutations pause with exact before/after state diff and policy-check badge.
- **Compounding Moat:** Enterprise-grade audit trails, pre-built deterministic policy proxies for top SaaS tools (Stripe, Salesforce, Jira, Zendesk, NetSuite), and zero-secret container compliance.
- **90-Day MVP Wedge:** Support refund & billing-reconciliation agent with hard proxy dollar caps, hybrid browser fallback for legacy ERP portals, and full audit logs.
- **Kill Criteria:** Kill if unsafe policy-escape rate in red-team prompt-injection suites exceeds 0.5%, or if false-alarm approval interrupts exceed 15% of routine tickets.

---

## Product 3 · **CiteDesk** — Evidence-Pinned Deep Research & Intelligence Analyst *(Research Vertical)*
- **Target Buyer:** Investment analysts, pharma/patent researchers, technical strategy teams, and enterprise R&D desks.
- **Core Pain Solved:** Single-shot RAG misses cross-referenced exhibits (`L10`, `lab04`: 30.3% single-hop vs. 90.0% multi-hop recall) and hallucinates unsupported claims; noisy judges plateau best-of-N (`L20`, `lab08`).
- **Domain Action Adapter:** Multi-hop search orchestrator over private encrypted vector/BM25 stores + live domain APIs (SEC EDGAR, arXiv, PubMed, USPTO, web), with sub-agent context isolation for deep document reads (`L3`).
- **Domain Verifier Cage:** **Claim-to-Span Citation Verifier** (every quantitative or factual claim 

## Source: `research/vision/SYSTEM-DESIGN-BACKEND.md`

# Backend System Design: 4-Plane Agent OS Platform

This document specifies the build-ready backend architecture powering all four products (`ForgeProof`, `VaultOps`, `CiteDesk`, `ScottyStudio`) from a single modular Python 3.12 + FastAPI + Postgres/ClickHouse/Object-Store + MicroVM codebase.

---

## 1. Service Topology & Responsibility Boundaries

```text
Clients (Web UI / CLI / GitHub App / Slack)
   │  HTTPS + SSE / WebSocket
   ▼
[API Gateway & Auth Service]  (JWT/OAuth, RBAC, Tenant Isolation, Rate Limits)
   ├──► [Plane 1: Orchestrator & Prompt Compiler]
   │       ├── KV-Cache-Stable Prompt Compiler (immutable prefix + pinned rules + tail log)
   │       ├── Progressive SKILL.md Registry (YAML metadata only until invoke_skill)
   │       ├── Compaction Engine (6k-token threshold, pinned header + latest step verbatim)
   │       ├── Runtime Tool-Call Monitor (deterministic policy engine + fast safety model)
   │       └── Least-Privilege Credential Proxy (holds Vault/KMS secrets; enforces hard caps)
   │               └──► [Ephemeral Sandbox Pool] (Modal / Firecracker / Docker; zero raw secrets)
   │
   ├──► [Plane 2: TITO Trace Store & Eval Engine]
   │       ├── TITO Ingestion Pipeline (exact token_ids, sampling logprobs, action masks)
   │       ├── Terminal-Exclusion Macro-MCC Scorer (4+ error families; 0.000 on rubber-stamps)
   │       └── Test-Time Distillation Engine (Pass@k, PDR summary distiller, RTV tournament)
   │
   └──► [Plane 3: Self-Improving Flywheel Service]
           ├── Fast Loop: Proposer-Agent Harness & SKILL.md Optimizer (gated by held-out MCC)
           └── Slow Loop: Sequence-Extension Stitcher -> Action-Masked SFT -> Async GRPO
                          (Tinker/SkyRL-compatible worker queue; staleness <= 4 + IS weights)
```

---

## 2. Core Data Model (Postgres + Object Store / ClickHouse)

### 2.1 Relational Tables (Postgres — System of Record)
```sql
CREATE TABLE tenants (
  tenant_id       UUID PRIMARY KEY,
  name            TEXT NOT NULL,
  plan_tier       TEXT NOT NULL CHECK (plan_tier IN ('starter','pro','enterprise')),
  created_at      TIMESTAMPTZ DEFAULT now()
);

CREATE TABLE agent_runs (
  run_id          UUID PRIMARY KEY,
  tenant_id       UUID NOT NULL REFERENCES tenants(tenant_id),
  product         TEXT NOT NULL CHECK (product IN ('forgeproof','vaultops','citedesk','scottystudio')),
  status          TEXT NOT NULL CHECK (status IN (
                    'clarifying','planning','running','awaiting_approval',
                    'verifying','succeeded','failed','blocked_by_monitor'
                  )),
  model_id        TEXT NOT NULL,
  harness_version TEXT NOT NULL,
  pinned_rules_sha256 CHAR(64) NOT NULL,
  kv_cache_hit_ratio  REAL,
  total_tokens_in     INTEGER DEFAULT 0,
  total_tokens_out    INTEGER DEFAULT 0,
  compaction_count    INTEGER DEFAULT 0,
  proof_bundle_uri    TEXT,
  created_at      TIMESTAMPTZ DEFAULT now(),
  completed_at    TIMESTAMPTZ
);

-- Plane 2: Token-In, Token-Out (TITO) exact trajectory storage (NEVER string-only)
CREATE TABLE tito_turns (
  turn_id            UUID PRIMARY KEY,
  run_id             UUID NOT NULL REFERENCES agent_runs(run_id),
  turn_index         INTEGER NOT NULL,
  policy_version     INTEGER NOT NULL,
  prompt_token_ids   JSONB NOT NULL,      -- exact int[] sent to inference engine
  output_token_ids   JSONB NOT NULL,      -- exact int[] sampled from inference engine
  sampling_logprobs  JSONB NOT NULL,      -- exact float[] aligned to output_token_ids
  action_loss_mask   JSONB NOT NULL,      -- 1 for assistant tokens, 0 for observations
  extends_prev_turn  BOOLEAN NOT NULL,    -- true iff sequence-extension property holds
  tool_calls         JSONB NOT NULL DEFAULT '[]',
  tool_observations  JSONB NOT NULL DEFAULT '[]',
  monitor_verdict    TEXT NOT NULL CHECK (monitor_verdict IN ('allow','pause_approval','block')),
  created_at         TIMESTAMPTZ DEFAULT now(),
  UNIQUE (run_id, turn_index)
);

-- Plane 1: Least-Privilege Credential Grants (secrets never leave proxy)
CREATE TABLE credential_policies (
  policy_id       UUID PRIMARY KEY,
  tenant_id       UUID NOT NULL REFERENCES tenants(tenant_id),
  connector       TEXT NOT NULL,          -- e.g., 'stripe', 'postgres', 'github'
  allowed_actions JSONB NOT NULL,         -- e.g., ["refund.create"]
  deterministic_caps JSONB NOT NULL,      -- e.g., {"max_amount_cents": 5000, "read_only": true}
  require_approval_above JSONB,           -- triggers Plane 4 human interrupt

## Source: `research/vision/SYSTEM-DESIGN-FRONTEND.md`

# Frontend & UX System Design: Post-IDE Async Supervision Surface

> **UX North Star:** *"Generation is cheap; human verification is scarce."* (CMU 11-768 L14, L19, L22).
> Every screen is engineered to **minimize human verification seconds per decision** across all 4 vertical products—never dumping walls of raw chat text or 800-line unverified diffs.

---

## 1. Shared Design System & Information Architecture

Built with **React 19 + TypeScript + Vite (or Next.js App Router) + Tailwind CSS + TanStack Query + EventSource (SSE)**, organized around **one unified shell** with 4 product workspaces sharing the same core supervision primitives:

```text
┌──────────────────────────────────────────────────────────────────────────────┐
│ Top Bar: [Agent OS Logo]  Workspace Switcher:                                │
│   [1. ForgeProof] [2. VaultOps] [3. CiteDesk] [4. ScottyStudio]  [Theme/Org] │
├────────────────────┬─────────────────────────────────────────────────────────┤
│ Left Rail          │ Main Supervision Canvas (Context-Aware by Run State)    │
│ • Active Runs      │                                                         │
│   (live badges:    │  State 1: CLARIFYING   -> Ambiguity Clarification Card  │
│    Needs Approval, │  State 2: PLANNING     -> Revisable Plan Proposal + DAG │
│    Verifying,      │  State 3: RUNNING      -> Live SSE Trace + KV/Cost Bar  │
│    Proof Ready)    │  State 4: PAUSED       -> Risk-Tiered Approval Modal    │
│ • Skill Catalog    │  State 5: VERIFIED     -> Proof Bundle & 1-Click Merge  │
│ • Eval Suites      │                                                         │
│ • RL Flywheel      │                                                         │
└────────────────────┴─────────────────────────────────────────────────────────┘
```

---

## 2. The 6 Shared Post-IDE Supervision Components (`packages/ui/`)

### 2.1 `<ClarificationDrawer />` *(Plane 4 — Pragmatic Ambiguity Gate)*
- Triggered when the agent detects underspecified requirements before burning 20 turns.
- Shows **at most 3 crisp multiple-choice / short-input questions** with a default recommended option and an explicit *"Why asking now saves ~15 turns"* note.
- Submitting calls `POST /v1/runs/{run_id}/clarify` and transitions the run cleanly into `planning`.

### 2.2 `<LiveTraceStream />` *(Plane 1 & 2 — Real-Time SSE Trajectory Viewer)*
- Consumes `GET /v1/runs/{run_id}/stream` via `EventSource` with automatic reconnect and last-event-ID replay.
- Displays a **compact timeline of structured turns** (never raw JSON dumps):
  - **Header Telemetry Pill Strip:** Live `KV-Cache Hit %`, `Active Context Tokens / 6,000 Compaction Bar`, `Loaded Skills (1–3 max)`, and `Total Cost ($)`.
  - **Compaction Event Marker:** Visually highlights when `compact_context()` fired and displays the **Pinned Rules Lock Badge** proving standing constraints survived verbatim.
  - **Expandable TITO Inspector:** Toggle to inspect exact `token_ids`, `extends_prev_turn` badge (green = stitched, amber = split), and `action_loss_mask` shading.

### 2.3 `<ApprovalInterruptModal />` *(Plane 1 — Runtime Monitor & Proxy Gate)*
- Pops immediately when `monitor_verdict == "pause_approval"` (e.g., VaultOps refund > \$50, ForgeProof schema migration, CiteDesk external API call).
- Shows:
  1. **Exact Action & Deterministic Policy Check** (e.g., `stripe.refund.create($120)` — exceeds auto-cap `$50`).
  2. **Reversible Dry-Run / Before-After State Diff** (never an opaque tool name).
  3. **Monitor Reasoning & Risk Score** (rule triggered or model-monitor flag).
  4. **3 Actions:** `Approve Once` · `Edit Parameters` · `Block & Teach Rule` (creates a draft `SKILL.md` / policy rule).

### 2.4 `<ProofBundleViewer />` *(Plane 2 & 4 — Verification-First Deliverable)*
Tailored per vertical product, always structured around **proof before prose**:
- **ForgeProof (Coding):** Split view — Left: **Locked Reproduction Test** (`FAIL → PASS` log) + Authority-Map lint status; Right: **Minimal Scoped Diff** (<150 lines) + 3-bullet human verification checklist + `Approve & Merge PR`.
- **VaultOps (Enterprise Ops):** Action Audit Timeline + Credential Proxy Badge (*"Zero raw secrets exposed to sandbox"*) + Before/After SaaS state diff + Hybrid GUI screenshot with highlighted DOM selector bounding box.
- **CiteDesk (Deep Research):** Split-Pane Evidence Dossier — Left: Claim-numbered intelligence memo; Right: **Pinned Primary Source Viewer** (exact SEC filing / arXiv paper span + SHA-2
