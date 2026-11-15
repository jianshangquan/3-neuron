# 本仓库：三个隐藏神经元

[目录](README.md) · [上一篇](05-parameter.md) · [下一篇](07-why-neurons.md) · [English](../en/06-architecture.md) · [မြန်မာမူ](../mm/06-architecture.md)

---

![ThreeNeuron 结构](../assets/06-three-neuron.svg)


`src/model.py` 中的 `ThreeNeuron`：

```text
year, area
    │
    ▼
 Linear(2 → 3)     ← 3 个隐藏神经元（各自看到两个输入）
    │
  ReLU
    │
 Linear(3 → 1)     ← 输出神经元 → 预测价格
```

- **隐藏层** = 从 year + area 发明中间特征的 3 个神经元  
- **输出神经元** = 把这 3 路信号合成一个价格  

可训练参数总数：**13**  
（隐藏层 `2×3 + 3` 偏置 + 输出 `3×1 + 1`）

---

---

[目录](README.md) · [上一篇](05-parameter.md) · [下一篇](07-why-neurons.md) · [English](../en/06-architecture.md) · [မြန်မာမူ](../mm/06-architecture.md)
