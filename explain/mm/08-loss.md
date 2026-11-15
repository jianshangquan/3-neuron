# Loss function ဆိုတာ ဘာလဲ?

[အညွှန်း](README.md) · [အရင်](07-why-neurons.md) · [နောက်](09-activation.md) · [English](../en/08-loss.md) · [中文版](../cn/08-loss.md)

---

![Loss MSE](../assets/07-loss-mse.svg)


**Loss function** က မော်ဒယ် ဘယ်လောက် မှားနေသလဲ ကို ဂဏန်းတစ်ခုဖြင့် တိုင်းသည်။  
သင်ကြားခြင်း၏ ရည်ရွယ်ချက်မှာ ထို ဂဏန်းကို **ငယ်အောင်** လုပ်ရန် ဖြစ်သည်။

```text
inputs → model → prediction
                      ↓
              loss(prediction, actual)  →  ဂဏန်းတစ်ခု (ငယ်လေ ပိုကောင်း)
                      ↓
              backprop + optimizer က weight များ ပြင်
```

| အယူအဆ | အဓိပ္ပာယ် |
|--------|---------|
| Prediction | မော်ဒယ် ခန့်မှန်းချက် (price) |
| Actual / target | ဒေတာထဲက အမှန်တန်ဖိုး |
| Loss | ကွာဟချက်ကို တိုင်းသော ဂဏန်း |
| ပန်းတိုင် | Weight ပြင်ပြီး loss လျှော့ရန် |

Loss မရှိရင် မော်ဒယ်က “ကောင်း / ဆိုး” ကို မသိနိုင်။

### ဘာကြောင့် MSE သုံးသလဲ?

ဤအလုပ်သည် **regression** (စဉ်ဆက်မပြတ် price ခန့်မှန်း) ဖြစ်သောကြောင့် **MSE** — Mean Squared Error သုံးသည်:

```text
MSE = mean( (predicted − actual)² )
```

- ကွာဟ `10` → ပြစ်ဒဏ် `100`  
- ကွာဟ `100` → ပြစ်ဒဏ် `10_000`  

နှစ်ထပ်ကိန်းတင်ခြင်းကြောင့် **အမှားကြီး** များကို ပိုပြင်းပြင်း အပြစ်ပေးသည်။

ကုဒ် (`src/train.py`):

```python
loss_fn = nn.MSELoss()
loss = loss_fn(pred, y_train_n)  # normalize လုပ်ထားသော price ပေါ်
```

### အခြား loss function များ စာရင်း

| Loss | ဖော်မြူလာ (အကျဉ်း) | သုံးရန် | မှတ်ချက် |
|------|----------------|----------|-------|
| **MSE** (L2) | ပျမ်းမျှ `(pred − y)²` | Regression | **ဤ project။** အမှားကြီးကို ပြင်းပြင်း အပြစ်ပေး |
| **MAE** (L1) | ပျမ်းမျှ `\|pred − y\|` | Regression | မျဉ်းဖြောင့် ပြစ်ဒဏ်; outlier ပိုခံနိုင် |
| **Huber** | ကွာဟသေး → MSE၊ ကြီး → MAE | Regression | MSE နှင့် MAE အလယ်အလတ် |
| **Smooth L1** | Huber နှင့် ဆင်တူ | Regression / boxes | Vision detection တွင် မကြာခဏ |
| **RMSE** | `√MSE` | Regression metric | MSE နှင့် အစဉ်အတူ; တင်ပြရန် သုံးများ |
| **MAPE** | ပျမ်းမျှ `\|pred − y\| / \|y\|` | ရာခိုင်နှုန်း အမှား | စကေးမလို; y≈0 တွင် မတည်ငြိမ် |
| **Binary cross-entropy** | 0/1 label ၏ log-prob | Binary classification | ဟုတ်/မဟုတ်၊ spam စသည် |
| **Cross-entropy** (NLL) | −log p(မှန်သော class) | Multi-class | ပုံခွဲ၊ NLP classifier |
| **Sparse categorical CE** | class id ကိန်းဖြင့် CE | Multi-class | အတူတူပင်; label ကို int ထား |
| **KL divergence** | ဖြန့်ဝေမှု နှစ်ခု ကွာဟ | Distillation / probs | ဖြန့်ဝေမှု ဘယ်လောက် ကွာသလဲ |
| **CTC** | alignment မလို sequence loss | Speech / OCR | အရှည် မတူသော sequence |
| **Contrastive / InfoNCE** | ဆင်တူ ဆွဲ၊ မတူ တွန်း | Embeddings / SSL | Similarity သင်ယူခြင်း |

မှတ်ရန် အတိုချုပ်:

- **ဂဏန်း ထုတ်** (price, အပူချိန်) → MSE / MAE / Huber  
- **Class ထုတ်** (ကြောင်/ခွေး, token id) → cross-entropy  
- **ဤ repo** → MSE၊ အကြောင်းမှာ output က စဉ်ဆက်မပြတ် price တစ်ခု ဖြစ်သောကြောင့်

---

---

[အညွှန်း](README.md) · [အရင်](07-why-neurons.md) · [နောက်](09-activation.md) · [English](../en/08-loss.md) · [中文版](../cn/08-loss.md)
