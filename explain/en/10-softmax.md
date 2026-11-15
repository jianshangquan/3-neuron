# What is Softmax?

[Index](README.md) · [Prev](09-activation.md) · [Next](11-gradient.md) · [မြန်မာမူ](../mm/10-softmax.md) · [中文版](../cn/10-softmax.md)

---

![Softmax](../assets/09-softmax.svg)


**Softmax** turns raw scores (**logits**) into a **probability distribution** (each ≥ 0, all sum to 1).

```text
logits  →  softmax  →  probabilities
```

It is an **activation / normalization**, **not** a loss function.

| | Softmax | Loss (e.g. cross-entropy) |
|---|--------|---------------------------|
| Role | Make probabilities | Score how wrong you are |
| Output | Vector that sums to 1 | One error number |

Usual pairing:

```text
… → Linear → logits → Softmax → probs
                              ↓
                     Cross-entropy loss
```

In PyTorch, `CrossEntropyLoss` often does log-softmax + NLL internally — you pass **logits**, not softmax output.

### When softmax is mostly used

| Use | Why |
|-----|-----|
| **Multi-class classification** | “Which of K classes?” |
| **Language models** | Next-token probs over the vocabulary |
| **Attention weights** | Scores → weights that sum to 1 |

### When **not** to use it

| Situation | Use instead |
|-----------|-------------|
| **Regression** (this project: price) | Linear output + **MSE** |
| Binary yes/no | Often **sigmoid** + BCE |

### What people call the last layer

```text
… hidden → Linear (logits) → Softmax → class probabilities
```

Common names:

| Name | Meaning |
|------|---------|
| **Softmax layer** / **softmax output** | Last step that applies softmax |
| **Classification head** | Final map from features → class probs |
| **Output layer** | General name for the last layer |

### Softmax vs other activations (quick)

| Need | Prefer |
|------|--------|
| Hidden non-linearity | ReLU / GELU |
| One probability (0–1) | Sigmoid |
| Many classes / tokens | Softmax |
| One real number (price) | Identity (no activation) |

### This project

`ThreeNeuron` ends with `Linear(3→1)` + **MSE** — one continuous price.  
**No softmax** here (price is not a class distribution). Softmax is one activation among many; here we use **ReLU** inside, not on the output.

---

---

[Index](README.md) · [Prev](09-activation.md) · [Next](11-gradient.md) · [မြန်မာမူ](../mm/10-softmax.md) · [中文版](../cn/10-softmax.md)
