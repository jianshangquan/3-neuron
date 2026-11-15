# 什么是激活函数（activation）？

[目录](README.md) · [上一篇](08-loss.md) · [下一篇](10-softmax.md) · [English](../en/09-activation.md) · [မြန်မာမူ](../mm/09-activation.md)

---

![激活函数](../assets/08-activation.svg)


**激活函数**是作用在神经元加权和上的（通常**非线性**）函数：

```text
z = w·x + b
y = activation(z)
```

没有激活时，堆叠的线性层会塌成**一层**线性映射。  
有激活后，网络才能学习**弯曲**和复杂模式。

| | 仅线性 | 有激活（如 ReLU） |
|---|-------------|------------------------------|
| 映射 | 平面 / 直线 | 可以弯曲 |
| 深层堆叠 | 仍只是线性 | 有用的非线性模型 |

### 常见激活函数列表（带曲线图）

曲线图横轴是输入 \(z\)，纵轴是输出 \(y = f(z)\)。Softmax 是多类概率，用柱状图表示。

#### ReLU ★（本项目隐藏层）

![ReLU](../assets/22-act-relu.cn.svg)

`max(0, z)` · **隐藏层**默认选择。

#### Leaky ReLU

![Leaky ReLU](../assets/22-act-leaky-relu.cn.svg)

`z < 0` 时保留小斜率 · 缓解 ReLU“死神经元”。

#### GELU

![GELU](../assets/22-act-gelu.cn.svg)

平滑 ReLU 风格 · Transformer / 现代 NLP。

#### SiLU / Swish

![SiLU](../assets/22-act-silu.cn.svg)

`z · sigmoid(z)` · 一些现代网络。

#### Tanh

![Tanh](../assets/22-act-tanh.cn.svg)

压到 (−1, 1) · 较老 MLP、部分 RNN。

#### Sigmoid

![Sigmoid](../assets/22-act-sigmoid.cn.svg)

压到 (0, 1) · 二分类输出 / 门控。

#### Softmax

![Softmax](../assets/22-act-softmax.cn.svg)

向量 → 概率（和为 1）· 多分类 / 注意力 / LM 头。

#### Softplus

![Softplus](../assets/22-act-softplus.cn.svg)

平滑 soft ReLU · 少数特殊情况。

#### Identity / 无（本项目输出层）

![Identity](../assets/22-act-identity.cn.svg)

`y = z` · 回归输出（价格）。

全部对比：

![激活函数总览](../assets/22-activation-graphs.cn.svg)

经验法则：

- **隐藏层** → ReLU / GELU / SiLU  
- **二分类输出** → Sigmoid  
- **多分类输出** → Softmax（+ cross-entropy）  
- **连续输出**（价格）→ 最后一层**不要**激活 + MSE  

本项目：3 个隐藏神经元用 **ReLU**；价格输出为 **线性**（无激活）。

---

---

[目录](README.md) · [上一篇](08-loss.md) · [下一篇](10-softmax.md) · [English](../en/09-activation.md) · [မြန်မာမူ](../mm/09-activation.md)
