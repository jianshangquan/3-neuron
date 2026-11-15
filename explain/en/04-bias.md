# What is a bias?

[Index](README.md) · [Prev](03-weight.md) · [Next](05-parameter.md) · [မြန်မာမူ](../mm/04-bias.md) · [中文版](../cn/04-bias.md)

---

![Bias](../assets/04-bias.svg)


A **bias** is a number **added** after the weighted inputs.  
It lets the neuron fire even when all inputs are zero — a learnable offset.

```text
z = (w1 × year) + (w2 × area) + b
                                 ↑
                               bias
```

Without bias, the neuron is forced through the origin: if every input is 0, output contribution is 0.  
With bias, the “decision surface” can shift up or down.

### Weight vs bias

| | Weight | Bias |
|---|--------|------|
| Operation | Multiply by a signal | Add a constant |
| Depends on input value? | Yes | No |
| Intuition | “How much does this feature matter?” | “What’s the baseline level?” |
| Count in this model | 9 (6 + 3) | 4 (3 + 1) |

### Intuition for house prices

Even after year and area are normalized near 0, prices still have a typical level.  
Bias helps the output neuron sit at a sensible baseline price; weights then bend that baseline using year and area.

Like weights, biases start random and are updated by backprop + Adam.  
They are also saved inside `output/model.pt`.

---

---

[Index](README.md) · [Prev](03-weight.md) · [Next](05-parameter.md) · [မြန်မာမူ](../mm/04-bias.md) · [中文版](../cn/04-bias.md)
