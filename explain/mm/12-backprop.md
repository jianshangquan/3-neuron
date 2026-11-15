# Backpropagation ဆိုတာ ဘာလဲ?

[အညွှန်း](README.md) · [အရင်](11-gradient.md) · [နောက်](13-adam.md) · [English](../en/12-backprop.md) · [中文版](../cn/12-backprop.md)

---

![Backpropagation](../assets/11-backprop.svg)


**Backpropagation** (“backprop”) က ဤမေးခွန်းကို ဖြေသည်:

> ဤ weight ကို နည်းနည်း ပြောင်းရင် loss တက်မလား / ကျမလား — ဘယ်လောက်လဲ?

Weight တစ်ခုချင်းစီအတွက် **gradient** (loss ၏ စောင်းအတိုင်းအတာ) ကို တွက်ပေးသည်။

### ရှေ့သွား နှင့် နောက်ပြန်

```text
FORWARD  (ခန့်မှန်း)
  year, area → hidden neurons → price → loss

BACKWARD (အပြစ်တင် / တာဝန်ခွဲ)
  loss → output ဘယ်လောက် မှားသလဲ? → hidden neuron တစ်ခုချင်း?
       → weight တစ်ခုချင်း ဘယ်ဘက် ပြင်မလဲ?
```

1. **Forward pass** — မော်ဒယ် စီစဉ်၊ prediction ထုတ်၊ loss တွက်  
2. **Backward pass** — loss မှ စပြီး layer တိုင်းကို **နောက်ပြန်** chain rule ဖြင့် လိုက်  
3. **Update** — optimizer (Adam) က gradient ဆန့်ကျင်ဘက်သို့ weight ကို နည်းနည်း ရွှေ့ပြီး loss လျှော့  

### အတိုချုပ် နားလည်ရန်

Weight \(w\) တက်လျှင် ခန့်မှန်း price မြင့်လွန်းပြီး MSE တက်သည် ဆိုပါစို့။  
Backprop က \(\partial \text{loss} / \partial w > 0\) ပေးသည်။  
Adam က \(w\) ကို **လျှော့** ပေးသည်။

PyTorch ထဲတွင်:

```python
loss.backward()   # backpropagation: weight တိုင်းတွင် .grad ဖြည့်
opt.step()        # Adam: ထို gradient များဖြင့် ပြင်
```

ဤ 3-neuron မော်ဒယ်တွင် backprop စီးဆင်းပုံ:

```text
MSE loss
   ↑
output Linear(3→1) weights/bias
   ↑
ReLU
   ↑
hidden Linear(2→3) weights/bias
   ↑
year, area
```

Backprop မရှိရင် သင်ယူမှု မရှိ။ Loss က “ဘယ်လောက် မှား” ကို ပြောသည်; backprop က weight တိုင်းကို “ဘယ်ဘက် လှုပ်ရမလဲ” ပြောသည်။

---

---

[အညွှန်း](README.md) · [အရင်](11-gradient.md) · [နောက်](13-adam.md) · [English](../en/12-backprop.md) · [中文版](../cn/12-backprop.md)
