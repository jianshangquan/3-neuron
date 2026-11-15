"""Evaluate ThreeNeuron on the held-out test split."""

from __future__ import annotations

import torch
import torch.nn as nn
from torch import Tensor

from logger import TrainLogger
from model import ThreeNeuron


def evaluate_test(
    model: ThreeNeuron,
    loss_function: nn.MSELoss,
    features_test: Tensor,
    prices_test_normalized: Tensor,
    features_test_raw: Tensor,
    prices_test: Tensor,
    prices_mean: Tensor,
    prices_std: Tensor,
    logger: TrainLogger,
) -> float:
    """Run test MSE, denormalize predictions, and log year/area/actual/pred.

    Args:
        model: Trained network (will be set to ``eval``).
        loss_function: MSE on normalized price.
        features_test: Normalized test features on the model device.
        prices_test_normalized: Normalized test targets on the model device.
        features_test_raw: Raw year/area for logging (CPU).
        prices_test: Raw prices for logging (CPU).
        prices_mean: Price mean used in training (for denormalize).
        prices_std: Price std used in training (for denormalize).
        logger: Training logger (console + file).

    Returns:
        Test MSE on the normalized price scale.
    """
    model.eval()
    with torch.no_grad():
        prediction_normalized: Tensor = model(features_test)
        test_mse: float = float(
            loss_function(
                prediction_normalized,
                prices_test_normalized,
            ).item()
        )
        predicted_prices: Tensor = (
            prediction_normalized.cpu() * prices_std + prices_mean
        )

    logger()
    logger(f"test mse (normalized) {test_mse:.4f}")
    logger("year  area   actual     predicted")

    test_rows: list[list[float]] = features_test_raw.tolist()
    predicted_list: list[float] = predicted_prices.squeeze(1).tolist()
    actual_list: list[float] = prices_test.squeeze(1).tolist()
    for row, predicted_price, actual_price in zip(
        test_rows,
        predicted_list,
        actual_list,
    ):
        year: float
        area: float
        year, area = row
        logger(
            f"{int(year)}  {int(area):4d}  "
            f"{actual_price:9.0f}  {predicted_price:9.0f}"
        )

    return test_mse
