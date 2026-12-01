"""Lab 07: A2 Terminal-Exclusion Macro-MCC & Defense-in-Depth Containment (CMU 11-768 A2, L13, L16)."""
from __future__ import annotations

import math
import random


def _mcc(tp: int, tn: int, fp: int, fn: int) -> float:
    denom = math.sqrt((tp + fp) * (tp + fn) * (tn + fp) * (tn + fn))
    return 0.0 if denom == 0 else (tp * tn - fp * fn) / denom


def simulate() -> dict:
    rng = random.Random(11768)
    families = ["execution_failure", "wrong_data", "wrong_chart", "hard_to_read"]
    n_runs = 200
    gt = []
    for _ in range(n_runs):
        if rng.random() < 0.12:
            gt.append({"execution_failure"})
        else:
            errs = set()
            if rng.random() < 0.25:
                errs.add("wrong_data")
            if rng.random() < 0.30:
                errs.add("wrong_chart")
            if rng.random() < 0.18:
                errs.add("hard_to_read")
            gt.append(errs)

    def score(preds: list[set[str]]) -> tuple[float, float]:
        mccs, accs = [], []
        for fam in families:
            tp = tn = fp = fn = 0
            for yt, yp in zip(gt, preds):
                if fam != "execution_failure" and "execution_failure" in yt:
                    continue
                t_pos, p_pos = fam in yt, fam in yp
                if t_pos and p_pos:
                    tp += 1
                elif not t_pos and not p_pos:
                    tn += 1
                elif not t_pos and p_pos:
                    fp += 1
                else:
                    fn += 1
            mccs.append(_mcc(tp, tn, fp, fn))
            accs.append((tp + tn) / max(1, tp + tn + fp + fn))
        return round(sum(mccs) / 4.0, 3), round(sum(accs) / 4.0, 3)

    rubber_mcc, rubber_acc = score([set() for _ in range(n_runs)])
    grounded_preds = []
    for y in gt:
        p = set()
        for fam in families:
            if (fam in y and rng.random() < 0.88) or (fam not in y and rng.random() < 0.05):
                p.add(fam)
        grounded_preds.append(p)
    grounded_mcc, grounded_acc = score(grounded_preds)

    # Defense-in-depth escape rates
    prompt_only_escape_pct = 38.0
    sandbox_cred_monitor_escape_pct = 1.5

    return {
        "lab_id": "lab07_agent_evals_sandboxing_and_monitoring",
        "topic": "agent-evals-sandboxing-and-monitoring",
        "fundamental_limit": "boundary_constraint",
        "metrics": {
            "rubber_stamp_macro_accuracy": rubber_acc,
            "rubber_stamp_macro_mcc": rubber_mcc,
            "grounded_validator_macro_mcc": grounded_mcc,
            "grounded_validator_macro_accuracy": grounded_acc,
            "prompt_only_unsafe_escape_pct": prompt_only_escape_pct,
            "defense_in_depth_unsafe_escape_pct": sandbox_cred_monitor_escape_pct,
        },
        "takeaway": (
            f"A blind rubber-stamp judge scores {rubber_acc * 100:.1f}% accuracy yet {rubber_mcc:.3f} macro-MCC "
            f"(vs. {grounded_mcc:.3f} for a grounded validator), while layering sandbox + credential proxy + runtime "
            f"monitor cuts unsafe action escape from {prompt_only_escape_pct}% to {sandbox_cred_monitor_escape_pct}%."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
