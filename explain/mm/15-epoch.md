# Epoch ဆိုတာ ဘာလဲ?

[အညွှန်း](README.md) · [အရင်](14-optimizer-compare.md) · [နောက်](16-batch.md) · [English](../en/15-epoch.md) · [中文版](../cn/15-epoch.md)

---

![Epoch](../assets/14-epoch.svg)


**Epoch** ဆိုသည်မှာ သင်ကြားဒေတာ တစ်ခုလုံးကို **တစ်ပတ်ပြည့်** ကြည့်ခြင်း ဖြစ်သည်။

```text
epoch 1: train ဥပမာ အားလုံး ကြည့် → weight များ ပြင်
epoch 2: train ဥပမာ အားလုံး ထပ်ကြည့် → ထပ်ပြင်
...
epoch N: loss လုံလောက်သည်အထိ ထပ်လုပ်
```

| ဝေါဟာရ | အဓိပ္ပာယ် |
|------|---------|
| **Epoch** | Train set တစ်ခုလုံးကို တစ်ပတ်ပြည့် ဖြတ်သန်းခြင်း |
| **Step / iteration** | Optimizer update တစ်ကြိမ် (မကြာခဏ batch တစ်ခု) |
| **Batch** | Step တစ်ခုတွင် သုံးသော ဥပမာ အုပ်စု |
| **Batch size** | Step တစ်ခုလျှင် ဥပမာ အရေအတွက် |

### ဥပမာ

အိမ် ၃၀၀၊ batch size ၃၀၀ (full batch — ဤ project ပုံစံ):

```text
1 epoch  =  1 step   (အားလုံး ကြည့်ပြီး update တစ်ကြိမ်)
400 epochs = 400 steps
```

Batch size ၃၀ သုံးလျှင်:

```text
1 epoch  =  300/30 = 10 steps
400 epochs = 4000 steps
```

Epoch ပိုများ → သင်ယူရန် အခွင့်အရေး ပိုများ၊ သို့သော် များလွန်းရင် **overfit** နိုင် (train မှတ်မိ၊ test တွင် ဆိုး)။

### ဤ project တွင်

```python
for epoch in range(1, EPOCHS + 1):  # EPOCHS = 400
    pred = model(x_train)
    loss = loss_fn(pred, y_train_n)
    ...
    opt.step()
```

`epoch 100/400` ဆိုသည်မှာ — အပြည့် ၁၀၀ ပတ် ပြီး; ကျန် ၃၀၀။

---

---

[အညွှန်း](README.md) · [အရင်](14-optimizer-compare.md) · [နောက်](16-batch.md) · [English](../en/15-epoch.md) · [中文版](../cn/15-epoch.md)
