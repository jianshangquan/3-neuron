# 什么是 Adam？

[目录](README.md) · [上一篇](12-backprop.md) · [下一篇](14-optimizer-compare.md) · [English](../en/13-adam.md) · [မြန်မာမူ](../mm/13-adam.md)

---

![Adam](../assets/12-adam.svg)


**Adam**（Adaptive Moment Estimation）是**优化器**——在反向传播之后真正**改动**权重和偏置的算法。

```text
loss.backward()   →  梯度（“往哪边？”）
opt.step()        →  Adam 执行更新（“走多远？”）
```

反向传播计算梯度。  
Adam 决定每个参数的**步长**。

### 为什么不用普通 SGD？

**SGD**（随机梯度下降）大致是：

```text
weight ← weight − lr × gradient
```

全局一个学习率 `lr`。可能抖动或偏慢。

**Adam** 为每个参数维护两个滑动平均：

| Moment | 跟踪什么 | 效果 |
|--------|--------|------|
| 1st（动量） | 梯度均值 | 更新更平滑、少之字 |
| 2nd（方差） | 梯度平方均值 | 按权重自适应步长 |

因此噪声梯度被平滑，梯度大/小的权重有不同的有效学习率。

### 本项目中

```python
opt = torch.optim.Adam(model.parameters(), lr=0.05)
# ...
opt.zero_grad()
loss.backward()
opt.step()
```

| 部分 | 作用 |
|-------|------|
| `lr=0.05` | 基础步长（偏大；数据很小） |
| `zero_grad()` | 清空旧梯度 |
| `backward()` | 反向传播填充 `.grad` |
| `step()` | Adam 更新全部 13 个参数 |

### 流程提醒

```text
predict → MSE loss → backprop（梯度） → Adam（更新权重）
```

Loss = 分数。Backprop = 方向。**Adam = 怎么走。**

---

---

[目录](README.md) · [上一篇](12-backprop.md) · [下一篇](14-optimizer-compare.md) · [English](../en/13-adam.md) · [မြန်မာမူ](../mm/13-adam.md)
