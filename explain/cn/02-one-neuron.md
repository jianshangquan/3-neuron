# 一个神经元

[目录](README.md) · [上一篇](01-pipeline.md) · [下一篇](03-weight.md) · [English](../en/02-one-neuron.md) · [မြန်မာမူ](../mm/02-one-neuron.md)

---

![一个神经元](../assets/02-one-neuron.svg)


输入为 \(x_1, x_2\)（此处为 year、area）时，一个神经元做：

```text
z = w1·x1 + w2·x2 + b
y = activation(z)     # 例如 ReLU: max(0, z)
```

| 符号 | 含义 |
|--------|---------|
| \(x\) | 输入（特征） |
| \(w\) | 权重（可学习） |
| \(b\) | 偏置（可学习） |
| \(z\) | 加权和 |
| activation | 非线性变换（此处为 ReLU） |
| \(y\) | 神经元输出 |

**权重**表示“这个输入有多重要”。  
**偏置**平移决策阈值。  
**ReLU**把负的 \(z\) 变成 0，让神经元可以“关掉”。

---

---

[目录](README.md) · [上一篇](01-pipeline.md) · [下一篇](03-weight.md) · [English](../en/02-one-neuron.md) · [မြန်မာမူ](../mm/02-one-neuron.md)
