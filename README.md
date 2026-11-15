# 3-Neuron House Price Predictor

Tiny PyTorch MLP that predicts house **price** from **year** and **area**.

```text
year, area  →  Linear(2→3) + ReLU  →  Linear(3→1)  →  price
```

13 trainable parameters. Meant as a minimal regression demo (normalize → MSE → Adam).

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Train

```bash
make train
# or: python3 src/main.py train
```

Uses `dataset/house_prices.csv` (80% train / 20% test). Writes:

- `output/model.pt` — weights + mean/std for features and price
- `output/train.log` — console-mirrored training log

## Predict

```bash
make predict
make predict YEAR=2018 AREA=200
# or: python3 src/main.py predict --year 2018 --area 200
```

Defaults: `YEAR=2020`, `AREA=150`.

## Clean

```bash
make clean
```

Removes `output/` (checkpoint + logs), `__pycache__`, and `.DS_Store`. Does not touch `dataset/` or source.

## Explain

Topic-based guides (with SVG diagrams in `explain/{en,cn,mm}/assets/`):

- English: [`explain/en/README.md`](explain/en/README.md)
- မြန်မာ: [`explain/mm/README.md`](explain/mm/README.md)
- 中文: [`explain/cn/README.md`](explain/cn/README.md)

## Notebook

Walkthrough with graphs (loss curve, predicted vs actual, price surface):

```bash
jupyter notebook notebooks/3_neuron_house_prices.ipynb
```

## Layout

| Path | Description |
|------|-------------|
| `src/model.py` | `ThreeNeuron` — 2 → 3 → 1 MLP |
| `src/dataset.py` | Load CSV + normalize (train mean/std) |
| `src/train.py` | Train loop, checkpoint |
| `src/evaluate.py` | Held-out test MSE + prediction table |
| `src/predict.py` | Load checkpoint and predict one price |
| `src/logger.py` | Console + `train.log` logger |
| `src/config.py` | Paths, epochs, LR, device |
| `notebooks/3_neuron_house_prices.ipynb` | Same pipeline + plots |
| `dataset/house_prices.csv` | Training data |
| `output/` | Checkpoint and log |
