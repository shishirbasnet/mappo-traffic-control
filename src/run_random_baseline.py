"""
Day 1 smoke test: random-action control on the 4x4 RESCO grid.
Verifies SUMO + TraCI + SUMO-RL + PettingZoo wiring. NOT a trained controller.
"""
from pathlib import Path
import csv
import sumo_rl

PROJECT_ROOT = Path(__file__).resolve().parents[1]
NET_DIR = PROJECT_ROOT / "third_party" / "sumo-rl" / "sumo_rl" / "nets" / "RESCO" / "grid4x4"
NET_FILE = NET_DIR / "grid4x4.net.xml"
ROUTE_FILE = NET_DIR / "grid4x4_1.rou.xml"

OUTPUT_DIR = PROJECT_ROOT / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
CSV_FILE = OUTPUT_DIR / "day1_random_baseline.csv"


def main():
    if not NET_FILE.exists():
        raise FileNotFoundError(f"Network not found: {NET_FILE}")
    if not ROUTE_FILE.exists():
        raise FileNotFoundError(f"Routes not found: {ROUTE_FILE}")

    print(f"Net:   {NET_FILE}")
    print(f"Route: {ROUTE_FILE}")

    env = sumo_rl.parallel_env(
        net_file=str(NET_FILE),
        route_file=str(ROUTE_FILE),
        use_gui=True,
        num_seconds=300,
        delta_time=5,
        reward_fn="diff-waiting-time",
    )

    obs, infos = env.reset(seed=42)
    print(f"Agents initialized: {len(env.agents)}")
    print(f"First 5 agent IDs: {env.agents[:5]}")
    first_agent = env.agents[0]
    print(f"obs shape for {first_agent}: {obs[first_agent].shape}")
    print(f"action space: {env.action_space(first_agent)}")

    rows = []
    step = 0
    total_reward = {a: 0.0 for a in env.agents}

    while env.agents:
        actions = {a: env.action_space(a).sample() for a in env.agents}
        obs, rewards, terminations, truncations, infos = env.step(actions)
        step += 1
        for a, r in rewards.items():
            total_reward[a] += r
        if rewards:
            rows.append({"step": step, "sim_time_s": step * 5,
                         "mean_reward": sum(rewards.values()) / len(rewards)})
        # stop at first agent termination (they terminate together in SUMO-RL)
        if terminations.get(first_agent, False) or truncations.get(first_agent, False):
            break

    env.close()

    with CSV_FILE.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["step", "sim_time_s", "mean_reward"])
        w.writeheader(); w.writerows(rows)

    print(f"\nSteps: {step} | rows logged: {len(rows)}")
    print(f"CSV: {CSV_FILE}")
    print("Cumulative reward (random policy, sanity only):")
    for a in sorted(total_reward)[:5]:
        print(f"  {a}: {total_reward[a]:.2f}")


if __name__ == "__main__":
    main()