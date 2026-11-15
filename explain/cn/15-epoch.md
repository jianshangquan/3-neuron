# 什么是 epoch？

[目录](README.md) · [上一篇](14-optimizer-compare.md) · [下一篇](16-batch.md) · [English](../en/15-epoch.md) · [မြန်မာမူ](../mm/15-epoch.md)

---

![Epoch](../assets/14-epoch.svg)


**Epoch** 是对训练数据的**一整轮完整遍历**。

```text
epoch 1: 看完所有训练样本 → 途中更新权重
epoch 2: 再看完所有训练样本 → 再更新
...
epoch N: 重复直到 loss 足够好
```

| 术语 | 含义 |
|------|---------|
| **Epoch** | 完整过一遍训练集 |
| **Step / iteration** | 一次优化器更新（常对应一个 batch） |
| **Batch** | 一步里用到的样本块 |
| **Batch size** | 每步多少样本 |

### 例子

若有 300 套房子，batch size 300（全量 batch，像本项目）：

```text
1 epoch  =  1 step   （看完所有人后更新一次）
400 epochs = 400 steps
```

若 batch size 为 30：

```text
1 epoch  =  300/30 = 10 steps
400 epochs = 4000 steps
```

更多 epoch ⇒ 更多学习机会，但太多可能**过拟合**（记住训练集、测试集变差）。

### 本项目中

```python
for epoch in range(1, EPOCHS + 1):  # EPOCHS = 400
    pred = model(x_train)
    loss = loss_fn(pred, y_train_n)
    ...
    opt.step()
```

日志里的 `epoch 100/400` 表示：第 100 轮完整遍历已完成；还剩 300。

---

---

[目录](README.md) · [上一篇](14-optimizer-compare.md) · [下一篇](16-batch.md) · [English](../en/15-epoch.md) · [မြန်မာမူ](../mm/15-epoch.md)
