# One neuron

[Index](README.md) · [Prev](01-pipeline.md) · [Next](03-weight.md) · [မြန်မာမူ](../mm/02-one-neuron.md) · [中文版](../cn/02-one-neuron.md)

---

![One neuron](../assets/02-one-neuron.svg)


A single neuron with inputs \(x_1, x_2\) (here: year, area) does:

```text
z = w1·x1 + w2·x2 + b
y = activation(z)     # e.g. ReLU: max(0, z)
```

| Symbol | Meaning |
|--------|---------|
| \(x\) | Inputs (features) |
| \(w\) | Weights (learned) |
| \(b\) | Bias (learned) |
| \(z\) | Weighted sum |
| activation | Non-linear squash (ReLU here) |
| \(y\) | Neuron output |

**Weights** say “how much this input matters.”  
**Bias** shifts the decision threshold.  
**ReLU** turns negative \(z\) into 0 so the neuron can “switch off.”

---

---

[Index](README.md) · [Prev](01-pipeline.md) · [Next](03-weight.md) · [မြန်မာမူ](../mm/02-one-neuron.md) · [中文版](../cn/02-one-neuron.md)
