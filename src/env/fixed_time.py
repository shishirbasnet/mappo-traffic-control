"""
Baseline 1 — Fixed-time traffic signal control.

Each intersection cycles through its action space in fixed order
(action = step_index % n_actions), independent of observed traffic.
This is the deterministic baseline PPO and MAPPO are measured against.

Produces one CSV per seed with per-step system metrics.
"""
import sys
from pathlib import Path
import csv

import sumo_rl

# Add project root to import path so `paths` can be imported from anywhere in src/
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from paths import RESCO_NETS, OUTPUT_DIR

GRID = "grid4x4"  # only regular grid in bundled RESCO nets
NET_DIR = RESCO_NETS / GRID
NET_FILE = NET_DIR / f"{GRID}.net.xml"
ROUTE_FILE = NET_DIR / f"{GRID}_1.rou.xml"

def run_seed(seed: int, num_seconds: int = 300, delta_time: int = 5):
    env = sumo_rl.parallel_env(
        net_file=str(NET_FILE),
        route_file=str(ROUTE_FILE),
        use_gui=False,
        num_seconds=num_seconds,
        delta_time=delta_time,
        reward_fn="diff-waiting-time",
    )
    obs, infos = env.reset(seed=seed)
    n_actions = env.action_space(env.agents[0]).n
    first = env.agents[0]

    rows = []
    step = 0
    while env.agents:
        phase = step % n_actions            # fixed-time rotation
        actions = {a: phase for a in env.agents}
        obs, rewards, terminations, truncations, infos = env.step(actions)
        step += 1

        # system_* keys are global — read once from any agent's info dict
        info = infos[first]
        rows.append({
            "step": step,
            "sim_time_s": step * delta_time,
            "phase": phase,
            "system_mean_waiting_time": float(info["system_mean_waiting_time"]),
            "system_total_stopped":    int(info["system_total_stopped"]),
            "system_mean_speed":       float(info["system_mean_speed"]),
            "system_total_arrived":    int(info["system_total_arrived"]),
            "system_total_departed":   int(info["system_total_departed"]),
            "mean_reward":             float(sum(rewards.values()) / len(rewards)),
        })

        if terminations.get(first, False) or truncations.get(first, False):
            break

    env.close()

    out = OUTPUT_DIR / f"fixedtime_{GRID}_seed{seed}.csv"
    with out.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    def episode_mean(key):
        vals = [r[key] for r in rows]
        return sum(vals) / len(vals) if vals else float("nan")

    last = rows[-1]
    print(f"[seed {seed}] steps={step} | "
          f"avg_wait={episode_mean('system_mean_waiting_time'):.2f} | "
          f"avg_stopped={episode_mean('system_total_stopped'):.2f} | "
          f"avg_speed={episode_mean('system_mean_speed'):.3f} | "
          f"arrived_total={last['system_total_arrived']} | "
          f"departed_total={last['system_total_departed']}")
    return out


if __name__ == "__main__":
    for s in (42, 43, 44):
        run_seed(s)
    print(f"\nDone. 3 CSVs written to {OUTPUT_DIR}")