# What is an activation function?

[Index](README.md) · [Prev](08-loss.md) · [Next](10-softmax.md) · [မြန်မာမူ](../mm/09-activation.md) · [中文版](../cn/09-activation.md)

---

![Activation functions](../assets/08-activation.svg)


An **activation function** is a (usually **non-linear**) function applied to a neuron’s weighted sum:

```text
z = w·x + b
y = activation(z)
```

Without activation, stacked linear layers collapse into **one** linear map.  
Activation lets the network learn **curves** and complex patterns.

| | Linear only | With activation (e.g. ReLU) |
|---|-------------|------------------------------|
| Mapping | Straight plane / line | Can bend |
| Deep stacks | Still just linear | Useful non-linear models |

### List of common activation functions (with graphs)

Each curve plots output \(y = f(z)\) vs input \(z\). Softmax is multi-class, shown as probability bars.

#### ReLU ★ (hidden layers here)

![ReLU](../assets/22-act-relu.svg)

`max(0, z)` · default for **hidden layers**.

#### Leaky ReLU

![Leaky ReLU](../assets/22-act-leaky-relu.svg)

Small slope for `z < 0` · helps “dead” ReLUs.

#### GELU

![GELU](../assets/22-act-gelu.svg)

Smooth ReLU-like · Transformers / modern NLP.

#### SiLU / Swish

![SiLU](../assets/22-act-silu.svg)

`z · sigmoid(z)` · some modern nets.

#### Tanh

![Tanh](../assets/22-act-tanh.svg)

Squash to (−1, 1) · older MLPs, some RNNs.

#### Sigmoid

![Sigmoid](../assets/22-act-sigmoid.svg)

Squash to (0, 1) · binary out / gates.

#### Softmax

![Softmax](../assets/22-act-softmax.svg)

Vector → probs (sum 1) · multi-class / attention / LM head.

#### Softplus

![Softplus](../assets/22-act-softplus.svg)

Smooth soft ReLU · occasional special cases.

#### Identity / none (output here)

![Identity](../assets/22-act-identity.svg)

`y = z` · regression output (price).

All together:

![Activation functions overview](../assets/22-activation-graphs.svg)

Rule of thumb:

- **Hidden layers** → ReLU / GELU / SiLU  
- **Binary out** → Sigmoid  
- **Multi-class out** → Softmax (+ cross-entropy)  
- **Continuous out** (price) → **no** activation on the last layer + MSE  

This project: **ReLU** on the 3 hidden neurons; **linear** (no activation) on the price output.

---

---

[Index](README.md) · [Prev](08-loss.md) · [Next](10-softmax.md) · [မြန်မာမူ](../mm/09-activation.md) · [中文版](../cn/09-activation.md)
