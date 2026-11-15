"""Paths and device selection."""

from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "dataset" / "house_prices.csv"
OUTPUT_DIR = ROOT / "output"
CKPT_PATH = OUTPUT_DIR / "model.pt"
LOG_EVERY = 100
EPOCHS = 400
LR = 0.05


def device() -> torch.device:
    # Prefer Apple MPS, then CUDA, else CPU.
    if torch.backends.mps.is_available():
        return torch.device("mps")
    if torch.cuda.is_available():
        return torch.device("cuda")
    return torch.device("cpu")
