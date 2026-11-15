# What is backpropagation?

[Index](README.md) · [Prev](11-gradient.md) · [Next](13-adam.md) · [မြန်မာမူ](../mm/12-backprop.md) · [中文版](../cn/12-backprop.md)

---

![Backpropagation](../assets/11-backprop.svg)


**Backpropagation** (“backprop”) is the algorithm that answers:

> If I change this weight a tiny bit, does the loss go up or down — and by how much?

It computes a **gradient** for every weight: the slope of loss with respect to that weight.

### Forward vs backward

```text
FORWARD  (prediction)
  year, area → hidden neurons → price → loss

BACKWARD (blame assignment)
  loss → how wrong was output? → how wrong was each hidden neuron?
       → how should each weight change?
```

1. **Forward pass** — run the network, get a prediction, compute loss  
2. **Backward pass** — start from the loss and walk **back** through each layer using the chain rule  
3. **Update** — optimizer (Adam) nudges weights opposite the gradient to lower loss  

### Tiny intuition

Suppose raising weight \(w\) makes the predicted price too high, so MSE rises.  
Backprop gives \(\partial \text{loss} / \partial w > 0\).  
Adam then **decreases** \(w\) a little.

PyTorch does this for you:

```python
loss.backward()   # backpropagation: fill .grad on every weight
opt.step()        # Adam: apply those gradients
```

In this 3-neuron net, backprop flows:

```text
MSE loss
   ↑
output Linear(3→1) weights/bias
   ↑
ReLU
   ↑
hidden Linear(2→3) weights/bias
   ↑
year, area
```

No backprop → no learning. The loss tells you “how wrong”; backprop tells each weight “which way to move.”

---

---

[Index](README.md) · [Prev](11-gradient.md) · [Next](13-adam.md) · [မြန်မာမူ](../mm/12-backprop.md) · [中文版](../cn/12-backprop.md)
