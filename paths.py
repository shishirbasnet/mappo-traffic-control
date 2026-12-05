"""Central path resolution — import from any script in the project."""
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[0]   # paths.py at root -> root
SUMO_RL_ROOT = PROJECT_ROOT / "third_party" / "sumo-rl"
RESCO_NETS   = SUMO_RL_ROOT / "sumo_rl" / "nets" / "RESCO"
OUTPUT_DIR   = PROJECT_ROOT / "outputs"
CONFIG_DIR   = PROJECT_ROOT / "configs"
CHECKPOINT_DIR = PROJECT_ROOT / "checkpoints"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)