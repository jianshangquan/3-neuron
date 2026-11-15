"""Tiny MLP: year + area → 3 hidden units → price."""

import torch
import torch.nn as nn


class ThreeNeuron(nn.Module):
    """Three hidden neurons predict price from year and area."""

    def __init__(self) -> None:
        super().__init__()
        self.neurons = nn.Linear(2, 3)  # 2 inputs → 3 hidden neurons
        self.price = nn.Linear(3, 1)  # 3 hidden → 1 price output

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        # ReLU on the hidden layer, then linear price head.
        return self.price(torch.relu(self.neurons(x)))
