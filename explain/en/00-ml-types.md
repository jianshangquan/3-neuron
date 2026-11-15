# Types of machine learning

[Index](README.md) · [Next](01-pipeline.md) · [မြန်မာမူ](../mm/00-ml-types.md) · [中文版](../cn/00-ml-types.md)

---

![Types of machine learning](assets/20-ml-types.svg)

Machine learning is usually grouped by **how the model gets feedback** while learning.

| Type | Feedback | Goal | Examples |
|------|----------|------|----------|
| **Supervised** | Labeled pairs `(X → y)` | Predict the label | House price, spam filter, ImageNet |
| **Unsupervised** | Only `X` (no labels) | Find structure | Clustering customers, PCA, topic models |
| **Reinforcement** | Rewards / penalties | Maximize reward over time | Game AI, robotics, RLHF for chatbots |

---

## 1. Supervised learning ★ (this project)

You give the model **inputs and correct answers**. It learns a mapping `f(X) ≈ y`.

```text
year, area  →  model  →  predicted price
                 ↑
           true price (label)
```

### Two common subtypes

| Subtype | Output | Loss (typical) | Example |
|---------|--------|----------------|---------|
| **Regression** | Continuous number | MSE / MAE | House **price** (this repo) |
| **Classification** | Class / category | Cross-entropy (+ Softmax) | Cat vs dog, spam vs ham |

This 3-neuron demo is **supervised regression**.

---

## 2. Unsupervised learning

No labels. The model looks for **patterns** in the data alone.

| Task | Idea |
|------|------|
| **Clustering** | Group similar points |
| **Dimensionality reduction** | Compress features (PCA, autoencoders) |
| **Density / anomaly** | What looks “normal”? |

Not used in this repo — we already have price labels.

---

## 3. Reinforcement learning (RL)

An **agent** takes **actions** in an **environment** and gets **rewards**.

```text
state → agent → action → environment → reward → next state
```

Used when the “right answer” is not a fixed label, but a score over time (win a game, keep a robot upright).

---

## Related ideas

| Idea | Short meaning |
|------|----------------|
| **Semi-supervised** | Few labels + lots of unlabeled data |
| **Self-supervised** | Labels created from the data itself (e.g. predict next token) |
| **Transfer learning** | Reuse a model trained on one task for another |
| **Fine-tuning** | Continue training a pretrained model on your task — see [20-finetune](20-finetune.md) |

Large language models are often trained with **self-supervised** next-token prediction, then [fine-tuned](20-finetune.md) (sometimes with RLHF).

---

## Another axis: online vs offline learning

Supervised / unsupervised / RL answer **what feedback** you get.  
**Online vs offline** answer **when** you update the model relative to the data.

| Mode | How data arrives | When you update | Typical use |
|------|------------------|-----------------|-------------|
| **Offline (batch)** | Fixed dataset first | Train on the whole set (many epochs), then deploy | Most tutorials, this repo |
| **Online (incremental)** | Stream of examples over time | Update after each example (or tiny mini-batch) as it arrives | Click prediction, fraud, recommendations, sensors |

```text
Offline:   [collect dataset] → [train many epochs] → [use frozen model]
Online:    example₁ → update → example₂ → update → example₃ → update → …
```

### Intuition

- **Offline**: study the whole textbook, then take the exam. Weights change a lot during training, then stay fixed at inference.
- **Online**: learn continuously from new pages as they appear. The model never fully “stops” learning (or is refreshed often).

### Tradeoffs (short)

| | Offline | Online |
|---|---------|--------|
| Data | Need a stored dataset | Can learn from a stream |
| Stability | Easier to tune / reproduce | Can drift; sensitive to order of examples |
| Compute | One training job (or few) | Cheap updates forever |
| Freshness | Stale until you retrain | Adapts to new patterns quickly |

**Mini-batch SGD** sits in between: you still have an offline dataset, but each **step** updates on a small batch — that is *not* the same as true online learning from a live stream.

This project is **offline supervised regression**: load `house_prices.csv`, train for `EPOCHS`, then predict with the saved weights.

*(Note: “offline RL” is a different phrase — RL trained from a logged dataset without more environment interaction. Here “offline” means classic batch training.)*

---

## Where this project sits

```text
Machine learning
  └── Supervised
        └── Regression  ← ThreeNeuron (year, area → price)
              └── Offline / batch training
```

Next: see the [full pipeline](01-pipeline.md) for how training works here.

---

[Index](README.md) · [Next](01-pipeline.md) · [မြန်မာမူ](../mm/00-ml-types.md) · [中文版](../cn/00-ml-types.md)
