# In this repo: three hidden neurons

[Index](README.md) · [Prev](05-parameter.md) · [Next](07-why-neurons.md) · [မြန်မာမူ](../mm/06-architecture.md) · [中文版](../cn/06-architecture.md)

---

![ThreeNeuron architecture](../assets/06-three-neuron.svg)


`ThreeNeuron` in `src/model.py`:

```text
year, area
    │
    ▼
 Linear(2 → 3)     ← 3 hidden neurons (each sees both inputs)
    │
  ReLU
    │
 Linear(3 → 1)     ← output neuron → predicted price
```

- **Hidden layer** = 3 neurons that invent intermediate features from year + area  
- **Output neuron** = combines those 3 signals into one price  

Total trainable parameters: **13**  
(`2×3 + 3` biases for hidden + `3×1 + 1` for output)

---

---

[Index](README.md) · [Prev](05-parameter.md) · [Next](07-why-neurons.md) · [မြန်မာမူ](../mm/06-architecture.md) · [中文版](../cn/06-architecture.md)
