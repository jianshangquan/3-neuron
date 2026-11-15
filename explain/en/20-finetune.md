# What is fine-tuning?

[Index](README.md) · [Prev](19-mental-picture.md) · [Next](21-quantization.md) · [မြန်မာမူ](../mm/20-finetune.md) · [中文版](../cn/20-finetune.md)

---

![Fine-tuning](assets/23-finetune.svg)

**Fine-tuning** means: take a model that already learned something useful (**pretrained**), then train it a bit more on **your** data / task.

```text
pretrain (big / general)  →  fine-tune (small / specific)  →  deploy
```

It is a common form of **transfer learning**: reuse knowledge instead of training from random weights every time.

| | Train from scratch | Fine-tune |
|---|--------------------|-----------|
| Start weights | Random | Pretrained checkpoint |
| Data need | Often large | Often smaller |
| Compute | High | Usually lower |
| This repo | **Yes** (`ThreeNeuron`) | No pretrained house-price net |

---

## Why fine-tune?

- The base model already knows useful features (language, images, …).
- Your labeled set is small, but the task is related.
- Retraining a huge model from zero is too expensive.

Typical pipeline for LLMs / vision:

```text
1. Pretrain on huge data (next-token, ImageNet, …)
2. Fine-tune on task demos (classify, chat, price domain, …)
3. Optional: align with preferences (RLHF / DPO)
```

---

## List of common fine-tuning methods

| Method | What you update | Idea | Often used for |
|--------|-----------------|------|----------------|
| **Full fine-tuning** | All parameters | Continue normal training on new data | Small/medium models, best quality if you can afford it |
| **Feature extraction / freeze backbone** | Only new head (last layers) | Keep pretrained body fixed | Classic vision / NLP transfer |
| **Partial / gradual unfreeze** | Last layers first, then more | Unfreeze deeper as training goes | Careful transfer when data is limited |
| **Adapter tuning** | Small bottleneck modules inserted in layers | Base weights frozen | Multi-task / multi-domain |
| **LoRA** | Low-rank matrices beside big weight matrices | Train tiny ΔW ≈ A·B | LLMs, diffusion — very common PEFT |
| **QLoRA** | LoRA on a **quantized** (e.g. 4-bit) base — see [quantization](21-quantization.md) | Fine-tune large models on one GPU | Consumer hardware + big LLMs |
| **Prefix / prompt tuning** | Soft prompt / prefix vectors only | Don’t touch main weights | Extremely parameter-light NLP |
| **(IA)³ / BitFit / etc.** | Tiny subsets (scales, biases, …) | Other PEFT flavors | Research / tight memory |
| **Instruction fine-tuning (SFT)** | Usually full or LoRA | Learn to follow instruction → answer pairs | Chat / assistant models |
| **RLHF** | Policy (+ often reward model) | Reinforce preferred answers | Align chatbots with humans |
| **DPO / ORPO / …** | Preference pairs, no separate reward model | Simpler alignment than classic RLHF | Modern LLM post-training |

**PEFT** = *Parameter-Efficient Fine-Tuning*: umbrella for LoRA, adapters, prompt/prefix tuning, and similar “train few params” methods.

### Rough choice guide

| Situation | Start with |
|-----------|------------|
| Small model, lots of task data | Full fine-tune |
| Medium model, related task | Freeze backbone + new head, or partial unfreeze |
| Large LLM, limited GPU | LoRA or QLoRA |
| Many tasks, one base | Adapters / LoRA per task |
| Align tone / safety after SFT | DPO or RLHF |

---

## Fine-tune vs related words

| Term | Relation |
|------|----------|
| **Transfer learning** | Broader idea; fine-tuning is the usual way to do it |
| **Pretraining** | The first big training run that creates the starting checkpoint |
| **Continued pretraining** | More general-domain training before task FT (still “pretrain-ish”) |
| **Domain adaptation** | Fine-tune (or adapt) so the model fits a new domain (medical, legal, …) |
| **From-scratch training** | No useful checkpoint — what **this project** does |

---

## Where this project sits

```text
ThreeNeuron
  └── train from scratch (random init)
        └── supervised regression on house prices
              └── not fine-tuning (no pretrained base)
```

If this net were huge and you already had a “general house” model, you might **fine-tune** it on a new city’s prices — that would be fine-tuning.

---

[Index](README.md) · [Prev](19-mental-picture.md) · [Next](21-quantization.md) · [မြန်မာမူ](../mm/20-finetune.md) · [中文版](../cn/20-finetune.md)
