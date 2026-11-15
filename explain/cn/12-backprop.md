# 什么是反向传播（backpropagation）？

[目录](README.md) · [上一篇](11-gradient.md) · [下一篇](13-adam.md) · [English](../en/12-backprop.md) · [မြန်မာမူ](../mm/12-backprop.md)

---

![反向传播](../assets/11-backprop.svg)


**Backpropagation**（“backprop”）回答的问题是：

> 如果我把这个权重稍微改一点，loss 会升还是降——以及差多少？

它为每个权重计算**梯度**：loss 相对该权重的斜率。

### 前向 vs 反向

```text
FORWARD  （预测）
  year, area → 隐藏神经元 → price → loss

BACKWARD （责任分配）
  loss → 输出错多少？ → 每个隐藏神经元错多少？
       → 每个权重该怎么改？
```

1. **前向传播** — 跑网络、得到预测、算 loss  
2. **反向传播** — 从 loss 出发，用链式法则**往回**穿过各层  
3. **更新** — 优化器（Adam）沿梯度反方向微调权重以降低 loss  

### 小直觉

假设增大权重 \(w\) 会让预测价格偏高，于是 MSE 上升。  
反向传播给出 \(\partial \text{loss} / \partial w > 0\)。  
Adam 就会把 \(w\) **略微减小**。

PyTorch 帮你做这些：

```python
loss.backward()   # 反向传播：给每个权重填 .grad
opt.step()        # Adam：应用这些梯度
```

在这个 3 神经元网络中，反向传播路径：

```text
MSE loss
   ↑
output Linear(3→1) 权重/偏置
   ↑
ReLU
   ↑
hidden Linear(2→3) 权重/偏置
   ↑
year, area
```

没有反向传播就没有学习。Loss 告诉你“错多少”；反向传播告诉每个权重“往哪边动”。

---

---

[目录](README.md) · [上一篇](11-gradient.md) · [下一篇](13-adam.md) · [English](../en/12-backprop.md) · [မြန်မာမူ](../mm/12-backprop.md)
