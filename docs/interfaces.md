# Environment Interface Contract (updated Day 2)

Verified: `python src/probe_infos.py` on grid4x4, seed 42, 2026-12-05.

## Grid
- `grid4x4` from RESCO (only regular grid in bundled SUMO-RL nets)
- net:   third_party/sumo-rl/sumo_rl/nets/RESCO/grid4x4/grid4x4.net.xml
- route: third_party/sumo-rl/sumo_rl/nets/RESCO/grid4x4/grid4x4_1.rou.xml

## Agents
- Count: 16 (one per TLS)
- IDs: A0..A3, B0..B3, C0..C3, D0..D3
- API: PettingZoo ParallelEnv

## Observation
- Shape: (33,) per agent
- Type: numpy.ndarray

## Action
- Space: gymnasium.spaces.Discrete(8)  # 8 valid signal phases

## Step
- delta_time = 5 s per decision
- num_seconds = 300 default (60 steps per episode)
- Reward fn used: "diff-waiting-time"

## Info dict keys (system-wide, identical for all agents in same step)
- system_mean_waiting_time : float
- system_total_stopped      : int
- system_mean_speed         : float
- system_total_arrived      : int
- system_total_departed     : int

## Per-agent info keys
- <agent_id>_stopped
- <agent_id>_accumulated_waiting_time
- <agent_id>_average_speed

## Downstream implications
- PPO actor/critic input dim: 33, output dim: 8 (Categorical over 8 logits)
- MAPPO actor input: 33, centralized critic input: 33 * 16 = 528 (decision in Stage 5)
- All algorithms must log from the same `system_*` keys as fixed-time baseline
  to keep comparison apples-to-apples