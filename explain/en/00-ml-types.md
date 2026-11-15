# Types of machine learning

[Index](README.md) · [Next](01-pipeline.md) · [မြန်မာမူ](../mm/00-ml-types.md) · [中文版](../cn/00-ml-types.md)

---

![Types of machine learning](../assets/20-ml-types.svg)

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

Large language models are often trained with **self-supervised** next-token prediction, then fine-tuned (sometimes with RLHF).

---

## Where this project sits

```text
Machine learning
  └── Supervised
        └── Regression  ← ThreeNeuron (year, area → price)
```

Next: see the [full pipeline](01-pipeline.md) for how training works here.

---

[Index](README.md) · [Next](01-pipeline.md) · [မြန်မာမူ](../mm/00-ml-types.md) · [中文版](../cn/00-ml-types.md)
