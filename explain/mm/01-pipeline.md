# Pipeline အပြည့် (ဤ project)

[အညွှန်း](README.md) · [အရင်](00-ml-types.md) · [နောက်](02-one-neuron.md) · [English](../en/01-pipeline.md) · [中文版](../cn/01-pipeline.md)

---

![Full pipeline](../assets/01-pipeline.svg)


CSV → သင်ပြီးသော checkpoint → ဈေး ခန့်မှန်း အထိ အဆင့်ဆင့် စီးဆင်းပုံ။

```text
┌─────────────────────────────────────────────────────────────────┐
│ ၁။ ဒေတာ                                                          │
│    dataset/house_prices.csv                                     │
│    ကော်လံ: year, area, price                                    │
│    ခွဲခြား ၈၀% train / ၂၀% test                                  │
└───────────────────────────────┬─────────────────────────────────┘
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│ ၂။ NORMALIZE                                                     │
│    mean/std ကို TRAIN မှသာ တွက်                                  │
│    x' = (x − mean) / std     (year, area)                       │
│    y' = (y − mean) / std     (price)                            │
└───────────────────────────────┬─────────────────────────────────┘
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│ ၃။ မော်ဒယ်  ThreeNeuron  (parameter ၁၃ ခု)                        │
│                                                                 │
│    year', area'                                                 │
│         │                                                       │
│         ▼                                                       │
│    Linear(2→3) + biases   ← hidden neuron ၃ ခု (weights)        │
│         │                                                       │
│       ReLU                                                      │
│         │                                                       │
│    Linear(3→1) + bias     ← output neuron                       │
│         │                                                       │
│         ▼                                                       │
│    ခန့်မှန်း price'  (normalize ထား)                              │
└───────────────────────────────┬─────────────────────────────────┘
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│ ၄။ TRAINING STEP တစ်ခု  (ဤနေရာ: 1 epoch = 1 step, full batch)   │
│                                                                 │
│    forward  →  pred'                                            │
│    loss     →  MSE(pred', y')                                   │
│    backward →  gradients  ∂loss/∂parameter                      │
│    Adam     →  weight & bias ပြင်                               │
│                                                                 │
│    EPOCHS=400 အထိ ထပ်လုပ်                                       │
└───────────────────────────────┬─────────────────────────────────┘
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│ ၅။ EVAL + သိမ်း                                                  │
│    test အတန်းပေါ် MSE                                            │
│    denormalize: price = pred' × y_std + y_mean                  │
│    output/model.pt သိမ်း (weights + mean/std)                   │
└───────────────────────────────┬─────────────────────────────────┘
                                ▼
┌─────────────────────────────────────────────────────────────────┐
│ ၆။ PREDICT                                                       │
│    model.pt ဖွင့်                                                │
│    သိမ်းထားသော x_mean/x_std ဖြင့် year, area normalize         │
│    forward → pred'                                              │
│    denormalize → ငွေကြေး                                        │
│    make predict YEAR=2020 AREA=150                              │
└─────────────────────────────────────────────────────────────────┘
```

### ဝေါဟာရ မြေပုံ

| အပိုင်း | Pipeline ထဲမှာ အခန်းကဏ္ဍ |
|-------|----------------------|
| **Neuron** | Weighted sum + bias + (ReLU) |
| **Weight / bias** | သင်ယူရသော ဂဏန်းများ (parameters) |
| **Parameter** | Weight + bias အားလုံး (ဤနေရာ ၁၃) |
| **Hyperparameter** | LR, epoch, … (သင်ရွေး) |
| **Batch** | Update တစ်ကြိမ်အတွက် ဥပမာများ (ဤနေရာ train အပြည့်) |
| **Step** | `opt.step()` တစ်ကြိမ် |
| **Epoch** | Train ဒေတာ တစ်ပတ်ပြည့် |
| **Loss (MSE)** | ခန့်မှန်းချက် ဘယ်လောက် မှားသလဲ |
| **Gradient** | Parameter အပေါ် loss စောင်း |
| **Backprop** | Gradient များ တွက် |
| **Optimizer / Adam** | Gradient ဖြင့် parameter ပြင် |

### ကုဒ် မြေပုံ

| အဆင့် | နေရာ |
|-------|--------|
| Load / normalize | `src/dataset.py` |
| မော်ဒယ် | `src/model.py` |
| Train loop | `src/train.py` |
| Predict | `src/predict.py` |
| Config | `src/config.py` (`EPOCHS`, `LR`, …) |
| Checkpoint | `output/model.pt` |

---

---

[အညွှန်း](README.md) · [အရင်](00-ml-types.md) · [နောက်](02-one-neuron.md) · [English](../en/01-pipeline.md) · [中文版](../cn/01-pipeline.md)
