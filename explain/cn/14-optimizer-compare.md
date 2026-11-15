# Adam vs 优化器 vs 反向传播

[目录](README.md) · [上一篇](13-adam.md) · [下一篇](15-epoch.md) · [English](../en/14-optimizer-compare.md) · [မြန်မာမူ](../mm/14-optimizer-compare.md)

---

![Adam vs 优化器 vs 反向传播](../assets/13-optimizer-compare.svg)


这三个词相关，但**不是一回事**：

| 术语 | 是什么 | 工作 | 本代码 |
|------|------------|-----|--------------|
| **Gradient** | loss 对权重的斜率 | “loss 对该权重有多敏感？” | backward 后的 `param.grad` |
| **Backpropagation** | 计算**梯度**的算法 | “每个权重往哪改？” | `loss.backward()` |
| **Optimizer** | **应用**这些梯度的算法家族 | “用某种方式更新权重” | `torch.optim.*` |
| **Adam** | 某一种**具体优化器** | “用自适应动量步长更新” | `torch.optim.Adam(...)` 再 `opt.step()` |

```text
 predict → loss
              │
              ▼
     ┌────────────────────┐
     │  backpropagation   │  计算梯度
     └────────────────────┘
              │
              ▼  每个权重上的 .grad
     ┌────────────────────┐
     │     optimizer      │  总角色：执行更新
     │   ┌────────────┐   │
     │   │    Adam    │   │  ← 一种选择（还有 SGD、RMSprop …）
     │   └────────────┘   │
     └────────────────────┘
              │
              ▼
         新权重
```

速记：

- **Backprop** **不**改权重——只填梯度。  
- **Optimizer** 是总角色（“更新者”）。  
- **Adam** 是更新者的一个品牌（还有 SGD、RMSprop、AdaGrad …）。  

一句话：**backprop = 方向**，**optimizer = 更新者**，**Adam = 我们选的更新者**。

### 优化器列表与何时使用

![优化器列表](../assets/19-optimizers-list.cn.svg)

下面每张图是**示意**的 loss–step 曲线（不是真实训练日志），用来对比“下降时看起来怎样”。

#### SGD

![SGD](../assets/21-opt-sgd.cn.svg)

`w ← w − lr × grad` · 简单基线 / 微调 · 要仔细调 `lr`，可能慢、抖。

#### SGD + 动量

![SGD + momentum](../assets/21-opt-sgd-momentum.cn.svg)

记住近期梯度 · CNN、经典视觉 · 仍依赖 `lr` 日程。

#### Adam ★（本项目）

![Adam](../assets/21-opt-adam.cn.svg)

自适应 lr + 一、二阶矩 · **多数深度学习默认** · 本项目使用。

#### AdamW

![AdamW](../assets/21-opt-adamw.cn.svg)

Adam + 解耦 weight decay · Transformer / LLM · 用 weight decay 时优先于普通 Adam。

#### RMSprop

![RMSprop](../assets/21-opt-rmsprop.cn.svg)

用 grad² 均值适配 lr · RNN、部分 RL · 现在不如 Adam 常见。

#### AdaGrad

![AdaGrad](../assets/21-opt-adagrad.cn.svg)

累积全部过去的 grad² · 稀疏特征 / 经典 NLP · 有效 lr 会变小，可能停滞。

#### AdaDelta

![AdaDelta](../assets/21-opt-adadelta.cn.svg)

类 AdaGrad、少手动调 lr · 如今较少用。

#### Nadam

![Nadam](../assets/21-opt-nadam.cn.svg)

Adam + Nesterov · Adam 平台期时偶尔试 · 多数情况先试 AdamW。

#### LBFGS

![LBFGS](../assets/21-opt-lbfgs.cn.svg)

二阶 / 拟牛顿 · 小模型、全 batch · 占内存，不适大网。

#### Lion

![Lion](../assets/21-opt-lion.cn.svg)

基于符号的更新 · 大模型实验 · 较新。

全部对比一览：

![各优化器示意曲线](../assets/21-optimizer-graphs.cn.svg)

对本仓库规模的经验：

1. 先从 **Adam** 开始（若加 weight decay 则用 **AdamW**）  
2. 需要强而简单的基线时试 **SGD + momentum**  
3. 有明确理由再换别的（稀疏 → AdaGrad，小而平滑 → LBFGS，…）

这里用 **Adam**：网络很小、任务是回归，希望不手调日程也能快速稳定收敛。

---

---

[目录](README.md) · [上一篇](13-adam.md) · [下一篇](15-epoch.md) · [English](../en/14-optimizer-compare.md) · [မြန်မာမူ](../mm/14-optimizer-compare.md)
