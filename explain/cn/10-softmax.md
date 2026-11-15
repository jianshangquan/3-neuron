# 什么是 Softmax？

[目录](README.md) · [上一篇](09-activation.md) · [下一篇](11-gradient.md) · [English](../en/10-softmax.md) · [မြန်မာမူ](../mm/10-softmax.md)

---

![Softmax](../assets/09-softmax.svg)


**Softmax** 把原始分数（**logits**）变成**概率分布**（每个 ≥ 0，总和为 1）。

```text
logits  →  softmax  →  probabilities
```

它是**激活 / 归一化**，**不是**损失函数。

| | Softmax | Loss（如 cross-entropy） |
|---|--------|---------------------------|
| 作用 | 变成概率 | 衡量错得有多厉害 |
| 输出 | 总和为 1 的向量 | 一个误差数字 |

常见搭配：

```text
… → Linear → logits → Softmax → probs
                              ↓
                     Cross-entropy loss
```

在 PyTorch 中，`CrossEntropyLoss` 常在内部做 log-softmax + NLL——你传入的是 **logits**，不是 softmax 输出。

### Softmax 最常用于

| 用途 | 原因 |
|-----|-----|
| **多分类** | “K 类里是哪一类？” |
| **语言模型** | 词表上的下一 token 概率 |
| **注意力权重** | 分数 → 和为 1 的权重 |

### 何时**不要**用

| 场景 | 改用 |
|-----------|-------------|
| **回归**（本项目：价格） | 线性输出 + **MSE** |
| 二分类是否 | 常用 **sigmoid** + BCE |

### 最后一层怎么称呼

```text
… hidden → Linear (logits) → Softmax → class probabilities
```

常见名称：

| 名称 | 含义 |
|------|---------|
| **Softmax layer** / **softmax output** | 施加 softmax 的最后一步 |
| **Classification head** | 特征 → 类别概率的最终部分 |
| **Output layer** | 最后一层的统称 |

### Softmax 与其他激活（速查）

| 需求 | 更适合 |
|------|--------|
| 隐藏层非线性 | ReLU / GELU |
| 单个概率 (0–1) | Sigmoid |
| 多类 / 多 token | Softmax |
| 一个实数（价格） | Identity（无激活） |

### 本项目

`ThreeNeuron` 以 `Linear(3→1)` + **MSE** 结束——一个连续价格。  
这里**没有 softmax**（价格不是类别分布）。Softmax 只是众多激活之一；这里内部用 **ReLU**，输出层不用。

---

---

[目录](README.md) · [上一篇](09-activation.md) · [下一篇](11-gradient.md) · [English](../en/10-softmax.md) · [မြန်မာမူ](../mm/10-softmax.md)
