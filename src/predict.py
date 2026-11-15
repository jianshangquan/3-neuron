"""Load checkpoint and predict price for a year + area."""

from __future__ import annotations

from typing import TypedDict

import torch
from torch import Tensor

from config import CKPT_PATH, device
from model import ThreeNeuron


class HouseCheckpoint(TypedDict):
    """Saved training artifacts needed for inference."""

    model: dict[str, Tensor]  # ``state_dict`` of ``ThreeNeuron``
    x_mean: Tensor  # shape [1, 2] — feature mean (year, area)
    x_std: Tensor  # shape [1, 2] — feature std
    y_mean: Tensor  # shape [1, 1] — price mean
    y_std: Tensor  # shape [1, 1] — price std


def predict(year: float, area: float) -> None:
    """Print predicted house price for ``year`` and ``area`` (raw units)."""
    if not CKPT_PATH.exists():
        raise SystemExit(f"no checkpoint at {CKPT_PATH}; run make train first")

    # Restore weights and the same feature/target scaling used in training.
    compute_device: torch.device = device()
    checkpoint: HouseCheckpoint = torch.load(
        CKPT_PATH,
        map_location="cpu",
        weights_only=True,
    )
    model: ThreeNeuron = ThreeNeuron().to(compute_device)
    model.load_state_dict(checkpoint["model"])
    model.eval()

    features: Tensor = torch.tensor([[year, area]], dtype=torch.float32)
    features_normalized: Tensor = (
        features - checkpoint["x_mean"]
    ) / checkpoint["x_std"]  # normalize like train

    with torch.no_grad():
        price_normalized: Tensor = model(features_normalized.to(compute_device)).cpu()

    price: float = (
        price_normalized * checkpoint["y_std"] + checkpoint["y_mean"]
    ).item()  # denormalize to $
    print(f"year {int(year)}  area {int(area)}  predicted price {price:.0f}")
