# Batch ဆိုတာ ဘာလဲ?

[အညွှန်း](README.md) · [အရင်](15-epoch.md) · [နောက်](17-step.md) · [English](../en/16-batch.md) · [中文版](../cn/16-batch.md)

---

![Batch](../assets/15-batch.svg)


**Batch** ဆိုသည်မှာ forward → loss → backward → update **တစ်ကြိမ်** အတွက် အတူသုံးသော သင်ကြား ဥပမာ **အုပ်စုငယ်** ဖြစ်သည်။

```text
ဒေတာ အပြည့်
   ├── batch 1  →  predict → loss → backprop → Adam update
   ├── batch 2  →  predict → loss → backprop → Adam update
   └── ...
```

| ဝေါဟာရ | အဓိပ္ပာယ် |
|------|---------|
| **Batch** | Step တစ်ခုတွင် သုံးသော ဥပမာ အုပ်စု |
| **Batch size** | ထိုအုပ်စုထဲက ဥပမာ အရေအတွက် |
| **Mini-batch** | Batch size < ဒေတာအပြည့် ဖြစ်သော ပုံမှန်ပုံစံ |
| **Full batch** | Batch size = train set အားလုံး (ဤ project) |

### Batch ဘာကြောင့် လိုသလဲ?

| ပုံစံ | Batch size | အားသာချက် | အားနည်းချက် |
|-------|------------|------|------|
| **Full batch** | N အားလုံး | Gradient တည်ငြိမ် | ဒေတာကြီးရင် နှေး / ကြီး |
| **Mini-batch** | ဥပမာ ၃၂၊ ၆၄ | မြန်၊ GPU ကိုက်၊ ဆူညံမှု အသုံးဝင်နိုင် | Size ချိန်ရန် လို |
| **SGD (online)** | ၁ | Step တစ်ခု စျေးပေါ | Update အလွန် ဆူညံ |

Mini-batch ဆူညံမှုက မကောင်းသော local minimum မှ ထွက်ရန် ကူနိုင်; batch ကြီးလွန်းရင် ပိုချောသော်လည်း `lr` ဂရုစိုက်ရသည်။

### Epoch နှင့် ဆက်စပ်ပုံ

```text
steps per epoch ≈ ceil(num_train / batch_size)
```

### ဤ project တွင်

Train set သေးသောကြောင့် **full batch** သုံးသည် — epoch တိုင်း train အတန်း **အားလုံး** တစ်ခါတည်း ကျွေးသည်။

```python
pred = model(x_train)          # train set အားလုံး = batch တစ်ခု
loss = loss_fn(pred, y_train_n)
opt.step()                     # epoch တစ်ခုလျှင် update တစ်ကြိမ်
```

ထို့ကြောင့် ဤနေရာတွင်: **batch size = n_train**, နှင့် **1 epoch = 1 step**။

---

---

[အညွှန်း](README.md) · [အရင်](15-epoch.md) · [နောက်](17-step.md) · [English](../en/16-batch.md) · [中文版](../cn/16-batch.md)
