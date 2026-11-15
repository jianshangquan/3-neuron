# What is a batch?

[Index](README.md) · [Prev](15-epoch.md) · [Next](17-step.md) · [မြန်မာမူ](../mm/16-batch.md) · [中文版](../cn/16-batch.md)

---

![Batch](../assets/15-batch.svg)


A **batch** is a **small group of training examples** used together for one forward → loss → backward → update step.

```text
full dataset
   ├── batch 1  →  predict → loss → backprop → Adam update
   ├── batch 2  →  predict → loss → backprop → Adam update
   └── ...
```

| Term | Meaning |
|------|---------|
| **Batch** | Chunk of examples in one step |
| **Batch size** | How many examples in that chunk |
| **Mini-batch** | Usual name when batch size < full dataset |
| **Full batch** | Batch size = entire train set (this project) |

### Why batch at all?

| Style | Batch size | Pros | Cons |
|-------|------------|------|------|
| **Full batch** | all N | Stable gradients | Slow / heavy on big data |
| **Mini-batch** | e.g. 32, 64 | Fast, fits GPU, noisy but useful | Need to tune size |
| **SGD (online)** | 1 | Very cheap per step | Very noisy updates |

Noise from mini-batches can help escape bad local minima; very large batches can be smoother but need careful `lr`.

### Relation to epoch

```text
steps per epoch ≈ ceil(num_train / batch_size)
```

### In this project

The train set is tiny, so we use **full batch**: every epoch feeds **all** train rows at once.

```python
pred = model(x_train)          # whole train set = one batch
loss = loss_fn(pred, y_train_n)
opt.step()                     # one update per epoch
```

So here: **batch size = n_train**, and **1 epoch = 1 step**.

---

---

[Index](README.md) · [Prev](15-epoch.md) · [Next](17-step.md) · [မြန်မာမူ](../mm/16-batch.md) · [中文版](../cn/16-batch.md)
