# 什么是梯度（gradient）？

[目录](README.md) · [上一篇](10-softmax.md) · [下一篇](12-backprop.md) · [English](../en/11-gradient.md) · [မြန်မာမူ](../mm/11-gradient.md)

---

![梯度](../assets/10-gradient.svg)


**梯度**是 loss 相对某个参数的**斜率**——你稍微推动该权重/偏置时，loss 变化有多快。

```text
gradient of w  =  ∂loss / ∂w
```

| 梯度 | 含义 | Adam 通常怎么做 |
|----------|---------|------------------------|
| 正（`> 0`） | 增大 \(w\) 会让 loss **变大** | 减小 \(w\) |
| 负（`< 0`） | 增大 \(w\) 会让 loss **变小** | 增大 \(w\) |
| 接近 0 | 当前 loss 几乎不依赖 \(w\) | 更新很小 |

心智图像：loss 是山地；每个权重是一个坐标。  
梯度是**最陡上坡**方向。训练则往**下坡**走。

```text
loss
  ↑    ╲
  │     ╲ ← 斜率 = 梯度
  │      ╲
  └───────●──────→ weight
         当前 w
```

在 PyTorch 中，`loss.backward()` 之后每个参数的 `.grad` 就是该梯度。  
Adam 读取 `.grad` 并更新参数。

梯度 ≠ 权重。  
权重 = 模型里存的值。  
梯度 = 本步告诉你“往哪改”的临时“箭头”。

### 小数字例子

假设某个权重 \(w = 2.0\)，本 batch 的 MSE loss = `0.50`。

若略微增大 \(w\) 会让 loss 变差：

```text
∂loss/∂w  ≈  +0.8     # 梯度
Adam step ≈  w − lr × (scaled gradient)
          →  w 变小
```

若梯度是 `-0.8`，Adam 会增大 \(w\)。

代码中：

```python
loss.backward()           # 填充 weight.grad（= 梯度）
print(some_weight.grad)   # 例如 tensor(0.8)
opt.step()                # 用该梯度更新权重
opt.zero_grad()           # 下一步前清零梯度
```

链条：**loss** 打分 → **gradient** 给方向 → **Adam** 移动**参数**。

---

---

[目录](README.md) · [上一篇](10-softmax.md) · [下一篇](12-backprop.md) · [English](../en/11-gradient.md) · [မြန်မာမူ](../mm/11-gradient.md)
