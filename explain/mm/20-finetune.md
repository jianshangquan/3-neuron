# Fine-tuning ဆိုတာ ဘာလဲ?

[အညွှန်း](README.md) · [အရင်](19-mental-picture.md) · [နောက်](21-quantization.md) · [English](../en/20-finetune.md) · [中文版](../cn/20-finetune.md)

---

![Fine-tuning](assets/23-finetune.svg)

**Fine-tuning** ဆိုသည်မှာ အသုံးဝင်သောအရာကို သင်ပြီးသား မော်ဒယ် (**pretrained**) ကို ယူပြီး **သင့်** ဒေတာ / အလုပ်ပေါ်တွင် ထပ်သင်ခြင်း ဖြစ်သည်။

```text
pretrain (ကြီး / အထွေထွေ)  →  fine-tune (သေး / အထူး)  →  deploy
```

**Transfer learning** ၏ ပုံမှန် ပုံစံ: အသိပညာ ပြန်သုံး — အလေးချိန် ကျပန်းမှ အစမလုပ်။

| | Train from scratch | Fine-tune |
|---|--------------------|-----------|
| စတင် weight | ကျပန်း | Pretrained checkpoint |
| ဒေတာ | မကြာခဏ များများလို | မကြာခဏ နည်းနိုင် |
| Compute | မြင့် | ပုံမှန်အားဖြင့် နိမ့် |
| ဤ repo | **ဟုတ်** (`ThreeNeuron`) | အိမ်ဈေး pretrained မရှိ |

---

## Fine-tune ဘာကြောင့် လုပ်သလဲ?

- Base model တွင် အသုံးဝင် feature ရှိပြီး (ဘာသာစကား၊ ပုံ၊ …)။
- Label နည်းသော်လည်း အလုပ် ဆက်စပ်သည်။
- ကြီးမားသော မော်ဒယ်ကို ကျပန်းမှ သင်ရန် စျေးကြီးလွန်းသည်။

LLM / vision ပုံမှန် လမ်းကြောင်း:

```text
1. ဒေတာကြီးပေါ် pretrain (next-token, ImageNet, …)
2. အလုပ်ဒေတာပေါ် fine-tune (classify, chat, domain, …)
3. ရွေးချယ်: preference ဖြင့် align (RLHF / DPO)
```

---

## Fine-tuning နည်းလမ်း အများသုံး စာရင်း

| နည်းလမ်း | ဘာကို update | အယူအဆ | မကြာခဏ သုံး |
|--------|-----------------|------|----------------|
| **Full fine-tuning** | Parameter အားလုံး | ဒေတာအသစ်ပေါ် ဆက်သင် | မော်ဒယ်သေး/အလတ်၊ အရည်အသွေးအကောင်း |
| **Freeze backbone + head** | နောက်ဆုံး layer / head သာ | Pretrained ကိုယ်ထည် အေးခဲ | Vision / NLP transfer ဂန္ထဝင် |
| **Partial / gradual unfreeze** | နောက်ဆုံးမှ ရှေ့သို့ | တဖြည်းဖြည်း ဖြေ | ဒေတာနည်းသောအခါ |
| **Adapter** | Layer ထဲ ထည့်သော module သေး | Base အေးခဲ | Multi-task / multi-domain |
| **LoRA** | ကြီး weight ဘေးရှိ low-rank matrix | Tiny ΔW ≈ A·B သင် | LLM, diffusion — PEFT အသုံးများ |
| **QLoRA** | **Quantized** (ဥပမာ 4-bit) base ပေါ် LoRA — [quantization](21-quantization.md) | GPU တစ်ခုဖြင့် LLM ကြီး | Consumer hardware |
| **Prefix / prompt tuning** | Soft prompt / prefix သာ | Main weight မထိသလောက် | Parameter အလွန်နည်း NLP |
| **(IA)³ / BitFit စသည်** | အလွန်သေးသော အစိတ်အပိုင်း | PEFT အခြားပုံစံ | သုတေသန / မှတ်ဉာဏ်ကျဉ်း |
| **Instruction FT (SFT)** | Full သို့ LoRA | instruction → answer သင် | Chat / assistant |
| **RLHF** | Policy (+ reward model) | နှစ်သက်သောအဖြေ အားပေး | Chatbot align |
| **DPO / ORPO / …** | Preference pair၊ reward model မလို | RLHF ထက် ရိုး | ခေတ်သစ် LLM post-training |

**PEFT** = *Parameter-Efficient Fine-Tuning*: LoRA, adapter, prompt/prefix စသည့် “parameter နည်းနည်းသာ သင်” နည်းများ။

### ရွေးရန် အတို

| အခြေအနေ | စမ်းကြည့်ရန် |
|-----------|------------|
| မော်ဒယ်သေး + အလုပ်ဒေတာများ | Full fine-tune |
| မော်ဒယ်အလတ် + ဆက်စပ်အလုပ် | Freeze + head သို့ partial unfreeze |
| LLM ကြီး + GPU ကန့်သတ် | LoRA သို့ QLoRA |
| အလုပ်များ / base တစ်ခု | Task တိုင်း Adapter / LoRA |
| SFT ပြီး tone / safety | DPO သို့ RLHF |

---

## Fine-tune နှင့် ဆက်စပ် စကားလုံး

| စကားလုံး | ဆက်စပ်မှု |
|------|----------|
| **Transfer learning** | ပိုကျယ်သော အယူအဆ; fine-tune က ပုံမှန် နည်းလမ်း |
| **Pretraining** | ပထမဆုံး သင်ကြားမှုကြီး — စတင် checkpoint |
| **Continued pretraining** | Task FT မတိုင်မီ domain/general ထပ်သင် |
| **Domain adaptation** | Domain အသစ်သို့ လိုက်လျော |
| **From-scratch** | Checkpoint မရှိ — **ဤ project** |

---

## ဤ project ဘယ်မှာ ရှိသလဲ

```text
ThreeNeuron
  └── from scratch (ကျပန်း init)
        └── house price supervised regression
              └── fine-tune မဟုတ် (pretrained base မရှိ)
```

“အိမ်ဈေး အထွေထွေ” မော်ဒယ်ကြီး ရှိပြီး မြို့အသစ် ဒေတာဖြင့် ထပ်သင်မှ fine-tuning ဖြစ်သည်။

---

[အညွှန်း](README.md) · [အရင်](19-mental-picture.md) · [နောက်](21-quantization.md) · [English](../en/20-finetune.md) · [中文版](../cn/20-finetune.md)
