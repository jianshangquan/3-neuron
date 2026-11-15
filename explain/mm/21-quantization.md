# Quantization ဆိုတာ ဘာလဲ?

[အညွှန်း](README.md) · [အရင်](20-finetune.md) · [English](../en/21-quantization.md) · [中文版](../cn/21-quantization.md)

---

![Quantization](assets/24-quantization.svg)

**Quantization** ဆိုသည်မှာ မော်ဒယ်ရှိ ဂဏန်းများ (အဓိက **weight**၊ တစ်ခါ activation) ကို **bit နည်းနည်း**ဖြင့် သိမ်းခြင်း ဖြစ်သည်။

```text
FP32 weight  0.123456789…     (bit ၃၂)
      ↓ quantize
INT8 / INT4  code + scale      (bit ၈ သို့ ၄)
```

ပန်းတိုင်: မော်ဒယ် **ပိုသေး**၊ **VRAM နည်း**၊ inference **မကြာခဏ ပိုမြန်** — တိကျမှု အနည်းငယ် ကျနိုင်။

---

## Precision အဆင့်

| ပုံစံ | Bit | ပုံမှန် သုံး |
|--------|------|-------------|
| **FP32** | ၃၂ | Default သင်ကြားမှု (ဤ project) |
| **FP16 / BF16** | ၁၆ | Mixed-precision train / serve |
| **INT8** | ၈ | Edge / inference မြန် |
| **INT4 / NF4** | ၄ | LLM ကြီး GPU တစ်ခု (**QLoRA**) |

အရွယ်အစား ခန့်မှန်း: FP32 → INT8 ≈ **၄×** သေး; FP32 → INT4 ≈ **၈×**။

---

## အယူအဆ

1. Weight အုပ်စုတစ်ခုကို ကြည့် (tensor / channel / block)။
2. သေးငယ်သော integer အပိုင်းအခြားထဲ ဝင်အောင် **scale** (နှင့် zero-point) ရွေး။
3. Float အပြည့်အစား integer + scale သိမ်း။
4. တွက်သောအခါ ပြန်မြှောက် (သို့ low-precision hardware သုံး)။

ဓာတ်ပုံ ချုံ့သကဲ့သို့: ပုံကျန်သေး၊ အရောင်အရေအတွက် လျော့။

---

## အမျိုးအစား အများသုံး

| အမျိုး | အချိန် | အယူအဆ |
|------|------|------|
| **PTQ** | သင်ပြီးမှ | FP မော်ဒယ်ကို ပြောင်း; ပြန်သင်ခဲ |
| **QAT** | သင်နေစဉ် | Low precision ကို တုပပြီး သင် |
| **Weight-only** | LLM serve | Weight ချုံ့; activation ပိုမြင့်နိုင် |
| **Dynamic / static** | Inference | Dynamic: scale လမ်းတွင်; static: ကြိုသတ်မှတ် |

---

## Fine-tune နှင့် ဆက်စပ်: QLoRA

[Fine-tuning](20-finetune.md) မှ:

- **LoRA** = adapter သေးများ သင်; base အေးခဲ။
- **QLoRA** = base ကို **4-bit** ဖြင့် သိမ်း (quantize); LoRA ကို precision မြင့်ဖြင့် ဆက်သင်။

ထို့ကြောင့် quantization က မော်ဒယ်ကြီးကို **ဘယ်လို သိမ်း**မည်; LoRA က **ဘာကို update** မည်။

---

## အကျိုး / အကုသိုလ်

| အကျိုး | ကုန်ကျ |
|---------|------|
| Memory / disk နည်း | တိကျမှု ကျနိုင် |
| Hardware သင့်လျော်လျှင် မြန် | Tool / calibrate ပိုရှုပ် |
| GPU သေးတွင် မော်ဒယ်ကြီး ခွင့် | Debug ခက် |

မှတ်ရန်: **deploy / မော်ဒယ်ကြီး** အတွက် quantize။ Net သေးလွန်းလျှင် မလို။

---

## ဤ project ဘယ်မှာ ရှိသလဲ

```text
ThreeNeuron
  └── FP32 weights (PyTorch ပုံမှန်)
        └── parameter ၁၃ ခု — quantization မလို
```

LLM ကြီးများ / mobile CNN deploy လုပ်မှ စဉ်းစားရန် — ဤ 3-neuron အိမ်ဈေး demo မဟုတ်။

---

[အညွှန်း](README.md) · [အရင်](20-finetune.md) · [English](../en/21-quantization.md) · [中文版](../cn/21-quantization.md)
