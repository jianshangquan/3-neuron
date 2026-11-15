# What is a step?

[Index](README.md) · [Prev](16-batch.md) · [Next](18-training.md) · [မြန်မာမူ](../mm/17-step.md) · [中文版](../cn/17-step.md)

---

![Step](../assets/16-step.svg)


A **step** (also called an **iteration**) is **one optimizer update** — one time Adam changes the weights.

```text
one step =
  take a batch
  → forward (predict)
  → compute loss
  → backward (gradients)
  → opt.step()          ← this is the “step”
```

| Term | Counts |
|------|--------|
| **Step** | How many times weights were updated |
| **Epoch** | How many full passes over the data |
| **Batch** | The examples used inside one step |

### How they fit together

```text
steps_per_epoch ≈ ceil(train_size / batch_size)
total_steps     ≈ steps_per_epoch × epochs
```

| Setup | Train size | Batch size | Steps / epoch | 400 epochs |
|-------|------------|------------|---------------|------------|
| This project (full batch) | 240 | 240 | **1** | **400 steps** |
| Mini-batch example | 240 | 30 | 8 | 3200 steps |
| Online SGD | 240 | 1 | 240 | 96_000 steps |

### In this project

```python
opt.step()   # ← one training step
```

Because we use the full train set each time, **one epoch = one step**.  
Logs may show time/eta by epoch; in bigger models you often log by **step** (`step 1500/10000`).

---

---

[Index](README.md) · [Prev](16-batch.md) · [Next](18-training.md) · [မြန်မာမူ](../mm/17-step.md) · [中文版](../cn/17-step.md)
