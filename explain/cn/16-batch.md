# 什么是 batch？

[目录](README.md) · [上一篇](15-epoch.md) · [下一篇](17-step.md) · [English](../en/16-batch.md) · [မြန်မာမူ](../mm/16-batch.md)

---

![Batch](../assets/15-batch.svg)


**Batch** 是一起用于一次 forward → loss → backward → update 的**一小批训练样本**。

```text
完整数据集
   ├── batch 1  →  predict → loss → backprop → Adam update
   ├── batch 2  →  predict → loss → backprop → Adam update
   └── ...
```

| 术语 | 含义 |
|------|---------|
| **Batch** | 一步里用的样本块 |
| **Batch size** | 该块里有多少样本 |
| **Mini-batch** | batch size < 全数据时的常用叫法 |
| **Full batch** | batch size = 整个训练集（本项目） |

### 为什么要 batch？

| 风格 | Batch size | 优点 | 缺点 |
|-------|------------|------|------|
| **Full batch** | 全部 N | 梯度稳定 | 大数据上慢 / 重 |
| **Mini-batch** | 如 32、64 | 快、适配 GPU、噪声有时有用 | 需调大小 |
| **SGD（online）** | 1 | 每步很便宜 | 更新非常吵 |

Mini-batch 噪声有助于跳出坏的局部极小；batch 过大更平滑，但要小心 `lr`。

### 与 epoch 的关系

```text
steps per epoch ≈ ceil(num_train / batch_size)
```

### 本项目中

训练集很小，所以用**全量 batch**：每个 epoch 一次喂入**全部**训练行。

```python
pred = model(x_train)          # 整个训练集 = 一个 batch
loss = loss_fn(pred, y_train_n)
opt.step()                     # 每个 epoch 更新一次
```

因此这里：**batch size = n_train**，且 **1 epoch = 1 step**。

---

---

[目录](README.md) · [上一篇](15-epoch.md) · [下一篇](17-step.md) · [English](../en/16-batch.md) · [မြန်မာမူ](../mm/16-batch.md)
