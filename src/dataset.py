import csv
from pathlib import Path

import torch


def load_houses(path: Path) -> tuple[torch.Tensor, torch.Tensor]:
    years: list[float] = []
    areas: list[float] = []
    prices: list[float] = []
    with path.open() as f:
        for row in csv.DictReader(f):
            years.append(float(row["year"]))
            areas.append(float(row["area"]))
            prices.append(float(row["price"]))
    features = torch.tensor(list(zip(years, areas)), dtype=torch.float32)
    target = torch.tensor(prices, dtype=torch.float32).unsqueeze(1)
    return features, target


def standardize(
    train: torch.Tensor, other: torch.Tensor
) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor, torch.Tensor]:
    mean = train.mean(dim=0, keepdim=True)
    std = train.std(dim=0, keepdim=True).clamp_min(1e-6)
    return (train - mean) / std, (other - mean) / std, mean, std
