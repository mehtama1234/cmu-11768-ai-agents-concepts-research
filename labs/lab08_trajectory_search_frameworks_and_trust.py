"""Lab 08: Pass@k Verifier Ceiling & Generation-Verification Review Queue Saturation (CMU 11-768 L14-L22)."""
from __future__ import annotations


def simulate() -> dict:
    p = 0.20  # single-attempt solve probability
    q = 0.90  # verifier true accept rate
    r = 0.15  # verifier false accept rate
    k = 64

    oracle_pass_at_64 = round(1.0 - (1.0 - p) ** k, 3)
    p_any_acc = 1.0 - (1.0 - (p * q + (1 - p) * r)) ** k
    bayes_ceiling = (p * q) / (p * q + (1 - p) * r)
    verifier_selected_at_64 = round(p_any_acc * bayes_ceiling, 3)

    # Human review queue saturation: 40 unclarified 800-line PRs/day vs 12 clarified 150-line verified PRs/day
    # Reviewer budget: 240 minutes/day
    budget_min = 240
    bloated_pr_min = 25
    scoped_verified_pr_min = 8
    bloated_reviewed = budget_min // bloated_pr_min  # 9 of 40 -> 31 backlog/day
    scoped_reviewed = min(12, budget_min // scoped_verified_pr_min)  # all 12 cleared!

    return {
        "lab_id": "lab08_trajectory_search_frameworks_and_trust",
        "topic": "trajectory-search-frameworks-and-trust",
        "fundamental_limit": "feedback_or_delay",
        "metrics": {
            "oracle_pass_at_64": oracle_pass_at_64,
            "verifier_selected_at_64": verifier_selected_at_64,
            "asymptotic_verifier_ceiling": round(bayes_ceiling, 3),
            "bloated_prs_cleared_per_day": bloated_reviewed,
            "bloated_prs_backlog_per_day": 40 - bloated_reviewed,
            "scoped_verified_prs_cleared_per_day": scoped_reviewed,
            "scoped_verified_backlog_per_day": 12 - scoped_reviewed,
        },
        "takeaway": (
            f"At k=64, oracle Pass@64 reaches {oracle_pass_at_64} while a 15%-FPR verifier caps selection at "
            f"{verifier_selected_at_64} (ceiling {round(bayes_ceiling, 3)}); similarly, dumping 40 bloated PRs/day "
            f"creates a {40 - bloated_reviewed}-PR daily backlog whereas 12 clarified, test-verified PRs clear with 0 backlog."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
