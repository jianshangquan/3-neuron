# Training (how a neuron “learns”)

[Index](README.md) · [Prev](17-step.md) · [Next](19-mental-picture.md) · [မြန်မာမူ](../mm/18-training.md) · [中文版](../cn/18-training.md)

---

![Training loop](../assets/17-train-loop.svg)


1. Predict price from year + area (**forward**)  
2. Measure error with the **loss** (**MSE**)  
3. **Backprop** computes a gradient for each weight  
4. **Adam** updates weights a little each epoch  

After enough epochs, the three hidden neurons + output neuron encode a rough house-price function.

---

---

[Index](README.md) · [Prev](17-step.md) · [Next](19-mental-picture.md) · [မြန်မာမူ](../mm/18-training.md) · [中文版](../cn/18-training.md)
