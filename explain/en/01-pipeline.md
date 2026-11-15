# Full pipeline (this project)

[Index](README.md) · [Prev](00-ml-types.md) · [Next](02-one-neuron.md) · [မြန်မာမူ](../mm/01-pipeline.md) · [中文版](../cn/01-pipeline.md)

---

![Full pipeline](../assets/01-pipeline.svg)


End-to-end flow from CSV → trained checkpoint → price prediction.

```text
┌─────────────────────────────────────────────────────────────────┐
│ 1. DATA                                                         │
│    dataset/house_prices.csv                                     │
│    columns: year, area, price                                   │
│    split 80% train / 20% test                                   │
└───────────────────────────────┬─────────────────────────────────┘
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│ 2. NORMALIZE                                                    │
│    mean/std from TRAIN only                                     │
│    x' = (x − mean) / std     (year, area)                       │
│    y' = (y − mean) / std     (price)                            │
└───────────────────────────────┬─────────────────────────────────┘
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│ 3. MODEL  ThreeNeuron  (13 parameters)                          │
│                                                                 │
│    year', area'                                                 │
│         │                                                       │
│         ▼                                                       │
│    Linear(2→3) + biases   ← 3 hidden neurons (weights)          │
│         │                                                       │
│       ReLU                                                      │
│         │                                                       │
│    Linear(3→1) + bias     ← output neuron                       │
│         │                                                       │
│         ▼                                                       │
│    predicted price'  (normalized)                               │
└───────────────────────────────┬─────────────────────────────────┘
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│ 4. ONE TRAINING STEP  (here: 1 epoch = 1 step, full batch)      │
│                                                                 │
│    forward  →  pred'                                            │
│    loss     →  MSE(pred', y')                                   │
│    backward →  gradients  ∂loss/∂parameter                      │
│    Adam     →  update weights & biases                          │
│                                                                 │
│    repeat for EPOCHS=400                                        │
└───────────────────────────────┬─────────────────────────────────┘
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│ 5. EVAL + SAVE                                                  │
│    test MSE on held-out rows                                    │
│    denormalize: price = pred' × y_std + y_mean                  │
│    save output/model.pt  (weights + mean/std)                   │
└───────────────────────────────┬─────────────────────────────────┘
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│ 6. PREDICT                                                      │
│    load model.pt                                                │
│    normalize year, area with saved x_mean/x_std                 │
│    forward → pred'                                              │
│    denormalize → dollars                                        │
│    make predict YEAR=2020 AREA=150                              │
└─────────────────────────────────────────────────────────────────┘
```

### Vocabulary map

| Piece | Role in the pipeline |
|-------|----------------------|
| **Neuron** | Weighted sum + bias + (ReLU) |
| **Weight / bias** | Learnable numbers (parameters) |
| **Parameter** | All weights + biases (13 here) |
| **Hyperparameter** | LR, epochs, … (you set) |
| **Batch** | Examples in one update (full train set here) |
| **Step** | One `opt.step()` |
| **Epoch** | One full pass over train data |
| **Loss (MSE)** | How wrong the prediction is |
| **Gradient** | Slope of loss vs a parameter |
| **Backprop** | Computes gradients |
| **Optimizer / Adam** | Applies gradients to update parameters |

### Code map

| Stage | Where |
|-------|--------|
| Load / normalize | `src/dataset.py` |
| Model | `src/model.py` |
| Train loop | `src/train.py` |
| Predict | `src/predict.py` |
| Config | `src/config.py` (`EPOCHS`, `LR`, …) |
| Checkpoint | `output/model.pt` |

---

---

[Index](README.md) · [Prev](00-ml-types.md) · [Next](02-one-neuron.md) · [မြန်မာမူ](../mm/01-pipeline.md) · [中文版](../cn/01-pipeline.md)
