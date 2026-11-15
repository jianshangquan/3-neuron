# Gradient ဆိုတာ ဘာလဲ?

[အညွှန်း](README.md) · [အရင်](10-softmax.md) · [နောက်](12-backprop.md) · [English](../en/11-gradient.md) · [中文版](../cn/11-gradient.md)

---

![Gradient](../assets/10-gradient.svg)


**Gradient** ဆိုသည်မှာ parameter တစ်ခုအပေါ် loss ၏ **စောင်း** — ထို weight/bias ကို နည်းနည်း ရွှေ့ရင် loss ဘယ်လောက် မြန်မြန် ပြောင်းသလဲ။

```text
gradient of w  =  ∂loss / ∂w
```

| Gradient | အဓိပ္ပာယ် | Adam ပုံမှန် လုပ်ပုံ |
|----------|---------|------------------------|
| အပေါင်း (`> 0`) | \(w\) တက်ရင် loss **တက်** | \(w\) ကို လျှော့ |
| အနုတ် (`< 0`) | \(w\) တက်ရင် loss **ကျ** | \(w\) ကို တိုး |
| သုညနီးပါး | ယခုအခိုက် loss က \(w\) ပေါ် မူတည်မှု နည်း | update သေး |

စိတ်ထဲ ပုံ: loss က တောင်ကုန်းမြေပြင်; weight တစ်ခုချင်းက ကိုဩဒိနိတ်။  
Gradient က **အမြင့်ဆုံး တက်ရာ** ဦးတည်ချက်။ သင်ကြားခြင်းက **အောက်သို့** ဆင်းသည်။

```text
loss
  ↑    ╲
  │     ╲ ← slope = gradient
  │      ╲
  └───────●──────→ weight
         လက်ရှိ w
```

PyTorch တွင် `loss.backward()` ပြီးရင် parameter တိုင်းမှာ `.grad` = ထို gradient။  
Adam က `.grad` ဖတ်ပြီး parameter ပြင်သည်။

Gradient ≠ weight။  
Weight = မော်ဒယ်ထဲ သိမ်းထားသော တန်ဖိုး။  
Gradient = ဤခြေလှမ်းတွင် ဘယ်လို ပြင်ရမလဲ ပြောသော ယာယီ “မြှား”။

### ဂဏန်း သေးငယ် ဥပမာ

Weight တစ်ခု \(w = 2.0\) ရှိပြီး ဤ batch အတွက် MSE loss = `0.50` ဆိုပါစို့။

\(w\) နည်းနည်း တက်ရင် loss ပိုဆိုးလာသည် ဆိုလျှင်:

```text
∂loss/∂w  ≈  +0.8     # gradient
Adam step ≈  w − lr × (scaled gradient)
          →  w ပိုသေးလာသည်
```

Gradient က `-0.8` ဖြစ်ရင် Adam က \(w\) ကို တိုးမည်။

ကုဒ်တွင်:

```python
loss.backward()           # weight.grad ဖြည့်  (= gradient)
print(some_weight.grad)   # ဥပမာ tensor(0.8)
opt.step()                # ထို gradient ဖြင့် weight ပြင်
opt.zero_grad()           # နောက် step မတိုင်မီ grad ရှင်း
```

ဆက်နွှယ်မှု: **loss** က အမှား တိုင်း → **gradient** က ဦးတည်ရာ ပြော → **Adam** က **parameter** ကို ရွှေ့။

---

---

[အညွှန်း](README.md) · [အရင်](10-softmax.md) · [နောက်](12-backprop.md) · [English](../en/11-gradient.md) · [中文版](../cn/11-gradient.md)
