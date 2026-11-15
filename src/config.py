from pathlib import Path

import torch

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "dataset" / "house_prices.csv"
CKPT_PATH = ROOT / "output" / "model.pt"


def device() -> torch.device:
    if torch.backends.mps.is_available():
        return torch.device("mps")
    if torch.cuda.is_available():
        return torch.device("cuda")
    return torch.device("cpu")
