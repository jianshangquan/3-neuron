# What is a loss function?

[Index](README.md) · [Prev](07-why-neurons.md) · [Next](09-activation.md) · [မြန်မာမူ](../mm/08-loss.md) · [中文版](../cn/08-loss.md)

---

![Loss MSE](../assets/07-loss-mse.svg)


A **loss function** scores how wrong the model is.  
Training’s job is to **make that score smaller**.

```text
inputs → model → prediction
                      ↓
              loss(prediction, actual)  →  one number (lower = better)
                      ↓
              backprop + optimizer update weights
```

| Idea | Meaning |
|------|---------|
| Prediction | What the network guessed (price) |
| Actual / target | True label from the dataset |
| Loss | Single number measuring the gap |
| Goal | Minimize loss by changing weights |

Without a loss, the network has no signal for “good” vs “bad.”

### Why MSE here?

This task is **regression** (predict a continuous price), so we use **MSE** — Mean Squared Error:

```text
MSE = mean( (predicted − actual)² )
```

- Gap of `10` → penalty `100`  
- Gap of `100` → penalty `10_000`  

Squaring punishes **large** mistakes more than small ones.

In code (`src/train.py`):

```python
loss_fn = nn.MSELoss()
loss = loss_fn(pred, y_train_n)  # on normalized prices
```

### Other common loss functions

| Loss | Formula (idea) | Best for | Notes |
|------|----------------|----------|-------|
| **MSE** (L2) | mean `(pred − y)²` | Regression | **This project.** Punishes large errors hard |
| **MAE** (L1) | mean `\|pred − y\|` | Regression | Linear penalty; more robust to outliers |
| **Huber** | MSE for small gaps, MAE for large | Regression | Compromise between MSE and MAE |
| **Smooth L1** | Like Huber (used in detection) | Regression / boxes | Similar tradeoff; common in vision |
| **RMSE** | `√MSE` | Regression metric | Same ranking as MSE; often for reporting |
| **MAPE** | mean `\|pred − y\| / \|y\|` | Relative error | Scale-free %; unstable near y≈0 |
| **Binary cross-entropy** | log-prob of 0/1 label | Binary classification | Spam / yes-no, etc. |
| **Cross-entropy** (NLL) | −log p(correct class) | Multi-class | Image net, NLP classifiers |
| **Sparse categorical CE** | CE with integer class ids | Multi-class | Same idea; labels as ints |
| **KL divergence** | distance between distributions | Distillation / probs | “How different are two distributions?” |
| **CTC** | alignment-free sequence loss | Speech / OCR | Variable-length sequences |
| **Contrastive / InfoNCE** | pull similar, push different | Embeddings / SSL | Similarity learning |

Rule of thumb:

- **Numbers out** (price, temperature) → MSE / MAE / Huber  
- **Classes out** (cat/dog, token id) → cross-entropy  
- **This repo** → MSE, because output is one continuous price

---

---

[Index](README.md) · [Prev](07-why-neurons.md) · [Next](09-activation.md) · [မြန်မာမူ](../mm/08-loss.md) · [中文版](../cn/08-loss.md)
