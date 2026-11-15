# Machine learning အမျိုးအစားများ

[အညွှန်း](README.md) · [နောက်](01-pipeline.md) · [English](../en/00-ml-types.md) · [中文版](../cn/00-ml-types.md)

---

![Machine learning အမျိုးအစားများ](assets/20-ml-types.svg)

Machine learning ကို သင်ယူနေစဉ် **ဘယ်လို တုံ့ပြန်ချက် ရသလဲ** အပေါ် မူတည်၍ အုပ်စုခွဲလေ့ရှိသည်။

| အမျိုးအစား | တုံ့ပြန်ချက် | ပန်းတိုင် | ဥပမာ |
|------|----------|------|----------|
| **Supervised** | Label ပါသော `(X → y)` | Label ခန့်မှန်း | အိမ်ဈေး၊ spam၊ ImageNet |
| **Unsupervised** | `X` သာ (label မရှိ) | ဖွဲ့စည်းပုံ ရှာ | Customer clustering၊ PCA |
| **Reinforcement** | Reward / penalty | ရေရှည် reward မြှင့် | Game AI၊ robot၊ RLHF |

---

## ၁။ Supervised learning ★ (ဤ project)

မော်ဒယ်ကို **input နှင့် အဖြေမှန်** ပေးသည်။ Mapping `f(X) ≈ y` ကို သင်သည်။

```text
year, area  →  model  →  ခန့်မှန်း price
                 ↑
           အမှန် price (label)
```

### အမျိုးခွဲ နှစ်ခု

| အမျိုးခွဲ | Output | Loss (ပုံမှန်) | ဥပမာ |
|---------|--------|----------------|---------|
| **Regression** | စဉ်ဆက်မပြတ် ဂဏန်း | MSE / MAE | အိမ်**ဈေး** (ဤ repo) |
| **Classification** | Class / အမျိုးအစား | Cross-entropy (+ Softmax) | ကြောင်/ခွေး၊ spam |

ဤ 3-neuron demo သည် **supervised regression** ဖြစ်သည်။

---

## ၂။ Unsupervised learning

Label မရှိ။ မော်ဒယ်က ဒေတာထဲမှ **ပုံစံ** များကိုသာ ရှာသည်။

| အလုပ် | အယူအဆ |
|------|------|
| **Clustering** | ဆင်တူသောအရာ အုပ်စုဖွဲ့ |
| **Dimensionality reduction** | Feature ချုံ့ (PCA, autoencoder) |
| **Density / anomaly** | “ပုံမှန်” ဘာလဲ? |

ဤ repo တွင် မသုံး — price label ရှိပြီးသား။

---

## ၃။ Reinforcement learning (RL)

**Agent** က **environment** ထဲတွင် **action** လုပ်ပြီး **reward** ရသည်။

```text
state → agent → action → environment → reward → next state
```

“အဖြေမှန်” က label တစ်ခု မဟုတ်ဘဲ အချိန်နှင့်အမျှ ရမှတ် (ဂိမ်းအနိုင်၊ စက်ရုပ် မတ်တပ်ရပ်) ဖြစ်သောအခါ သုံးသည်။

---

## ဆက်စပ် အယူအဆများ

| အယူအဆ | အတိုချုပ် |
|------|----------------|
| **Semi-supervised** | Label နည်း + unlabeled များ |
| **Self-supervised** | ဒေတာကိုယ်တိုင်မှ label ဖန်တီး (နောက် token ခန့်မှန်း) |
| **Transfer learning** | တစ်အလုပ်မှ မော်ဒယ်ကို အခြားအလုပ်သို့ ပြန်သုံး |
| **Fine-tuning** | Pretrained မော်ဒယ်ကို သင့်အလုပ်ပေါ် ဆက်သင် — [20-finetune](20-finetune.md) |

LLM များကို မကြာခဏ **self-supervised** next-token သင်ပြီးမှ [fine-tune](20-finetune.md) (တစ်ခါ RLHF နှင့်) လုပ်သည်။

---

## နောက်ထပ် ဝင်ရိုး: online vs offline learning

Supervised / unsupervised / RL က **ဘယ်လို တုံ့ပြန်ချက်** ရသလဲကို ဖြေသည်။  
**Online vs offline** က ဒေတာနှင့်ဆက်စပ်၍ မော်ဒယ်ကို **ဘယ်အချိန်** update လုပ်သလဲကို ဖြေသည်။

| ပုံစံ | ဒေတာ ရပုံ | Update လုပ်ချိန် | ပုံမှန် သုံးစဉ် |
|------|------------------|-----------------|-------------|
| **Offline (batch)** | Dataset တည်ငြိမ်အောင် စုပြီးမှ | Dataset တစ်ခုလုံးပေါ် epoch များစွာ သင် → deploy | Tutorial အများစု၊ ဤ repo |
| **Online (incremental)** | အချိန်နှင့်အမျှ နမူနာ စီးဆင်း | နမူနာ တစ်ခု (သို့ အလွန်သေးသော batch) ရတိုင်း update | Click၊ fraud၊ recommendation၊ sensor |

```text
Offline:   [dataset စု] → [epoch များစွာ သင်] → [အေးခဲ weight ဖြင့် သုံး]
Online:    နမူနာ₁ → update → နမူနာ₂ → update → နမူနာ₃ → update → …
```

### အယူအဆ

- **Offline**: စာအုပ်တစ်အုပ်လုံး ဖတ်ပြီးမှ စာမေးပွဲ။ သင်စဉ် weight ပြောင်းများ၊ inference တွင် တည်ငြိမ်။
- **Online**: စာမျက်နှာ အသစ်ရတိုင်း သင်။ မော်ဒယ် ဆက်လက် (သို့ မကြာခဏ) လိုက်လျောညီထွေဖြစ်သည်။

### အတိုချုပ် ယှဉ်ချက်

| | Offline | Online |
|---|---------|--------|
| ဒေတာ | သိမ်းထားသော dataset လို | Stream မှ သင်နိုင် |
| တည်ငြိမ်မှု | ညှိရန် / ပြန်လုပ်ရန် ပိုလွယ် | Drift ဖြစ်နိုင်; အစဉ်အလိုက် ထိခိုက် |
| Compute | သင်ကြားမှု အလုပ် တစ်/နှစ်ကြိမ် | အသေးစား update ရှည်ကြာ |
| လတ်ဆတ်မှု | Retrain မလုပ်ရင် ဟောင်း | ပုံစံအသစ်ကို မြန်မြန်လိုက်နိုင် |

**Mini-batch SGD** က အလယ်အလတ်: offline dataset ရှိသေးသော်လည်း **step** တိုင်း small batch ဖြင့် update — အမှန် online (live stream) နှင့် မတူ။

ဤ project သည် **offline supervised regression**: `house_prices.csv` ဖွင့်၊ `EPOCHS` သင်၊ သိမ်းထားသော weight ဖြင့် ခန့်မှန်း။

*(မှတ်ချက်: “offline RL” က အခြားအဓိပ္ပာယ် — log ထားသော trajectory ဖြင့် RL သင်၊ environment နှင့် ထပ်မဆက်။ ဤနေရာ “offline” ဆိုသည် classic batch training ဖြစ်သည်။)*

---

## ဤ project ဘယ်မှာ ရှိသလဲ

```text
Machine learning
  └── Supervised
        └── Regression  ← ThreeNeuron (year, area → price)
              └── Offline / batch training
```

နောက်: ဤနေရာ သင်ကြားပုံအတွက် [pipeline အပြည့်](01-pipeline.md) ကို ကြည့်ပါ။

---

[အညွှန်း](README.md) · [နောက်](01-pipeline.md) · [English](../en/00-ml-types.md) · [中文版](../cn/00-ml-types.md)
