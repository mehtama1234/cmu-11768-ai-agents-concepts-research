"""Lab 05: Action-Masked Trajectory SFT & Group-Relative RL Advantages (CMU 11-768 L8, L9, L11, A3)."""
from __future__ import annotations


def simulate() -> dict:
    # Part A: Action-token ratio in a 10-turn coding trajectory (assistant 120 tok vs verbose stdout 680 tok)
    turns = 10
    action_tokens = turns * 120
    obs_tokens = turns * 680
    unmasked_obs_loss_share_pct = round(obs_tokens / (action_tokens + obs_tokens) * 100, 1)

    # Part B: Binary 0/1 REINFORCE vs GRPO group centering (G=8) on a 25% solve-rate task
    rewards = [1, 1, 0, 0, 0, 0, 0, 0]
    mean_r = sum(rewards) / len(rewards)
    reinforce_neg_updates = sum(1 for r in rewards if r < 0)
    grpo_adv = [round(r - mean_r, 3) for r in rewards]
    grpo_neg_updates = sum(1 for a in grpo_adv if a < 0)

    # Part C: All-zero hard task (0/8 solve) -> zero variance
    hard_rewards = [0] * 8
    hard_grpo_abs_sum = sum(abs(r - (sum(hard_rewards) / len(hard_rewards))) for r in hard_rewards)

    return {
        "lab_id": "lab05_trajectory_sft_and_group_rl",
        "topic": "trajectory-sft-and-group-rl",
        "fundamental_limit": "incentive_or_proxy_gap",
        "metrics": {
            "unmasked_observation_loss_share_pct": unmasked_obs_loss_share_pct,
            "masked_observation_loss_share_pct": 0.0,
            "reinforce_negative_updates_on_failures": reinforce_neg_updates,
            "grpo_negative_updates_on_failures": grpo_neg_updates,
            "grpo_win_advantage": grpo_adv[0],
            "grpo_fail_advantage": grpo_adv[-1],
            "all_zero_group_total_gradient_signal": hard_grpo_abs_sum,
        },
        "takeaway": (
            f"Unmasked SFT wastes {unmasked_obs_loss_share_pct}% of token loss on uncontrollable stdout; "
            f"meanwhile raw 0/1 REINFORCE gives {reinforce_neg_updates} negative updates on 6 failures vs. "
            f"{grpo_neg_updates} negative updates ({grpo_adv[-1]}) under GRPO—until all-zero groups collapse signal to {hard_grpo_abs_sum}."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(simulate(), indent=2))
