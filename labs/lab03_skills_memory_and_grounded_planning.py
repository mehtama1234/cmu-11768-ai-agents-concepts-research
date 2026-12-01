"""Lab 03: Progressive-Disclosure SKILL.md & Affordance-Grounded Replanning (CMU 11-768 L4-L5, A1 Part 1.4)."""
from __future__ import annotations

import random


def simulate() -> dict:
    catalog_size = 20
    meta_toks = 35
    body_toks = 650
    eager_tokens = catalog_size * body_toks
    progressive_tokens = catalog_size * meta_toks + body_toks
    token_reduction_pct = round((1 - progressive_tokens / eager_tokens) * 100, 1)

    # Open-loop 8-step plan vs affordance-checked replanning under 15% per-step state drift
    rng = random.Random(1176803)
    episodes = 300
    steps = 8
    open_loop_ok = 0
    grounded_ok = 0
    for _ in range(episodes):
        ol_fail = False
        gr_fail = False
        for _ in range(steps):
            drift = rng.random() < 0.15
            if drift:
                ol_fail = True
                # Affordance check catches drift and replans successfully 88% of the time
                if rng.random() > 0.88:
                    gr_fail = True
        if not ol_fail:
            open_loop_ok += 1
        if not gr_fail:
            grounded_ok += 1

    return {
        "lab_id": "lab03_skills_memory_and_grounded_planning",
        "topic": "skills-memory-and-grounded-planning",
        "fundamental_limit": "sample_support",
        "metrics": {
            "catalog_20_eager_tokens": eager_tokens,
            "catalog_20_progressive_tokens": progressive_tokens,
            "prompt_token_reduction_pct": token_reduction_pct,
            "open_loop_8step_success_pct": round(open_loop_ok / episodes * 100, 1),
            "affordance_replanned_success_pct": round(grounded_ok / episodes * 100, 1),
        },
        "takeaway": (
            f"Progressive disclosure cuts 20-skill prompt overhead by {token_reduction_pct}% ({eager_tokens} -> {progressive_tokens} tokens), "
            f"and affordance-checked replanning lifts 8-step task completion from "
            f"{round(open_loop_ok / episodes * 100, 1)}% to {round(grounded_ok / episodes * 100, 1)}% under state drift."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
