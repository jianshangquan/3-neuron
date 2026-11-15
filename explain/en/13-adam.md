# What is Adam?

[Index](README.md) · [Prev](12-backprop.md) · [Next](14-optimizer-compare.md) · [မြန်မာမူ](../mm/13-adam.md) · [中文版](../cn/13-adam.md)

---

![Adam](../assets/12-adam.svg)


**Adam** (Adaptive Moment Estimation) is the **optimizer** — the algorithm that actually **changes** weights and biases after backprop.

```text
loss.backward()   →  gradients (“which direction?”)
opt.step()        →  Adam applies the update (“how far to step?”)
```

Backprop computes gradients.  
Adam decides the **step size** for each parameter.

### Why not plain SGD?

**SGD** (Stochastic Gradient Descent) does roughly:

```text
weight ← weight − lr × gradient
```

One global learning rate `lr` for everything. That can be jumpy or slow.

**Adam** keeps two running averages per parameter:

| Moment | Tracks | Effect |
|--------|--------|--------|
| 1st (momentum) | average of gradients | smoother updates, less zigzag |
| 2nd (variance) | average of gradient² | adapts step size per weight |

So noisy gradients get smoothed, and weights with large/small gradients get different effective learning rates.

### In this project

```python
opt = torch.optim.Adam(model.parameters(), lr=0.05)
# ...
opt.zero_grad()
loss.backward()
opt.step()
```

| Piece | Role |
|-------|------|
| `lr=0.05` | Base step size (fairly large; dataset is tiny) |
| `zero_grad()` | Clear old gradients |
| `backward()` | Backprop fills `.grad` |
| `step()` | Adam updates all 13 parameters |

### Pipeline reminder

```text
predict → MSE loss → backprop (gradients) → Adam (update weights)
```

Loss = score. Backprop = direction. **Adam = how to move.**

---

---

[Index](README.md) · [Prev](12-backprop.md) · [Next](14-optimizer-compare.md) · [မြန်မာမူ](../mm/13-adam.md) · [中文版](../cn/13-adam.md)
