import torch

from config import CKPT_PATH, device
from model import ThreeNeuron


def predict(year: float, area: float) -> None:
    if not CKPT_PATH.exists():
        raise SystemExit(f"no checkpoint at {CKPT_PATH}; run make train first")

    dev = device()
    ckpt = torch.load(CKPT_PATH, map_location="cpu", weights_only=True)
    model = ThreeNeuron().to(dev)
    model.load_state_dict(ckpt["model"])
    model.eval()

    x = torch.tensor([[year, area]], dtype=torch.float32)
    x = (x - ckpt["x_mean"]) / ckpt["x_std"]
    with torch.no_grad():
        y_n = model(x.to(dev)).cpu()
    price = (y_n * ckpt["y_std"] + ckpt["y_mean"]).item()
    print(f"year {int(year)}  area {int(area)}  predicted price {price:.0f}")
