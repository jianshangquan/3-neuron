# Adam vs optimizer vs backpropagation

[Index](README.md) · [Prev](13-adam.md) · [Next](15-epoch.md) · [မြန်မာမူ](../mm/14-optimizer-compare.md) · [中文版](../cn/14-optimizer-compare.md)

---

![Adam vs optimizer vs backprop](../assets/13-optimizer-compare.svg)


These three words are related but **not the same**:

| Term | What it is | Job | In this code |
|------|------------|-----|--------------|
| **Gradient** | Slope of loss vs a weight | “How sensitive is loss to this weight?” | `param.grad` after backward |
| **Backpropagation** | Algorithm to compute **gradients** | “Which way should each weight change?” | `loss.backward()` |
| **Optimizer** | Family of algorithms that **apply** those gradients | “Update the weights somehow” | `torch.optim.*` |
| **Adam** | One specific **optimizer** | “Update with adaptive momentum steps” | `torch.optim.Adam(...)` then `opt.step()` |

```text
 predict → loss
              │
              ▼
     ┌────────────────────┐
     │  backpropagation   │  computes gradients
     └────────────────────┘
              │
              ▼  .grad on each weight
     ┌────────────────────┐
     │     optimizer      │  general role: apply update
     │   ┌────────────┐   │
     │   │    Adam    │   │  ← one choice (also: SGD, RMSprop, …)
     │   └────────────┘   │
     └────────────────────┘
              │
              ▼
         new weights
```

Quick rules:

- **Backprop** does **not** change weights — it only fills in gradients.  
- An **optimizer** is the general role (the “updater”).  
- **Adam** is one brand of updater (others: SGD, RMSprop, AdaGrad, …).  

One-liner: **backprop = direction**, **optimizer = updater**, **Adam = our updater**.

### List of optimizers and when to use

![Optimizers list](../assets/19-optimizers-list.svg)

Each graph below is a **schematic** loss–step curve (not a real training log) to show how the descent *tends* to look.

#### SGD

![SGD](../assets/21-opt-sgd.svg)

`w ← w − lr × grad` · baselines / fine-tune · careful `lr`; can be noisy.

#### SGD + momentum

![SGD + momentum](../assets/21-opt-sgd-momentum.svg)

Remembers recent gradients · CNNs · still needs `lr` schedule care.

#### Adam ★ (this project)

![Adam](../assets/21-opt-adam.svg)

Adaptive lr + 1st/2nd moments · **default for most deep learning** · used here.

#### AdamW

![AdamW](../assets/21-opt-adamw.svg)

Adam + decoupled weight decay · Transformers / LLMs · prefer when using weight decay.

#### RMSprop

![RMSprop](../assets/21-opt-rmsprop.svg)

Adapts from grad² average · RNNs / some RL · less common than Adam now.

#### AdaGrad

![AdaGrad](../assets/21-opt-adagrad.svg)

Accumulates all past grad² · sparse features · effective lr shrinks; can stall.

#### AdaDelta

![AdaDelta](../assets/21-opt-adadelta.svg)

AdaGrad-like with less manual `lr` · less popular today.

#### Nadam

![Nadam](../assets/21-opt-nadam.svg)

Adam + Nesterov · try if Adam plateaus · usually try AdamW first.

#### LBFGS

![LBFGS](../assets/21-opt-lbfgs.svg)

Second-order / quasi-Newton · small full-batch problems · memory-heavy.

#### Lion

![Lion](../assets/21-opt-lion.svg)

Sign-based updates · large-model experiments · newer.

All side-by-side:

![Optimizer trajectories](../assets/21-optimizer-graphs.svg)

Rule of thumb for this repo-sized work:

1. Start with **Adam** (or **AdamW** if you add weight decay)  
2. Try **SGD + momentum** if you need a strong, simple baseline  
3. Reach for others only when you have a clear reason (sparse data → AdaGrad, tiny smooth problem → LBFGS, …)

Here we use **Adam** because the network is tiny, the task is regression, and we want fast stable convergence without hand-tuning schedules.

---

---

[Index](README.md) · [Prev](13-adam.md) · [Next](15-epoch.md) · [မြန်မာမူ](../mm/14-optimizer-compare.md) · [中文版](../cn/14-optimizer-compare.md)
