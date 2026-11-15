# What is a gradient?

[Index](README.md) · [Prev](10-softmax.md) · [Next](12-backprop.md) · [မြန်မာမူ](../mm/11-gradient.md) · [中文版](../cn/11-gradient.md)

---

![Gradient](../assets/10-gradient.svg)


A **gradient** is the **slope** of the loss with respect to a parameter — how fast the loss changes if you nudge that weight or bias.

```text
gradient of w  =  ∂loss / ∂w
```

| Gradient | Meaning | What Adam tends to do |
|----------|---------|------------------------|
| Positive (`> 0`) | Raising \(w\) **increases** loss | Decrease \(w\) |
| Negative (`< 0`) | Raising \(w\) **decreases** loss | Increase \(w\) |
| Near zero | Loss barely depends on \(w\) right now | Tiny update |

Mental picture: loss is a hilly landscape; each weight is a coordinate.  
The gradient is the **steepest uphill** direction. Training steps **downhill**.

```text
loss
  ↑    ╲
  │     ╲ ← slope = gradient
  │      ╲
  └───────●──────→ weight
         current w
```

In PyTorch, after `loss.backward()`, each parameter has `.grad` = that gradient.  
Adam reads `.grad` and updates the parameter.

Gradient ≠ weight.  
Weight = the value stored in the model.  
Gradient = a temporary “arrow” saying how to change it this step.

### Tiny numeric example

Suppose one weight \(w = 2.0\) and, for this batch, MSE loss = `0.50`.

If increasing \(w\) a little makes loss worse:

```text
∂loss/∂w  ≈  +0.8     # gradient
Adam step ≈  w − lr × (scaled gradient)
          →  w gets smaller
```

If the gradient were `-0.8`, Adam would increase \(w\).

In code:

```python
loss.backward()           # fills weight.grad  (= gradient)
print(some_weight.grad)   # e.g. tensor(0.8)
opt.step()                # uses that gradient to update weight
opt.zero_grad()           # clear grads before the next step
```

Chain: **loss** scores error → **gradient** says direction → **Adam** moves the **parameter**.

---

---

[Index](README.md) · [Prev](10-softmax.md) · [Next](12-backprop.md) · [မြန်မာမူ](../mm/11-gradient.md) · [中文版](../cn/11-gradient.md)
