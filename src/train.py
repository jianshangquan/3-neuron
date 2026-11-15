"""Train ThreeNeuron on house prices and save a checkpoint."""

from __future__ import annotations

import platform
import time
from datetime import datetime

import torch
import torch.nn as nn

from config import CKPT_PATH, DATA_PATH, EPOCHS, LOG_EVERY, LR, OUTPUT_DIR, device
from dataset import load_houses, normalize
from logger import TrainLogger, eta, format_elapsed, print_table
from model import ThreeNeuron


def train() -> None:
    if not DATA_PATH.exists():
        raise SystemExit(f"Missing {DATA_PATH}")

    dev = device()
    features, prices = load_houses(DATA_PATH)
    n = features.shape[0]
    split = int(n * 0.8)  # 80% train / 20% test
    n_train, n_test = split, n - split

    x_train_raw, x_test_raw = features[:split], features[split:]
    y_train, y_test = prices[:split], prices[split:]
    # Fit mean/std on train; reuse for test (and later for predict).
    x_train, x_test, x_mean, x_std = normalize(x_train_raw, x_test_raw)
    y_train_n, y_test_n, y_mean, y_std = normalize(y_train, y_test)

    x_train, y_train_n = x_train.to(dev), y_train_n.to(dev)
    x_test, y_test_n = x_test.to(dev), y_test_n.to(dev)

    model = ThreeNeuron().to(dev)
    loss_fn = nn.MSELoss()
    opt = torch.optim.Adam(model.parameters(), lr=LR)
    n_params = sum(p.numel() for p in model.parameters())

    log_path = OUTPUT_DIR / "train.log"
    log = TrainLogger(log_path)

    try:
        print_table(
            "Training setup",
            [
                ("OS", f"{platform.system()} {platform.release()}", platform.platform()),
                ("Device", str(dev), "mps / cuda / cpu"),
                ("Data", str(DATA_PATH), "year, area → price"),
                ("Train examples", str(n_train), "80% of rows"),
                ("Test examples", str(n_test), "20% held out"),
                ("Epochs", str(EPOCHS), "full passes over train set"),
                ("Batch", "full", "one step per epoch (tiny dataset)"),
                ("Optimizer", "Adam", f"lr={LR}"),
                ("Loss", "MSE", "on normalized price"),
                ("Log every", str(LOG_EVERY), "epochs between progress lines"),
                ("Log file", str(log_path), "console + file training log"),
            ],
            log=log,
        )
        print_table(
            "Model architecture",
            [
                ("Inputs", "2", "year, area (normalized)"),
                ("Hidden", "3", "Linear(2,3) + ReLU"),
                ("Output", "1", "Linear(3,1) → price"),
                ("Parameters", f"{n_params:,}", "trainable weights"),
            ],
            log=log,
        )
        log()

        train_start = time.perf_counter()
        last_loss = 0.0
        for epoch in range(1, EPOCHS + 1):
            pred = model(x_train)
            loss = loss_fn(pred, y_train_n)
            opt.zero_grad()
            loss.backward()
            opt.step()
            last_loss = loss.item()

            if epoch % LOG_EVERY == 0 or epoch == 1:
                elapsed_s = time.perf_counter() - train_start
                elapsed = format_elapsed(elapsed_s)
                remaining = eta(elapsed_s, epoch, EPOCHS)
                log(
                    f"epoch {epoch:3d}/{EPOCHS} | train mse {last_loss:.4f} | "
                    f"time {elapsed} | eta {remaining}"
                )

        # Evaluate on held-out test set; denormalize predictions back to price.
        model.eval()
        with torch.no_grad():
            pred_n = model(x_test)
            test_mse = loss_fn(pred_n, y_test_n).item()
            pred_price = pred_n.cpu() * y_std + y_mean

        log()
        log(f"test mse (normalized) {test_mse:.4f}")
        log("year  area   actual     predicted")
        for row, got, want in zip(
            x_test_raw.tolist(),
            pred_price.squeeze(1).tolist(),
            y_test.squeeze(1).tolist(),
        ):
            year, area = row
            log(f"{int(year)}  {int(area):4d}  {want:9.0f}  {got:9.0f}")

        # Checkpoint includes scaling stats so predict() can match training.
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
        torch.save(
            {
                "model": model.cpu().state_dict(),
                "x_mean": x_mean,
                "x_std": x_std,
                "y_mean": y_mean,
                "y_std": y_std,
            },
            CKPT_PATH,
        )

        elapsed_s = time.perf_counter() - train_start
        elapsed = format_elapsed(elapsed_s)
        finished_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log()
        log("=" * 60)
        log("Training complete")
        log("=" * 60)
        log(f"Completed at:     {finished_at}")
        log(f"Completed time:   {elapsed}  ({elapsed_s:.1f}s)")
        log(f"Final train mse:  {last_loss:.4f}")
        log(f"Test mse:         {test_mse:.4f}")
        log(f"Epochs:           {EPOCHS}")
        log(f"Checkpoint:       {CKPT_PATH}")
        log(f"Training log:     {log_path}")
        log("=" * 60)
        log("Predict with: make predict YEAR=2020 AREA=150")
    finally:
        log.close()
