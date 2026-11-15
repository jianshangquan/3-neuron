# ဤ repo: hidden neuron သုံးခု

[အညွှန်း](README.md) · [အရင်](05-parameter.md) · [နောက်](07-why-neurons.md) · [English](../en/06-architecture.md) · [中文版](../cn/06-architecture.md)

---

![ThreeNeuron architecture](../assets/06-three-neuron.svg)


`src/model.py` ထဲရှိ `ThreeNeuron`:

```text
year, area
    │
    ▼
 Linear(2 → 3)     ← hidden neuron ၃ ခု (တစ်ခုချင်းက input နှစ်ခုလုံး မြင်သည်)
    │
  ReLU
    │
 Linear(3 → 1)     ← output neuron → ခန့်မှန်း price
```

- **Hidden layer** = year + area မှ အလယ်အလတ် feature များ ဖန်တီးသော neuron ၃ ခု  
- **Output neuron** = ထို အချက်ပြ ၃ ခုကို ပေါင်းပြီး price တစ်ခု ထုတ်သည်  

သင်ယူနိုင်သော parameter စုစုပေါင်း: **13**  
(hidden အတွက် `2×3 + 3` bias + output အတွက် `3×1 + 1`)

---

---

[အညွှန်း](README.md) · [အရင်](05-parameter.md) · [နောက်](07-why-neurons.md) · [English](../en/06-architecture.md) · [中文版](../cn/06-architecture.md)
