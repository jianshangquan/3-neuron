# Softmax ဆိုတာ ဘာလဲ?

[အညွှန်း](README.md) · [အရင်](09-activation.md) · [နောက်](11-gradient.md) · [English](../en/10-softmax.md) · [中文版](../cn/10-softmax.md)

---

![Softmax](../assets/09-softmax.svg)


**Softmax** က ရမှတ် အကြမ်း (**logits**) များကို **probability ဖြန့်ဝေမှု** အဖြစ် ပြောင်းသည် (တစ်ခုချင်း ≥ 0၊ ပေါင်းလဒ် = 1)။

```text
logits  →  softmax  →  probabilities
```

၎င်းသည် **activation / normalization** ဖြစ်သည် — **loss function မဟုတ်**။

| | Softmax | Loss (ဥပမာ cross-entropy) |
|---|--------|---------------------------|
| အခန်းကဏ္ဍ | Probability ဖြစ်အောင် လုပ် | ဘယ်လောက် မှားသလဲ တိုင်း |
| ထွက်ရှိချက် | ပေါင်းလဒ် 1 ဖြစ်သော vector | အမှား ဂဏန်း တစ်ခု |

ပုံမှန် တွဲသုံးပုံ:

```text
… → Linear → logits → Softmax → probs
                              ↓
                     Cross-entropy loss
```

PyTorch `CrossEntropyLoss` က မကြာခဏ အတွင်းတွင် log-softmax + NLL လုပ်သည် — **logits** ပေးရသည်၊ softmax ထွက်ရှိချက် မဟုတ်။

### Softmax အများဆုံး သုံးသောအခါ

| အသုံး | အကြောင်း |
|-----|-----|
| **Multi-class classification** | “K class ထဲက ဘယ်ဟာ?” |
| **Language models** | Vocabulary ပေါ် နောက် token ဖြစ်နိုင်ခြေ |
| **Attention weights** | Score → ပေါင်းလဒ် 1 ဖြစ်သော weight |

### **မ** သုံးသင့်သောအခါ

| အခြေအနေ | အစားထိုး |
|-----------|-------------|
| **Regression** (ဤ project: price) | Linear output + **MSE** |
| Binary ဟုတ်/မဟုတ် | မကြာခဏ **sigmoid** + BCE |

### နောက်ဆုံး layer ကို ဘာခေါ်လဲ

```text
… hidden → Linear (logits) → Softmax → class probabilities
```

အမည်များ:

| အမည် | အဓိပ္ပာယ် |
|------|---------|
| **Softmax layer** / **softmax output** | Softmax သုံးသော နောက်ဆုံး အဆင့် |
| **Classification head** | Feature → class probs သို့ နောက်ဆုံး ပိုင်း |
| **Output layer** | နောက်ဆုံး layer အတွက် အထွေထွေ အမည် |

### Softmax နှင့် အခြား activation (အတို)

| လိုအပ်ချက် | ရွေးရန် |
|------|--------|
| Hidden non-linearity | ReLU / GELU |
| Probability တစ်ခု (0–1) | Sigmoid |
| Class / token များစွာ | Softmax |
| စစ်တမ်းဂဏန်း တစ်ခု (price) | Identity (activation မသုံး) |

### ဤ project

`ThreeNeuron` က `Linear(3→1)` + **MSE** ဖြင့် ဆုံးသည် — စဉ်ဆက်မပြတ် price တစ်ခု။  
ဤနေရာတွင် **softmax မရှိ** (price က class ဖြန့်ဝေမှု မဟုတ်)။ Softmax သည် activation တစ်မျိုးသာ; ဤမော်ဒယ်တွင် အတွင်း၌ **ReLU** သုံးပြီး output တွင် မသုံး။

---

---

[အညွှန်း](README.md) · [အရင်](09-activation.md) · [နောက်](11-gradient.md) · [English](../en/10-softmax.md) · [中文版](../cn/10-softmax.md)
