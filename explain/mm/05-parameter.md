# Parameter ဆိုတာ ဘာလဲ?

[အညွှန်း](README.md) · [အရင်](04-bias.md) · [နောက်](06-architecture.md) · [English](../en/05-parameter.md) · [中文版](../cn/05-parameter.md)

---

![Parameter](../assets/05-parameter.svg)


**Parameter** ဆိုသည်မှာ မော်ဒယ်ထဲတွင် သင်ကြားခြင်းက **သင်ယူ** သော ဂဏန်း — အဓိကအားဖြင့် **weight** နှင့် **bias** များ။

```text
parameters = weights + biases
```

| အမျိုးအစား | ဥပမာ | သင်ယူသလား |
|------|----------|----------|
| **Parameters** | Weight, bias | ဟုတ် (Adam က ပြင်) |
| **Hyperparameters** | LR, epoch အရေအတွက်, batch size, hidden `3` | မဟုတ် — သင်ကိုယ်တိုင် ရွေး |
| **Activations** | ReLU ထွက်ရှိချက် | Forward တိုင်း တွက်; “မော်ဒယ်” အဖြစ် မသိမ်း |

“၁၃-parameter မော်ဒယ်” ဆိုသည်မှာ သင်ယူနိုင်သော ဂဏန်း ၁၃ ခု ရှိသည်ဟု ဆိုလိုသည်။

### ဤ project တွင်

```text
Linear(2→3):  6 weights + 3 biases =  9
Linear(3→1):  3 weights + 1 bias  =  4
──────────────────────────────────────
Parameter စုစုပေါင်း              = 13
```

```python
n_params = sum(p.numel() for p in model.parameters())  # → 13
```

`model.pt` က ထို parameter များကို သိမ်းသည် (predict အတွက် normalize mean/std လည်းပါ)။  
`EPOCHS=400`, `LR=0.05` ကဲ့သို့ hyperparameter များသည် `config.py` တွင် ရှိသည် — သင်ယူထားသော တန်ဖိုးအဖြစ် checkpoint ထဲ မဟုတ်။

---

---

[အညွှန်း](README.md) · [အရင်](04-bias.md) · [နောက်](06-architecture.md) · [English](../en/05-parameter.md) · [中文版](../cn/05-parameter.md)
