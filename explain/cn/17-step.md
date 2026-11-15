# 什么是 step？

[目录](README.md) · [上一篇](16-batch.md) · [下一篇](18-training.md) · [English](../en/17-step.md) · [မြန်မာမူ](../mm/17-step.md)

---

![Step](../assets/16-step.svg)


**Step**（也称 **iteration**）是**一次优化器更新**——Adam 改一次权重。

```text
一步 =
  取一个 batch
  → forward（预测）
  → 计算 loss
  → backward（梯度）
  → opt.step()          ← 这就是 “step”
```

| 术语 | 计的是什么 |
|------|--------|
| **Step** | 权重被更新了多少次 |
| **Epoch** | 完整遍历数据多少轮 |
| **Batch** | 一步里用到的样本 |

### 它们如何合在一起

```text
steps_per_epoch ≈ ceil(train_size / batch_size)
total_steps     ≈ steps_per_epoch × epochs
```

| 设置 | 训练量 | Batch size | Steps / epoch | 400 epochs |
|-------|------------|------------|---------------|------------|
| 本项目（全量 batch） | 240 | 240 | **1** | **400 steps** |
| Mini-batch 例子 | 240 | 30 | 8 | 3200 steps |
| Online SGD | 240 | 1 | 240 | 96_000 steps |

### 本项目中

```python
opt.step()   # ← 一次训练 step
```

因为每次用全部训练集，所以 **one epoch = one step**。  
本 demo 按 epoch 打日志；更大模型常按 **step** 打日志（`step 1500/10000`）。

---

---

[目录](README.md) · [上一篇](16-batch.md) · [下一篇](18-training.md) · [English](../en/17-step.md) · [မြန်မာမူ](../mm/17-step.md)
