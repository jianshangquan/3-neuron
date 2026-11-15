import torch
import torch.nn as nn

from config import CKPT_PATH, DATA_PATH, device
from dataset import load_houses, standardize
from model import ThreeNeuron


def train() -> None:
    dev = device()
    features, prices = load_houses(DATA_PATH)
    n = features.shape[0]
    split = int(n * 0.8)

    x_train_raw, x_test_raw = features[:split], features[split:]
    y_train, y_test = prices[:split], prices[split:]
    x_train, x_test, x_mean, x_std = standardize(x_train_raw, x_test_raw)
    y_train_n, y_test_n, y_mean, y_std = standardize(y_train, y_test)

    x_train, y_train_n = x_train.to(dev), y_train_n.to(dev)
    x_test, y_test_n = x_test.to(dev), y_test_n.to(dev)

    model = ThreeNeuron().to(dev)
    loss_fn = nn.MSELoss()
    opt = torch.optim.Adam(model.parameters(), lr=0.05)

    for epoch in range(1, 401):
        pred = model(x_train)
        loss = loss_fn(pred, y_train_n)
        opt.zero_grad()
        loss.backward()
        opt.step()
        if epoch % 100 == 0:
            print(f"epoch {epoch:3d}  train mse {loss.item():.4f}")

    model.eval()
    with torch.no_grad():
        pred_n = model(x_test)
        test_mse = loss_fn(pred_n, y_test_n).item()
        pred_price = pred_n.cpu() * y_std + y_mean

    print(f"test mse (normalized) {test_mse:.4f}")
    print("year  area   actual     predicted")
    for row, got, want in zip(
        x_test_raw.tolist(), pred_price.squeeze(1).tolist(), y_test.squeeze(1).tolist()
    ):
        year, area = row
        print(f"{int(year)}  {int(area):4d}  {want:9.0f}  {got:9.0f}")

    CKPT_PATH.parent.mkdir(parents=True, exist_ok=True)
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
    print(f"saved {CKPT_PATH}")
