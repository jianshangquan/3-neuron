"""Tiny MLP: year + area → 3 hidden units → price."""

from __future__ import annotations

from typing import Annotated, TypeAlias

import torch
import torch.nn as nn

FeatureBatch: TypeAlias = Annotated[
    torch.Tensor,
    "shape (..., 2) float32 — year, area (usually normalized)",
]
PriceBatch: TypeAlias = Annotated[
    torch.Tensor,
    "shape (..., 1) float32 — predicted price (normalized during train)",
]


class ThreeNeuron(nn.Module):
    """Three hidden neurons predict price from year and area.

    Architecture (13 trainable parameters):

        x (year, area)  →  Linear(2, 3)  →  ReLU  →  Linear(3, 1)  →  price

    - Hidden layer uses ReLU so the net can learn non-linear patterns.
    - Output layer is linear (no activation) for continuous price regression.
    """

    net: nn.Sequential

    def __init__(self) -> None:
        super().__init__()
        # 2 inputs → 3 hidden (6W + 3b) → ReLU → 1 price (3W + 1b)
        self.net = nn.Sequential(
            nn.Linear(in_features=2, out_features=3),
            nn.ReLU(),
            nn.Linear(in_features=3, out_features=1),
        )

    def forward(self, x: FeatureBatch) -> PriceBatch:
        """Map features → normalized price prediction.

        ``nn.Sequential`` passes each layer's **output** into the **next** layer:

            x          [..., 2]  year, area
              │
              ▼  self.net[0]  Linear(2 → 3)
            hidden     [..., 3]  three neuron pre-activations
              │
              ▼  self.net[1]  ReLU
            activated  [..., 3]  negatives clipped to 0
              │
              ▼  self.net[2]  Linear(3 → 1)
            price      [..., 1]  predicted (normalized) price

        So ``return self.net(x)`` means the same as::

            hidden = self.net[0](x)
            activated = self.net[1](hidden)
            price = self.net[2](activated)
            return price

        Args:
            x: Tensor of shape ``(..., 2)`` — year and area (usually normalized).

        Returns:
            Tensor of shape ``(..., 1)`` — predicted price (normalized scale in training).
        """
        # One call runs the whole chain: layer0 → layer1 → layer2.
        return self.net(x)
