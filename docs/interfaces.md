# Environment Interface Contract (frozen Day 1)

Source: sumo_rl.parallel_env, 4x4 RESCO grid (grid4x4.net.xml + grid4x4_1.rou.xml)
Verified: python src/run_random_baseline.py, seed 42, 2026-11-01

## Agents
- Count: 16 (one per traffic light)
- IDs: A0, A1, A2, A3, B0, B1, ... (4 rows x 4 cols)
- API: PettingZoo ParallelEnv

## Observation
- Type: numpy.ndarray
- Shape: (33,)  # per-agent local observation
- Observed features include: queue lengths, waiting times, current phase (see
  third_party/sumo-rl/sumo_rl/environment/traffic_signal.py for the exact layout)

## Action
- Type: gymnasium.spaces.Discrete
- Size: 8  # valid signal phases per intersection

## Step
- delta_time = 5 s per decision
- num_seconds = 300 default (60 steps per episode)
- Reward: "diff-waiting-time" (change in cumulative waiting time per step)

## API signatures (PettingZoo parallel)
obs, infos = env.reset(seed=...)
obs, rewards, terminations, truncations, infos = env.step(actions)
# where actions = {agent_id: int}

## Downstream implications
- PPO actor/critic input dim: 33
- MAPPO actor input dim: 33
- MAPPO centralized critic input: 33 * 16 = 528 (joint obs) — decided in Stage 5
- Policy output: 8 logits -> Categorical