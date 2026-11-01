# Work Log

## 2026-11-01 (Day 1) — Environment setup

### Environment
- Python 3.10.x (venv at .venv; system default is 3.13.4)
- SUMO 1.27.1
- sumo-rl pinned: <paste hash from requirements-local.txt>
- gymnasium pinned (1.x incompatible with Python 3.10 — TypeError in typing generics)

### Done
- Project scaffold (src, configs, outputs, checkpoints, third_party, docs, notebooks)
- Venv built with Python 3.10 (not 3.13)
- SUMO-RL cloned to third_party/sumo-rl, installed editable
- PyTorch CPU + gymnasium + pettingzoo + analysis libs installed in venv
- Full import test passed: torch, sumo_rl, gymnasium, pettingzoo, traci
- requirements-local.txt frozen with versions + pinned commits
- First commit

### Issues encountered & resolved
- `.venv` created against wrong Python (3.13) in an earlier attempt → recreated with py -3.10
- gymnasium 1.x crashed on import (typing generics on Py3.10) → pinned to 0.2x

### Next (Day 2)
- src/run_random_baseline.py — random-action SUMO-RL smoke test on 4x4 RESCO grid
- Save CSV + GUI screenshot to outputs/
- Confirm PettingZoo agent count and observation shape