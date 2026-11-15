# What is an epoch?

[Index](README.md) · [Prev](14-optimizer-compare.md) · [Next](16-batch.md) · [မြန်မာမူ](../mm/15-epoch.md) · [中文版](../cn/15-epoch.md)

---

![Epoch](../assets/14-epoch.svg)


An **epoch** is **one full pass** over the training data.

```text
epoch 1: see all training examples → update weights along the way
epoch 2: see all training examples again → update again
...
epoch N: repeat until loss is good enough
```

| Term | Meaning |
|------|---------|
| **Epoch** | One complete pass through the train set |
| **Step / iteration** | One optimizer update (often one batch) |
| **Batch** | A chunk of examples used in one step |
| **Batch size** | How many examples per step |

### Example

If you have 300 houses and batch size 300 (full batch, like this project):

```text
1 epoch  =  1 step   (one update after seeing everyone)
400 epochs = 400 steps
```

If you had batch size 30 instead:

```text
1 epoch  =  300/30 = 10 steps
400 epochs = 4000 steps
```

More epochs ⇒ more chances to learn, but too many can **overfit** (memorize train, fail on test).

### In this project

```python
for epoch in range(1, EPOCHS + 1):  # EPOCHS = 400
    pred = model(x_train)
    loss = loss_fn(pred, y_train_n)
    ...
    opt.step()
```

Logs like `epoch 100/400` mean: finished the 100th full pass; 300 left.

---

---

[Index](README.md) · [Prev](14-optimizer-compare.md) · [Next](16-batch.md) · [မြန်မာမူ](../mm/15-epoch.md) · [中文版](../cn/15-epoch.md)
