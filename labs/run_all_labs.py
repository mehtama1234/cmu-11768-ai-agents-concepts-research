#!/usr/bin/env python3
"""Run all 8 deterministic Zero-GPU verification labs and write data/exports/lab-verification-results.json."""
from __future__ import annotations

import importlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

LAB_MODULES = [
    "labs.lab01_harness_loops_and_tool_protocols",
    "labs.lab02_context_economics_and_compaction",
    "labs.lab03_skills_memory_and_grounded_planning",
    "labs.lab04_coding_gui_and_deep_research_domains",
    "labs.lab05_trajectory_sft_and_group_rl",
    "labs.lab06_tito_sequence_extension_and_async_rl",
    "labs.lab07_agent_evals_sandboxing_and_monitoring",
    "labs.lab08_trajectory_search_frameworks_and_trust",
]

OUT_PATH = ROOT / "data" / "exports" / "lab-verification-results.json"


def main() -> int:
    results = []
    for mod_name in LAB_MODULES:
        mod = importlib.import_module(mod_name)
        res = mod.simulate()
        for key in ("lab_id", "topic", "fundamental_limit", "metrics", "takeaway"):
            assert key in res, f"{mod_name} missing required key {key!r}"
        results.append(res)
        print(f"[PASS] {res['lab_id']:48s} | {res['fundamental_limit']:22s} | {res['takeaway'][:80]}...")

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(json.dumps({
        "domain_id": "cmu-11768-ai-agents-concepts-research",
        "labs_passed": len(results),
        "labs_total": len(LAB_MODULES),
        "labs": results,
    }, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"\n8/8 Zero-GPU labs PASSED -> {OUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
