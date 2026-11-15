"""Paths and device selection."""

from __future__ import annotations

from pathlib import Path
from typing import Final

import torch

ROOT: Final[Path] = Path(__file__).resolve().parents[1]
DATA_PATH: Final[Path] = ROOT / "dataset" / "house_prices.csv"
OUTPUT_DIR: Final[Path] = ROOT / "output"
CKPT_PATH: Final[Path] = OUTPUT_DIR / "model.pt"
LOG_EVERY: Final[int] = 100
EPOCHS: Final[int] = 400
LR: Final[float] = 0.05


def device() -> torch.device:
    """Return preferred compute device: MPS → CUDA → CPU."""
    # Prefer Apple MPS, then CUDA, else CPU.
    if torch.backends.mps.is_available():
        return torch.device("mps")
    if torch.cuda.is_available():
        return torch.device("cuda")
    return torch.device("cpu")
