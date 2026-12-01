"""Lab 04: Vertical Domain Grounding — Diff+Test Coding, Hybrid GUI & Multi-Hop Research (CMU 11-768 L6, L7, L10)."""
from __future__ import annotations

import random


def simulate() -> dict:
    rng = random.Random(1176804)
    trials = 300

    # GUI: pixel-only click breaks whenever dynamic banner shifts layout (35% of pages)
    pixel_ok = 0
    hybrid_ok = 0
    for _ in range(trials):
        shifted = rng.random() < 0.35
        if not shifted:
            pixel_ok += 1
        # Hybrid pixel + DOM selector survives layout shifts (94% success)
        if rng.random() < 0.94:
            hybrid_ok += 1

    # Deep Research: 2-hop question where 70% of answers require a cross-referenced term found in hop 1
    single_hop_ok = 0
    multi_hop_ok = 0
    for _ in range(trials):
        needs_hop2 = rng.random() < 0.70
        if not needs_hop2:
            single_hop_ok += 1
            multi_hop_ok += 1
        else:
            if rng.random() < 0.85:
                multi_hop_ok += 1

    return {
        "lab_id": "lab04_coding_gui_and_deep_research_domains",
        "topic": "coding-gui-and-deep-research-domains",
        "fundamental_limit": "information",
        "metrics": {
            "trials": trials,
            "gui_pixel_only_click_pct": round(pixel_ok / trials * 100, 1),
            "gui_hybrid_dom_click_pct": round(hybrid_ok / trials * 100, 1),
            "research_single_hop_recall_pct": round(single_hop_ok / trials * 100, 1),
            "research_multi_hop_recall_pct": round(multi_hop_ok / trials * 100, 1),
        },
        "takeaway": (
            f"Hybrid DOM+visual grounding lifts GUI click success from {round(pixel_ok / trials * 100, 1)}% to "
            f"{round(hybrid_ok / trials * 100, 1)}% under layout shifts, and multi-hop search lifts cross-referenced recall "
            f"from {round(single_hop_ok / trials * 100, 1)}% to {round(multi_hop_ok / trials * 100, 1)}%."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
