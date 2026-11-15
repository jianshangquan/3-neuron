# Activation function ဆိုတာ ဘာလဲ?

[အညွှန်း](README.md) · [အရင်](08-loss.md) · [နောက်](10-softmax.md) · [English](../en/09-activation.md) · [中文版](../cn/09-activation.md)

---

![Activation functions](../assets/08-activation.svg)


**Activation function** ဆိုသည်မှာ neuron ၏ အလေးချိန်ပေး ပေါင်းလဒ်ပေါ် သုံးသော (မကြာခဏ **မဖြောင့်သော**) ဖော်မြူလာ ဖြစ်သည်:

```text
z = w·x + b
y = activation(z)
```

Activation မရှိရင် linear layer များ စုစည်းခြင်းက **linear တစ်ခုတည်း** အဖြစ် ပြိုကျသည်။  
Activation ရှိမှ မော်ဒယ်က **ကွေး** သော ပုံစံနှင့် ရှုပ်ထွေးသော ပုံစံကို သင်နိုင်သည်။

| | Linear သာ | Activation နှင့် (ဥပမာ ReLU) |
|---|-------------|------------------------------|
| Mapping | ဖြောင့် လေယာဉ် / မျဉ်း | ကွေးနိုင် |
| အလွှာ နက် | Linear သာ ကျန် | အသုံးဝင်သော non-linear မော်ဒယ် |

### Activation function အများသုံး စာရင်း (ဂရပ်နှင့်)

မျဉ်းကွေးများသည် \(y = f(z)\) ကို \(z\) ပေါ်တွင် ပြသည်။ Softmax က multi-class ဖြစ်၍ ဖြစ်နိုင်ခြေ ဘားဖြင့် ပြသည်။

#### ReLU ★ (ဤနေရာ hidden)

![ReLU](../assets/22-act-relu.svg)

`max(0, z)` · **hidden layer** ပုံမှန်။

#### Leaky ReLU

![Leaky ReLU](../assets/22-act-leaky-relu.svg)

`z < 0` တွင် စောင်းသေး · “သေ neuron” လျှော့။

#### GELU

![GELU](../assets/22-act-gelu.svg)

ReLU ပုံစံ ချော · Transformer / NLP။

#### SiLU / Swish

![SiLU](../assets/22-act-silu.svg)

`z · sigmoid(z)` · ခေတ်သစ် net အချို့။

#### Tanh

![Tanh](../assets/22-act-tanh.svg)

(−1, 1) သို့ ညှစ် · MLP အဟောင်း၊ RNN။

#### Sigmoid

![Sigmoid](../assets/22-act-sigmoid.svg)

(0, 1) သို့ ညှစ် · binary / gate။

#### Softmax

![Softmax](../assets/22-act-softmax.svg)

Vector → probs (ပေါင်း 1) · multi-class / attention / LM။

#### Softplus

![Softplus](../assets/22-act-softplus.svg)

Soft ReLU ချော · အထူးကိစ္စ။

#### Identity / မသုံး (ဤနေရာ output)

![Identity](../assets/22-act-identity.svg)

`y = z` · regression output (price)။

အားလုံး:

![Activation overview](../assets/22-activation-graphs.svg)

မှတ်ရန် အတို:

- **Hidden layers** → ReLU / GELU / SiLU  
- **Binary ထုတ်** → Sigmoid  
- **Multi-class ထုတ်** → Softmax (+ cross-entropy)  
- **စဉ်ဆက်မပြတ် ထုတ်** (price) → နောက်ဆုံး layer တွင် activation **မသုံး** + MSE  

ဤ project: hidden neuron ၃ ခုတွင် **ReLU**; price output တွင် **linear** (activation မရှိ)။

---

---

[အညွှန်း](README.md) · [အရင်](08-loss.md) · [နောက်](10-softmax.md) · [English](../en/09-activation.md) · [中文版](../cn/09-activation.md)
