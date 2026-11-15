# What is a weight?

[Index](README.md) · [Prev](02-one-neuron.md) · [Next](04-bias.md) · [မြန်မာမူ](../mm/03-weight.md) · [中文版](../cn/03-weight.md)

---

![Weight](../assets/03-weight.svg)


A **weight** is a number the model multiplies by an input (or by a previous neuron’s output).  
It is the main thing training **learns** and stores in the checkpoint.

```text
contribution = weight × input
z = (w1 × year) + (w2 × area) + bias
```

| | Weight \(w\) | Bias \(b\) |
|---|--------------|------------|
| Role | “How strongly does this signal count?” | “Shift the result up/down” |
| Multiplies input? | Yes | No (added after) |
| Learned? | Yes | Yes |

### Intuition

- Large positive \(w\) for **area** → bigger house ⇒ push price **up**  
- Near-zero \(w\) → that input is mostly ignored  
- Negative \(w\) → when that input rises, the neuron’s signal falls  

Weights start **random**. Loss + backprop + Adam slowly rewrite them so predictions match real prices.

### Where weights live in this project

```text
Linear(2 → 3)   →  2×3 = 6 weights  (+ 3 biases)
Linear(3 → 1)   →  3×1 = 3 weights  (+ 1 bias)
                  ─────────────────
                  13 parameters total (saved in output/model.pt)
```

So “training the network” ≈ “finding good weights (and biases).”

---

---

[Index](README.md) · [Prev](02-one-neuron.md) · [Next](04-bias.md) · [မြန်မာမူ](../mm/03-weight.md) · [中文版](../cn/03-weight.md)
