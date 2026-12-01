"""Lab 02: Quadratic Context Growth, KV-Cache Prefix Stability & Pinned-Rule Compaction (CMU 11-768 L1, L3, A1 Part 2)."""
from __future__ import annotations


def simulate() -> dict:
    turns = 30
    sys_tokens = 1200
    per_turn = 450
    cache_discount = 0.10
    compact_limit = 6000

    uncached = 0.0
    ctx = sys_tokens
    for _ in range(turns):
        ctx += per_turn
        uncached += ctx

    cached = 0.0
    ctx = sys_tokens
    for t in range(turns):
        cached += (ctx + per_turn) if t == 0 else (ctx * cache_discount + per_turn)
        ctx += per_turn

    compacted = 0.0
    ctx = sys_tokens
    compactions = 0
    for t in range(turns):
        if ctx + per_turn > compact_limit:
            ctx = sys_tokens + 900
            compactions += 1
            compacted += ctx + per_turn
        else:
            compacted += (ctx + per_turn) if t == 0 else (ctx * cache_discount + per_turn)
        ctx += per_turn

    unpinned_survival = round((1.0 - 0.25) ** compactions, 3)

    return {
        "lab_id": "lab02_context_economics_and_compaction",
        "topic": "context-economics-and-compaction",
        "fundamental_limit": "waiting_or_movement",
        "metrics": {
            "turns": turns,
            "prefix_broken_billable_tokens": round(uncached),
            "stable_prefix_cached_tokens": round(cached),
            "compacted_6k_billable_tokens": round(compacted),
            "cache_savings_pct": round((1 - cached / uncached) * 100, 1),
            "compaction_events": compactions,
            "unpinned_rule_survival_prob": unpinned_survival,
            "pinned_rule_survival_prob": 1.0,
        },
        "takeaway": (
            f"Stable prefix caching cuts 30-turn billable tokens by {round((1 - cached / uncached) * 100, 1)}% "
            f"({round(uncached)} -> {round(cached)}), while pinning rules outside {compactions} compactions prevents "
            f"constraint survival from dropping to {unpinned_survival}."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
