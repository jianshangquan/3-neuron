"""Train ThreeNeuron on house prices and save a checkpoint."""

from __future__ import annotations

import platform
import time
from datetime import datetime
from pathlib import Path

import torch
import torch.nn as nn
from torch import Tensor
from torch.optim import Adam

from config import CKPT_PATH, DATA_PATH, EPOCHS, LOG_EVERY, LR, OUTPUT_DIR, device
from dataset import load_houses, normalize
from logger import TableRow, TrainLogger, eta, format_elapsed, print_table
from model import ThreeNeuron
from predict import HouseCheckpoint
from evaluate import evaluate_test


def train() -> None:
    """Fit ``ThreeNeuron`` on house prices and write ``CKPT_PATH`` + train log.

    Pipeline overview:

    1. Load CSV → features (year, area) and prices
    2. Split 80% train / 20% test
    3. Normalize with train mean/std (same stats for test + later predict)
    4. Build model + MSE loss + Adam optimizer
    5. Train for ``EPOCHS`` (full-batch: one step per epoch)
    6. Evaluate on held-out test set
    7. Save checkpoint (weights + scaling stats)
    """
    # --- 0. Preconditions -------------------------------------------------
    if not DATA_PATH.exists():
        raise SystemExit(f"Missing {DATA_PATH}")

    # --- 1. Device + load data --------------------------------------------
    # Prefer MPS (Apple) → CUDA → CPU. Tensors must live on the same device
    # as the model for forward/backward.
    compute_device: torch.device = device()
    features: Tensor
    prices: Tensor
    # features: [N, 2] year+area; prices: [N, 1] dollars
    features, prices = load_houses(DATA_PATH)

    # --- 2. Train / test split --------------------------------------------
    # Simple contiguous 80/20 split (no shuffle). Test rows are never used
    # to update weights — only to measure generalization after training.
    num_examples: int = int(features.shape[0])
    train_split_index: int = int(num_examples * 0.8)  # 80% train / 20% test
    num_train_examples: int = train_split_index
    num_test_examples: int = num_examples - train_split_index

    features_train_raw: Tensor = features[:train_split_index]
    features_test_raw: Tensor = features[train_split_index:]
    prices_train: Tensor = prices[:train_split_index]
    prices_test: Tensor = prices[train_split_index:]

    # --- 3. Normalize (z-score) -------------------------------------------
    # Neural nets train better when inputs/targets are ~ similar scale.
    # Fit mean/std on TRAIN only, then apply those same stats to test
    # (and later to predict) so we never "peek" at test distribution.
    features_train: Tensor
    features_test: Tensor
    features_mean: Tensor
    features_std: Tensor
    features_train, features_test, features_mean, features_std = normalize(
        features_train_raw,
        features_test_raw,
    )

    prices_train_normalized: Tensor
    prices_test_normalized: Tensor
    prices_mean: Tensor
    prices_std: Tensor
    (
        prices_train_normalized,
        prices_test_normalized,
        prices_mean,
        prices_std,
    ) = normalize(prices_train, prices_test)

    # Move training/eval tensors onto the compute device.
    features_train = features_train.to(compute_device)
    prices_train_normalized = prices_train_normalized.to(compute_device)
    features_test = features_test.to(compute_device)
    prices_test_normalized = prices_test_normalized.to(compute_device)

    # --- 4. Model, loss, optimizer ----------------------------------------
    # ThreeNeuron: Linear(2→3) → ReLU → Linear(3→1); 13 trainable params.
    # MSE: mean squared error between predicted and true *normalized* price.
    # Adam: adaptive learning-rate optimizer (updates weights each step).
    model: ThreeNeuron = ThreeNeuron().to(compute_device)
    loss_function: nn.MSELoss = nn.MSELoss()
    optimizer: Adam = Adam(model.parameters(), lr=LR)
    num_parameters: int = sum(
        parameter.numel() for parameter in model.parameters()
    )

    # Logger writes the same lines to console and output/train.log.
    training_log_path: Path = OUTPUT_DIR / "train.log"
    logger: TrainLogger = TrainLogger(training_log_path)

    try:
        # --- 5. Log setup tables ------------------------------------------
        setup_rows: list[TableRow] = [
            ("OS", f"{platform.system()} {platform.release()}", platform.platform()),
            ("Device", str(compute_device), "mps / cuda / cpu"),
            ("Data", str(DATA_PATH), "year, area → price"),
            ("Train examples", str(num_train_examples), "80% of rows"),
            ("Test examples", str(num_test_examples), "20% held out"),
            ("Epochs", str(EPOCHS), "full passes over train set"),
            ("Batch", "full", "one step per epoch (tiny dataset)"),
            ("Optimizer", "Adam", f"lr={LR}"),
            ("Loss", "MSE", "on normalized price"),
            ("Log every", str(LOG_EVERY), "epochs between progress lines"),
            ("Log file", str(training_log_path), "console + file training log"),
        ]
        print_table("Training setup", setup_rows, log=logger)

        architecture_rows: list[TableRow] = [
            ("Inputs", "2", "year, area (normalized)"),
            ("Hidden", "3", "Linear(2,3) + ReLU"),
            ("Output", "1", "Linear(3,1) → price"),
            ("Parameters", f"{num_parameters:,}", "trainable weights"),
        ]
        print_table("Model architecture", architecture_rows, log=logger)
        logger()

        # --- 6. Training loop ---------------------------------------------
        # One epoch = one full pass over the train set.
        # Because the dataset is tiny we use *full batch*: every epoch is
        # also one optimizer step (forward → loss → backward → Adam update).
        #
        #   prediction = f(x; weights)
        #   loss       = MSE(prediction, y)
        #   backward   = compute gradients ∂loss/∂weight
        #   step       = Adam nudges weights to reduce loss
        train_start: float = time.perf_counter()
        last_loss: float = 0.0
        epoch: int
        for epoch in range(1, EPOCHS + 1):
            # Forward pass: year/area → predicted normalized price
            prediction: Tensor = model(features_train)
            loss: Tensor = loss_function(prediction, prices_train_normalized)

            # Backward pass + weight update
            optimizer.zero_grad()  # clear old gradients
            loss.backward()  # fill .grad on each parameter
            optimizer.step()  # Adam applies the update
            last_loss = float(loss.item())

            # Periodic progress (epoch 1 and every LOG_EVERY epochs)
            if epoch % LOG_EVERY == 0 or epoch == 1:
                elapsed_s: float = time.perf_counter() - train_start
                elapsed: str = format_elapsed(elapsed_s)
                remaining: str = eta(elapsed_s, epoch, EPOCHS)
                logger(
                    f"epoch {epoch:3d}/{EPOCHS} | train mse {last_loss:.4f} | "
                    f"time {elapsed} | eta {remaining}"
                )

        # --- 7. Test evaluation -------------------------------------------
        # No weight updates here (torch.no_grad inside evaluate_test).
        # Reports normalized MSE and a table of raw predicted vs actual $.
        test_mse: float = evaluate_test(
            model=model,
            loss_function=loss_function,
            features_test=features_test,
            prices_test_normalized=prices_test_normalized,
            features_test_raw=features_test_raw,
            prices_test=prices_test,
            prices_mean=prices_mean,
            prices_std=prices_std,
            logger=logger,
        )

        # --- 8. Save checkpoint -------------------------------------------
        # Keep short keys (x_mean, …) so predict.py can load them.
        # Scaling stats are required to normalize new inputs and to
        # denormalize the model output back to dollars.
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        checkpoint: HouseCheckpoint = {
            "model": model.cpu().state_dict(),
            "x_mean": features_mean,
            "x_std": features_std,
            "y_mean": prices_mean,
            "y_std": prices_std,
        }
        torch.save(checkpoint, CKPT_PATH)

        # --- 9. Summary footer --------------------------------------------
        elapsed_s = time.perf_counter() - train_start
        elapsed = format_elapsed(elapsed_s)
        finished_at: str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        logger()
        logger("=" * 60)
        logger("Training complete")
        logger("=" * 60)
        logger(f"Completed at:     {finished_at}")
        logger(f"Completed time:   {elapsed}  ({elapsed_s:.1f}s)")
        logger(f"Final train mse:  {last_loss:.4f}")
        logger(f"Test mse:         {test_mse:.4f}")
        logger(f"Epochs:           {EPOCHS}")
        logger(f"Checkpoint:       {CKPT_PATH}")
        logger(f"Training log:     {training_log_path}")
        logger("=" * 60)
        logger("Predict with: make predict YEAR=2020 AREA=150")
    finally:
        # Always close the log file, even if training raises an error.
        logger.close()
