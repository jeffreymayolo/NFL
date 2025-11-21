"""Define directory structure and ensure necessary folders exist."""

from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[2]

SRC_DIR = ROOT_DIR / "src" / "nfl"
PREDICTION_DIR = ROOT_DIR / "predictions"

for d in (PREDICTION_DIR,):
    d.mkdir(parents=True, exist_ok=True)