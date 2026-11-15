# 什么是损失函数（loss）？

[目录](README.md) · [上一篇](07-why-neurons.md) · [下一篇](09-activation.md) · [English](../en/08-loss.md) · [မြန်မာမူ](../mm/08-loss.md)

---

![损失函数 MSE](../assets/07-loss-mse.svg)


**损失函数**衡量模型错得有多厉害。  
训练的目标是把这个分数**变小**。

```text
inputs → model → prediction
                      ↓
              loss(prediction, actual)  →  一个数（越小越好）
                      ↓
              反向传播 + 优化器更新权重
```

| 概念 | 含义 |
|------|---------|
| Prediction | 网络猜的结果（价格） |
| Actual / target | 数据集中的真值 |
| Loss | 衡量差距的单个数字 |
| Goal | 通过改权重最小化 loss |

没有 loss，网络就没有“好/坏”的信号。

### 为什么这里用 MSE？

这是**回归**任务（预测连续价格），所以用 **MSE**——均方误差：

```text
MSE = mean( (predicted − actual)² )
```

- 差距 `10` → 惩罚 `100`  
- 差距 `100` → 惩罚 `10_000`  

平方会更严厉地惩罚**大错误**。

代码（`src/train.py`）：

```python
loss_fn = nn.MSELoss()
loss = loss_fn(pred, y_train_n)  # 在归一化后的价格上
```

### 其他常见损失函数

| Loss | 公式（直觉） | 适合 | 备注 |
|------|----------------|----------|-------|
| **MSE** (L2) | mean `(pred − y)²` | 回归 | **本项目。** 严惩大误差 |
| **MAE** (L1) | mean `\|pred − y\|` | 回归 | 线性惩罚；对异常值更稳 |
| **Huber** | 小误差用 MSE，大误差用 MAE | 回归 | MSE 与 MAE 折中 |
| **Smooth L1** | 类似 Huber | 回归 / 检测框 | 视觉里常见 |
| **RMSE** | `√MSE` | 回归指标 | 与 MSE 排序相同；常用于汇报 |
| **MAPE** | mean `\|pred − y\| / \|y\|` | 相对误差 | 无量纲 %；y≈0 时不稳 |
| **Binary cross-entropy** | 0/1 标签的 log 概率 | 二分类 | 垃圾邮件 / 是否 等 |
| **Cross-entropy** (NLL) | −log p(正确类) | 多分类 | 图像、NLP 分类 |
| **Sparse categorical CE** | 用整数类 id 的 CE | 多分类 | 同上；标签为 int |
| **KL divergence** | 两个分布的距离 | 蒸馏 / 概率 | “两个分布差多少？” |
| **CTC** | 无需对齐的序列损失 | 语音 / OCR | 变长序列 |
| **Contrastive / InfoNCE** | 拉近相似、推远不同 | 嵌入 / 自监督 | 相似度学习 |

经验法则：

- **输出数字**（价格、温度）→ MSE / MAE / Huber  
- **输出类别**（猫/狗、token id）→ cross-entropy  
- **本仓库** → MSE，因为输出是一个连续价格

---

---

[目录](README.md) · [上一篇](07-why-neurons.md) · [下一篇](09-activation.md) · [English](../en/08-loss.md) · [မြန်မာမူ](../mm/08-loss.md)
