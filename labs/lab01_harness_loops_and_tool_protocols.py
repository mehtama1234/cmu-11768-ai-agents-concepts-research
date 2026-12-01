"""Lab 01: Harness Loops, Constrained Tool Decoding & Recoverable Error Observations (CMU 11-768 L1-L2, A1)."""
from __future__ import annotations

import random


def simulate() -> dict:
    rng = random.Random(1176801)
    episodes = 200
    turns_per_ep = 30
    p_syntax_err = 0.03
    p_semantic_err = 0.05

    crash_on_err_success = 0
    recoverable_masked_success = 0

    for _ in range(episodes):
        # Naive: no grammar mask, any syntax error crashes episode immediately
        crashed = False
        for _ in range(turns_per_ep):
            if rng.random() < p_syntax_err:
                crashed = True
                break
        if not crashed:
            crash_on_err_success += 1

        # Harness: PDA grammar mask eliminates syntax errors; semantic errors return observations and retry (90% recovery)
        failed = False
        for _ in range(turns_per_ep):
            if rng.random() < p_semantic_err:
                if rng.random() > 0.90:
                    failed = True
                    break
        if not failed:
            recoverable_masked_success += 1

    # CodeAct programmatic composition: 6 tool steps vs 1 sandboxed script turn
    seq_turns = 6
    codeact_turns = 1

    return {
        "lab_id": "lab01_harness_loops_and_tool_protocols",
        "topic": "harness-loops-and-tool-protocols",
        "fundamental_limit": "boundary_constraint",
        "metrics": {
            "episodes": episodes,
            "turns_per_episode": turns_per_ep,
            "unmasked_crash_completion_pct": round(crash_on_err_success / episodes * 100, 1),
            "pda_masked_recoverable_completion_pct": round(recoverable_masked_success / episodes * 100, 1),
            "codeact_roundtrip_reduction_x": round(seq_turns / codeact_turns, 1),
        },
        "takeaway": (
            f"Over {turns_per_ep}-turn episodes, a 3% unmasked parse error compounds into "
            f"{100 - round(crash_on_err_success / episodes * 100, 1)}% crashes, whereas PDA masking + recoverable error "
            f"observations lift completion to {round(recoverable_masked_success / episodes * 100, 1)}% and CodeAct cuts round-trips {seq_turns}x."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
