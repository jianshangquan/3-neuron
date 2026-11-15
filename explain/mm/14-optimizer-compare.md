# Adam vs optimizer vs backpropagation

[အညွှန်း](README.md) · [အရင်](13-adam.md) · [နောက်](15-epoch.md) · [English](../en/14-optimizer-compare.md) · [中文版](../cn/14-optimizer-compare.md)

---

![Adam vs optimizer vs backprop](../assets/13-optimizer-compare.svg)


ဤ စကားလုံးများ ဆက်စပ်သော်လည်း **အတူတူ မဟုတ်**:

| ဝေါဟာရ | ဘာလဲ | အလုပ် | ဤကုဒ်တွင် |
|------|------------|-----|--------------|
| **Gradient** | Weight အပေါ် loss ၏ စောင်း | “Loss က ဤ weight ပေါ် ဘယ်လောက် ထိခိုက်လွယ်သလဲ?” | backward ပြီး `param.grad` |
| **Backpropagation** | **Gradient** တွက်သည့် algorithm | “Weight တစ်ခုချင်း ဘယ်ဘက် ပြင်မလဲ?” | `loss.backward()` |
| **Optimizer** | ထို gradient ကို **သုံးပြီး ပြင်** သည့် algorithm မိသားစု | “Weight များကို တစ်နည်းနည်းဖြင့် update” | `torch.optim.*` |
| **Adam** | **Optimizer** တစ်မျိုး အတိအကျ | “Adaptive momentum ခြေလှမ်းဖြင့် update” | `torch.optim.Adam(...)` ပြီး `opt.step()` |

```text
 predict → loss
              │
              ▼
     ┌────────────────────┐
     │  backpropagation   │  gradients တွက်
     └────────────────────┘
              │
              ▼  weight တိုင်းတွင် .grad
     ┌────────────────────┐
     │     optimizer      │  အထွေထွေ အခန်းကဏ္ဍ: update လုပ်
     │   ┌────────────┐   │
     │   │    Adam    │   │  ← ရွေးချယ်မှု တစ်ခု (SGD, RMSprop, … လည်းရှိ)
     │   └────────────┘   │
     └────────────────────┘
              │
              ▼
         weight အသစ်
```

အတိုချုပ် စည်းကမ်း:

- **Backprop** က weight ကို **မပြင်** — gradient များသာ ဖြည့်သည်။  
- **Optimizer** က အထွေထွေ အခန်းကဏ္ဍ (“ပြင်သူ”)။  
- **Adam** က ပြင်သူ အမှတ်တံဆိပ် တစ်ခု (အခြား: SGD, RMSprop, AdaGrad, …)။  

တစ်ကြောင်းတည်း: **backprop = ဦးတည်ရာ**, **optimizer = ပြင်သူ**, **Adam = ကျွန်ုပ်တို့ ရွေးထားသော ပြင်သူ**။

### Optimizer စာရင်းနှင့် ဘယ်အခါ သုံးမလဲ

![Optimizer စာရင်း](../assets/19-optimizers-list.mm.svg)

အောက်က ဂရပ်များသည် **နမူနာ** loss–step မျဉ်းများ (တကယ့် train log မဟုတ်) — ဆင်းပုံ ဘယ်လို ကွာသလဲ ပြရန်။

#### SGD

![SGD](../assets/21-opt-sgd.svg)

`w ← w − lr × grad` · baseline / fine-tune · `lr` ဂရုစိုက်ရ၊ ဆူညံနိုင်။

#### SGD + momentum

![SGD + momentum](../assets/21-opt-sgd-momentum.svg)

မကြာမီက gradient မှတ် · CNN · `lr` schedule လိုနေဆဲ။

#### Adam ★ (ဤ project)

![Adam](../assets/21-opt-adam.svg)

Adaptive lr + moment ၁/၂ · **DL ပုံမှန်** · ဤနေရာ သုံးသည်။

#### AdamW

![AdamW](../assets/21-opt-adamw.svg)

Adam + weight decay · Transformer / LLM · decay သုံးလျှင် ပိုနှစ်သက်။

#### RMSprop

![RMSprop](../assets/21-opt-rmsprop.svg)

grad² ပျမ်းမျှဖြင့် ညှိ · RNN / RL · Adam လောက် မပေါများ။

#### AdaGrad

![AdaGrad](../assets/21-opt-adagrad.svg)

အရင် grad² စု · sparse feature · lr သေးသွားနိုင်။

#### AdaDelta

![AdaDelta](../assets/21-opt-adadelta.svg)

AdaGrad ပုံစံ၊ `lr` နည်းနည်း ချိန် · ယနေ့ ရှား။

#### Nadam

![Nadam](../assets/21-opt-nadam.svg)

Adam + Nesterov · Adam ရပ်တန့်လျှင် · အရင် AdamW စမ်း။

#### LBFGS

![LBFGS](../assets/21-opt-lbfgs.svg)

Second-order · မော်ဒယ်သေး / full-batch · memory များ။

#### Lion

![Lion](../assets/21-opt-lion.svg)

Sign-based · မော်ဒယ်ကြီး စမ်းသပ် · ပိုသစ်။

အားလုံး ဘေးချင်း:

![Optimizer trajectories](../assets/21-optimizer-graphs.svg)

ဤ repo အရွယ်အတွက် စည်းကမ်း အတို:

1. **Adam** နှင့် စ (weight decay ထည့်လျှင် **AdamW**)  
2. Baseline ခိုင်ချင်ရင် **SGD + momentum** စမ်း  
3. အကြောင်းပြချက် ရှိမှ အခြားကို သုံး (sparse → AdaGrad၊ ပြဿနာသေးချော → LBFGS၊ …)

ဤနေရာတွင် **Adam** သုံးသည် — မော်ဒယ် သေး၊ regression ဖြစ်၊ schedule လက်ဖြင့် မချိန်ဘဲ မြန်မြန် တည်ငြိမ်စွာ ဆင်းချင်သောကြောင့်။

---

---

[အညွှန်း](README.md) · [အရင်](13-adam.md) · [နောက်](15-epoch.md) · [English](../en/14-optimizer-compare.md) · [中文版](../cn/14-optimizer-compare.md)
