# Neuron တစ်ခု

[အညွှန်း](README.md) · [အရင်](01-pipeline.md) · [နောက်](03-weight.md) · [English](../en/02-one-neuron.md) · [中文版](../cn/02-one-neuron.md)

---

![One neuron](../assets/02-one-neuron.svg)


Input \(x_1, x_2\) (ဤနေရာတွင် year, area) ရှိသော neuron တစ်ခု လုပ်ပုံ:

```text
z = w1·x1 + w2·x2 + b
y = activation(z)     # ဥပမာ ReLU: max(0, z)
```

| သင်္ကေတ | အဓိပ္ပာယ် |
|--------|---------|
| \(x\) | Input များ (features) |
| \(w\) | Weight များ (သင်ယူရသော အလေးချိန်) |
| \(b\) | Bias (သင်ယူရသော ကိန်းသေ အပို) |
| \(z\) | အလေးချိန်ပေး ပေါင်းလဒ် |
| activation | မဖြောင့်သော ပြောင်းလဲမှု (ဤတွင် ReLU) |
| \(y\) | Neuron ထွက်ရှိချက် |

**Weights** က “ဤ input ဘယ်လောက် အရေးကြီးသလဲ” ကို ပြောသည်။  
**Bias** က ဆုံးဖြတ်ချက် အဆင့်ကို ရွှေ့ပေးသည်။  
**ReLU** က အနုတ် \(z\) ကို 0 လုပ်ပြီး neuron ကို “ပိတ်” နိုင်စေသည်။

---

---

[အညွှန်း](README.md) · [အရင်](01-pipeline.md) · [နောက်](03-weight.md) · [English](../en/02-one-neuron.md) · [中文版](../cn/02-one-neuron.md)
