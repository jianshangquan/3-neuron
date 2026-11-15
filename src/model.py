import torch
import torch.nn as nn


class ThreeNeuron(nn.Module):
    """Three hidden neurons predict price from year and area."""

    def __init__(self) -> None:
        super().__init__()
        self.neurons = nn.Linear(2, 3)
        self.price = nn.Linear(3, 1)

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.price(torch.relu(self.neurons(x)))
