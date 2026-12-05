"""One-off: print info keys and sample values from one step on the 4x4 grid."""
from pathlib import Path
import sumo_rl

ROOT = Path(__file__).resolve().parents[1]
NET = ROOT / "third_party" / "sumo-rl" / "sumo_rl" / "nets" / "RESCO" / "grid4x4" / "grid4x4.net.xml"
ROU = ROOT / "third_party" / "sumo-rl" / "sumo_rl" / "nets" / "RESCO" / "grid4x4" / "grid4x4_1.rou.xml"

env = sumo_rl.parallel_env(net_file=str(NET), route_file=str(ROU),
                           use_gui=False, num_seconds=60, delta_time=5,
                           reward_fn="diff-waiting-time")
obs, infos = env.reset(seed=42)
print("Agents:", len(env.agents), "| obs:", obs[env.agents[0]].shape,
      "| action:", env.action_space(env.agents[0]))

actions = {a: env.action_space(a).sample() for a in env.agents}
obs, rew, term, trunc, infos = env.step(actions)
a0 = env.agents[0]
print(f"\ninfos['{a0}'] keys and sample values:")
for k, v in infos[a0].items():
    print(f"  {k}: {v!r}")
env.close()