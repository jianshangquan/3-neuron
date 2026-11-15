# What is quantization?

[Index](README.md) · [Prev](20-finetune.md) · [မြန်မာမူ](../mm/21-quantization.md) · [中文版](../cn/21-quantization.md)

---

![Quantization](assets/24-quantization.svg)

**Quantization** means storing model numbers (mostly **weights**, sometimes activations) with **fewer bits**.

```text
FP32 weight  0.123456789…     (32 bits)
      ↓ quantize
INT8 / INT4  code + scale      (8 or 4 bits)
```

Goal: **smaller** models, **less VRAM**, often **faster** inference — with a possible small accuracy drop.

---

## Precision ladder

| Format | Bits | Typical use |
|--------|------|-------------|
| **FP32** | 32 | Default training (this project) |
| **FP16 / BF16** | 16 | Mixed-precision train / serve |
| **INT8** | 8 | Edge / faster inference |
| **INT4 / NF4** | 4 | Big LLMs on one GPU (**QLoRA**) |

Rough size: going FP32 → INT8 is about **4×** smaller weights; FP32 → INT4 about **8×**.

---

## How it works (intuition)

1. Look at a group of weights (a tensor / channel / block).
2. Pick a **scale** (and maybe zero-point) so values fit in a small integer range.
3. Store the integers + scale instead of full floats.
4. At compute time, map back (or use hardware that multiplies in low precision).

It is like compressing a photo: you keep the picture, but with a coarser palette.

---

## Common kinds

| Kind | When | Idea |
|------|------|------|
| **Post-training quantization (PTQ)** | After training | Convert a finished FP model; little or no retraining |
| **Quantization-aware training (QAT)** | During training | Simulate low precision while training so the model adapts |
| **Weight-only** | Serve LLMs | Compress weights; activations may stay higher precision |
| **Dynamic / static** | Inference | Dynamic: calibrate scales on the fly; static: fix scales ahead |

---

## Link to fine-tuning: QLoRA

From [fine-tuning](20-finetune.md):

- **LoRA** = train tiny adapters; freeze the big base.
- **QLoRA** = keep that base in **4-bit** (quantized), still train LoRA in higher precision.

So quantization is **how you store** the big model; LoRA is **what you update**.

---

## Tradeoffs

| Benefit | Cost |
|---------|------|
| Less memory / disk | Possible accuracy loss |
| Faster on supporting hardware | Extra tooling / calibration |
| Run larger models on small GPUs | Debugging is harder |

Rule of thumb: quantize for **deploy / large models**. Tiny nets rarely need it.

---

## Where this project sits

```text
ThreeNeuron
  └── FP32 weights (default PyTorch)
        └── 13 parameters — quantization not useful here
```

You would care about quantization when serving a multi‑GB LLM or a mobile CNN — not a 3-neuron house-price demo.

---

[Index](README.md) · [Prev](20-finetune.md) · [မြန်မာမူ](../mm/21-quantization.md) · [中文版](../cn/21-quantization.md)
