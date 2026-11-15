# Step ဆိုတာ ဘာလဲ?

[အညွှန်း](README.md) · [အရင်](16-batch.md) · [နောက်](18-training.md) · [English](../en/17-step.md) · [中文版](../cn/17-step.md)

---

![Step](../assets/16-step.svg)


**Step** (သို့ **iteration**) ဆိုသည်မှာ **optimizer update တစ်ကြိမ်** — Adam က weight များကို တစ်ခါ ပြင်ခြင်း ဖြစ်သည်။

```text
step တစ်ခု =
  batch တစ်ခု ယူ
  → forward (predict)
  → loss တွက်
  → backward (gradients)
  → opt.step()          ← ဤအမှတ်က “step”
```

| ဝေါဟာရ | ဘာကို ရေတွက်သလဲ |
|------|--------|
| **Step** | Weight ပြင်သည့် အကြိမ်အရေအတွက် |
| **Epoch** | ဒေတာ အပြည့် ဖြတ်သန်းသည့် ပတ်အရေအတွက် |
| **Batch** | Step တစ်ခုထဲ သုံးသော ဥပမာများ |

### အတူတူ ဘယ်လို ဆက်သလဲ

```text
steps_per_epoch ≈ ceil(train_size / batch_size)
total_steps     ≈ steps_per_epoch × epochs
```

| ပုံစံ | Train size | Batch size | Steps / epoch | 400 epochs |
|-------|------------|------------|---------------|------------|
| ဤ project (full batch) | 240 | 240 | **1** | **400 steps** |
| Mini-batch ဥပမာ | 240 | 30 | 8 | 3200 steps |
| Online SGD | 240 | 1 | 240 | 96_000 steps |

### ဤ project တွင်

```python
opt.step()   # ← training step တစ်ခု
```

Train set အားလုံး တစ်ခါတည်း သုံးသောကြောင့် **one epoch = one step**။  
ဤ demo က epoch ဖြင့် log ရိုက်သည်; မော်ဒယ်ကြီးများတွင် မကြာခဏ **step** ဖြင့် log ရိုက်သည် (`step 1500/10000`)။

---

---

[အညွှန်း](README.md) · [အရင်](16-batch.md) · [နောက်](18-training.md) · [English](../en/17-step.md) · [中文版](../cn/17-step.md)
