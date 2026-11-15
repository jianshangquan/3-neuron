"""Load house CSV and normalize features / targets."""

from __future__ import annotations

import csv
from pathlib import Path
from typing import Annotated, TypeAlias

import torch

# Shape aliases (float32 tensors).
Features: TypeAlias = Annotated[torch.Tensor, "shape [N, 2] — columns: year, area"]
Prices: TypeAlias = Annotated[torch.Tensor, "shape [N, 1] — house price"]
FeatureStats: TypeAlias = Annotated[torch.Tensor, "shape [1, 2] — mean or std per feature"]
PriceStats: TypeAlias = Annotated[torch.Tensor, "shape [1, 1] — mean or std of price"]


def load_houses(path: Path) -> tuple[Features, Prices]:
    """Return ``(features [N,2], prices [N,1])`` from year/area/price CSV."""
    years: list[float] = []
    areas: list[float] = []
    prices: list[float] = []
    with path.open(encoding="utf-8", newline="") as csv_file:
        reader = csv.DictReader(csv_file)
        row: dict[str, str | None]
        for row in reader:
            years.append(float(row["year"]))
            areas.append(float(row["area"]))
            prices.append(float(row["price"]))

    features: Features = torch.tensor(
        list(zip(years, areas)),
        dtype=torch.float32,
    )
    target: Prices = torch.tensor(prices, dtype=torch.float32).unsqueeze(1)
    return features, target


def normalize(
    train: torch.Tensor,
    other: torch.Tensor,
) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor]:
    """Normalize with train mean/std; apply the same stats to ``other``.

    Returns:
        ``(train_normalized, other_normalized, mean, std)`` — same trailing
        shape as ``train`` for mean/std (``keepdim=True``).
    """
    mean: torch.Tensor = train.mean(dim=0, keepdim=True)
    std: torch.Tensor = train.std(dim=0, keepdim=True).clamp_min(1e-6)  # avoid div-by-zero
    train_normalized: torch.Tensor = (train - mean) / std
    other_normalized: torch.Tensor = (other - mean) / std
    return train_normalized, other_normalized, mean, std
