# 训练（神经元如何“学习”）

[目录](README.md) · [上一篇](17-step.md) · [下一篇](19-mental-picture.md) · [English](../en/18-training.md) · [မြန်မာမူ](../mm/18-training.md)

---

![训练循环](../assets/17-train-loop.svg)


1. 用 year + area 预测价格（**forward**）  
2. 用 **loss**（**MSE**）衡量误差  
3. **Backprop** 为每个权重算梯度  
4. **Adam** 每个 epoch 稍微更新权重  

足够多的 epoch 之后，三个隐藏神经元 + 输出神经元就编码出一个粗糙的房价函数。

---

---

[目录](README.md) · [上一篇](17-step.md) · [下一篇](19-mental-picture.md) · [English](../en/18-training.md) · [မြန်မာမူ](../mm/18-training.md)
