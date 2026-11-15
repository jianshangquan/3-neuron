# သင်ကြားခြင်း (neuron “သင်ယူ” ပုံ)

[အညွှန်း](README.md) · [အရင်](17-step.md) · [နောက်](19-mental-picture.md) · [English](../en/18-training.md) · [中文版](../cn/18-training.md)

---

![Training loop](../assets/17-train-loop.svg)


1. year + area မှ price ခန့်မှန်း (**forward**)  
2. အမှားကို **loss** (**MSE**) ဖြင့် တိုင်း  
3. **Backprop** က weight တစ်ခုချင်းအတွက် gradient တွက်  
4. **Adam** က epoch တိုင်း weight များကို နည်းနည်းချင်း ပြင်  

Epoch လုံလောက်သွားလျှင် hidden neuron ၃ ခု + output neuron က အိမ်ဈေး ခန့်မှန်း ဖော်မြူလာကို ကိုယ်စားပြုလာသည်။

---

---

[အညွှန်း](README.md) · [အရင်](17-step.md) · [နောက်](19-mental-picture.md) · [English](../en/18-training.md) · [中文版](../cn/18-training.md)
