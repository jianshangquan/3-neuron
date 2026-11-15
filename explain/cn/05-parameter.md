# 什么是参数（parameter）？

[目录](README.md) · [上一篇](04-bias.md) · [下一篇](06-architecture.md) · [English](../en/05-parameter.md) · [မြန်မာမူ](../mm/05-parameter.md)

---

![参数](../assets/05-parameter.svg)


**参数**是模型内部由训练**学出来**的数字——主要是**权重**和**偏置**。

```text
parameters = weights + biases
```

| 类型 | 例子 | 是否学习？ |
|------|----------|----------|
| **Parameters（参数）** | 权重、偏置 | 是（由 Adam） |
| **Hyperparameters（超参数）** | 学习率、epoch、batch size、隐藏层 `3` | 否——你来选 |
| **Activations（激活值）** | ReLU 输出 | 每次前向计算；不算“模型本身” |

人们说“13 参数模型”意思是：有 13 个可学习数字。

### 本项目中

```text
Linear(2→3):  6 权重 + 3 偏置 =  9
Linear(3→1):  3 权重 + 1 偏置 =  4
──────────────────────────────────────
参数总数                      = 13
```

```python
n_params = sum(p.numel() for p in model.parameters())  # → 13
```

`model.pt` 保存这些参数（以及预测用的 normalize mean/std）。  
`EPOCHS=400`、`LR=0.05` 这类超参数在 `config.py` 里——不是 checkpoint 里“学出来”的值。

---

---

[目录](README.md) · [上一篇](04-bias.md) · [下一篇](06-architecture.md) · [English](../en/05-parameter.md) · [မြန်မာမူ](../mm/05-parameter.md)
