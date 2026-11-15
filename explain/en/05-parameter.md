# What is a parameter?

[Index](README.md) · [Prev](04-bias.md) · [Next](06-architecture.md) · [မြန်မာမူ](../mm/05-parameter.md) · [中文版](../cn/05-parameter.md)

---

![Parameter](../assets/05-parameter.svg)


A **parameter** is any number inside the model that training **learns** — mainly **weights** and **biases**.

```text
parameters = weights + biases
```

| Kind | Examples | Learned? |
|------|----------|----------|
| **Parameters** | Weights, biases | Yes (by Adam) |
| **Hyperparameters** | LR, epochs, batch size, hidden size `3` | No — you choose them |
| **Activations** | ReLU outputs | Computed each forward; not stored as “the model” |

People say “a 13-parameter model” meaning: 13 learnable numbers.

### In this project

```text
Linear(2→3):  6 weights + 3 biases =  9
Linear(3→1):  3 weights + 1 bias  =  4
──────────────────────────────────────
Total parameters                  = 13
```

```python
n_params = sum(p.numel() for p in model.parameters())  # → 13
```

`model.pt` stores those parameters (plus normalize mean/std for predict).  
Hyperparameters like `EPOCHS=400` and `LR=0.05` live in `config.py` — not inside the checkpoint as learned values.

---

---

[Index](README.md) · [Prev](04-bias.md) · [Next](06-architecture.md) · [မြန်မာမူ](../mm/05-parameter.md) · [中文版](../cn/05-parameter.md)
