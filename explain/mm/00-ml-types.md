# Machine learning အမျိုးအစားများ

[အညွှန်း](README.md) · [နောက်](01-pipeline.md) · [English](../en/00-ml-types.md) · [中文版](../cn/00-ml-types.md)

---

![Machine learning အမျိုးအစားများ](../assets/20-ml-types.mm.svg)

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

LLM များကို မကြာခဏ **self-supervised** next-token သင်ပြီးမှ fine-tune (တစ်ခါ RLHF နှင့်) လုပ်သည်။

---

## ဤ project ဘယ်မှာ ရှိသလဲ

```text
Machine learning
  └── Supervised
        └── Regression  ← ThreeNeuron (year, area → price)
```

နောက်: ဤနေရာ သင်ကြားပုံအတွက် [pipeline အပြည့်](01-pipeline.md) ကို ကြည့်ပါ။

---

[အညွှန်း](README.md) · [နောက်](01-pipeline.md) · [English](../en/00-ml-types.md) · [中文版](../cn/00-ml-types.md)
