# Adam ဆိုတာ ဘာလဲ?

[အညွှန်း](README.md) · [အရင်](12-backprop.md) · [နောက်](14-optimizer-compare.md) · [English](../en/13-adam.md) · [中文版](../cn/13-adam.md)

---

![Adam](../assets/12-adam.svg)


**Adam** (Adaptive Moment Estimation) သည် **optimizer** — backprop ပြီးနောက် weight နှင့် bias များကို **တကယ် ပြင်** သည့် algorithm ဖြစ်သည်။

```text
loss.backward()   →  gradients (“ဘယ်ဘက် လှုပ်မလဲ?”)
opt.step()        →  Adam က update လုပ် (“ဘယ်လောက် ခြေလှမ်းမလဲ?”)
```

Backprop က gradient တွက်သည်။  
Adam က parameter တစ်ခုချင်း၏ **ခြေလှမ်းအရွယ်** ကို ဆုံးဖြတ်သည်။

### ရိုးရိုး SGD ဘာကြောင့် မသုံးသလဲ?

**SGD** (Stochastic Gradient Descent) က အကြမ်းအားဖြင့်:

```text
weight ← weight − lr × gradient
```

`lr` တစ်ခုတည်းကို အားလုံးတွင် သုံးသည်။ တုန်ခါလွယ် သို့မဟုတ် နှေးနိုင်သည်။

**Adam** က parameter တစ်ခုချင်းအတွက် running average နှစ်ခု သိမ်းသည်:

| Moment | ခြေရာခံသည့်အရာ | အကျိုး |
|--------|--------|------|
| 1st (momentum) | gradient ပျမ်းမျှ | update ပိုချော၊ ဇစ်ဇဂ် လျှော့ |
| 2nd (variance) | gradient² ပျမ်းမျှ | weight တစ်ခုချင်း LR လိုက်ညှိ |

ထို့ကြောင့် ဆူညံသော gradient ကို ချောမွေ့စေပြီး၊ gradient ကြီး/သေးသော weight များတွင် ထိရောက်သော learning rate ကွာသည်။

### ဤ project တွင်

```python
opt = torch.optim.Adam(model.parameters(), lr=0.05)
# ...
opt.zero_grad()
loss.backward()
opt.step()
```

| အပိုင်း | အခန်းကဏ္ဍ |
|-------|------|
| `lr=0.05` | အခြေခံ ခြေလှမ်းအရွယ် (ဒေတာ သေးသောကြောင့် အတော်ကြီး) |
| `zero_grad()` | အရင် gradient များ ရှင်း |
| `backward()` | Backprop က `.grad` ဖြည့် |
| `step()` | Adam က parameter ၁၃ ခုလုံး ပြင် |

### Pipeline အမှတ်ရရန်

```text
predict → MSE loss → backprop (gradients) → Adam (weight ပြင်)
```

Loss = ရမှတ်။ Backprop = ဦးတည်ရာ။ **Adam = ဘယ်လို လှုပ်မလဲ။**

---

---

[အညွှန်း](README.md) · [အရင်](12-backprop.md) · [နောက်](14-optimizer-compare.md) · [English](../en/13-adam.md) · [中文版](../cn/13-adam.md)
