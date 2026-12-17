# مكتبة solanaeasy للغة APL

مكتبة solanaeasy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `solanaeasy`.

## التثبيت

```
عمار مكتبة تحميل solanaeasy
```

أو من داخل مشروعك:

```apl
استورد solanaeasy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `solanaeasy`، فلازم تكون متسطبة:

```
pip install solanaeasy
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 35، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سولانا_إيزي_اسينك_كلينت_اسينك_سولانا_يسي` | `solanaeasy.async_client.AsyncSolanaEasy` | دالة |
| `سولانا_إيزي_اسينك_كلينت_اسينك_سولانا_يسي_أغلق` | `solanaeasy.async_client.AsyncSolanaEasy.close` | دالة |
| `سولانا_إيزي_اسينك_كلينت_اسينك_سولانا_يسي_إنشاء_بيمينت` | `solanaeasy.async_client.AsyncSolanaEasy.create_payment` | دالة |
| `سولانا_إيزي_اسينك_كلينت_اسينك_سولانا_يسي_انتظار_فور_كونفيرماتيون` | `solanaeasy.async_client.AsyncSolanaEasy.wait_for_confirmation` | دالة |
| `سولانا_إيزي_اسينك_كلينت_اسينك_سولانا_يسي_بروسيس_ويبهوك` | `solanaeasy.async_client.AsyncSolanaEasy.process_webhook` | دالة |
| `سولانا_إيزي_اسينك_كلينت_اسينك_سولانا_يسي_تشيك_ستاتوس` | `solanaeasy.async_client.AsyncSolanaEasy.check_status` | دالة |
| `سولانا_إيزي_اسينك_كلينت_اسينك_سولانا_يسي_ريجيستير_ويبهوك` | `solanaeasy.async_client.AsyncSolanaEasy.register_webhook` | دالة |
| `سولانا_إيزي_اسينك_كلينت_اسينك_سولانا_يسي_عند` | `solanaeasy.async_client.AsyncSolanaEasy.on` | دالة |
| `سولانا_إيزي_اسينك_كلينت_اسينك_سولانا_يسي_فيريفي_ويبهوك_سيجناتور` | `solanaeasy.async_client.AsyncSolanaEasy.verify_webhook_signature` | دالة |
| `سولانا_إيزي_اسينك_كلينت_اسينك_سولانا_يسي_قائمة_بيمينتس` | `solanaeasy.async_client.AsyncSolanaEasy.list_payments` | دالة |
| `سولانا_إيزي_كلينت_سولانا_يسي` | `solanaeasy.client.SolanaEasy` | دالة |
| `سولانا_إيزي_كلينت_سولانا_يسي_أغلق` | `solanaeasy.client.SolanaEasy.close` | دالة |
| `سولانا_إيزي_كلينت_سولانا_يسي_إنشاء_بيمينت` | `solanaeasy.client.SolanaEasy.create_payment` | دالة |
| `سولانا_إيزي_كلينت_سولانا_يسي_انتظار_فور_كونفيرماتيون` | `solanaeasy.client.SolanaEasy.wait_for_confirmation` | دالة |
| `سولانا_إيزي_كلينت_سولانا_يسي_بروسيس_ويبهوك` | `solanaeasy.client.SolanaEasy.process_webhook` | دالة |
| `سولانا_إيزي_كلينت_سولانا_يسي_تشيك_ستاتوس` | `solanaeasy.client.SolanaEasy.check_status` | دالة |
| `سولانا_إيزي_كلينت_سولانا_يسي_ريجيستير_ويبهوك` | `solanaeasy.client.SolanaEasy.register_webhook` | دالة |
| `سولانا_إيزي_كلينت_سولانا_يسي_ريفوند` | `solanaeasy.client.SolanaEasy.refund` | دالة |
| `سولانا_إيزي_كلينت_سولانا_يسي_عند` | `solanaeasy.client.SolanaEasy.on` | دالة |
| `سولانا_إيزي_كلينت_سولانا_يسي_فيريفي_ويبهوك_سيجناتور` | `solanaeasy.client.SolanaEasy.verify_webhook_signature` | دالة |
| `سولانا_إيزي_كلينت_سولانا_يسي_قائمة_بيمينتس` | `solanaeasy.client.SolanaEasy.list_payments` | دالة |
| `سولانا_إيزي_موديلس_بيمينت_ريسيبت` | `solanaeasy.models.PaymentReceipt` | دالة |
| `سولانا_إيزي_موديلس_بيمينت_ستاتوس` | `solanaeasy.models.PaymentStatus` | دالة |
| `سولانا_إيزي_موديلس_بيمينت_سيسيون` | `solanaeasy.models.PaymentSession` | دالة |
| `سولانا_إيزي_موديلس_ويبهوك_يفينت` | `solanaeasy.models.WebhookEvent` | دالة |
| `سولانا_إيزي_يكسيبتيونس_انتظار_مهلة` | `solanaeasy.exceptions.WaitTimeout` | دالة |
| `سولانا_إيزي_يكسيبتيونس_اوثينتيكاتيون_خطأ` | `solanaeasy.exceptions.AuthenticationError` | دالة |
| `سولانا_إيزي_يكسيبتيونس_بيمينت_خطأ` | `solanaeasy.exceptions.PaymentError` | دالة |
| `سولانا_إيزي_يكسيبتيونس_ترانساكتيون_منتهي` | `solanaeasy.exceptions.TransactionExpired` | دالة |
| `سولانا_إيزي_يكسيبتيونس_سولانا_يسي_خطأ` | `solanaeasy.exceptions.SolanaEasyError` | دالة |
| `سولانا_إيزي_يكسيبتيونس_سيسيون_نوت_فاوند_خطأ` | `solanaeasy.exceptions.SessionNotFoundError` | دالة |
| `سولانا_إيزي_يكسيبتيونس_معدل_حد_خطأ` | `solanaeasy.exceptions.RateLimitError` | دالة |
| `سولانا_إيزي_يكسيبتيونس_نيتورك_كونجيستيون` | `solanaeasy.exceptions.NetworkCongestion` | دالة |
| `سولانا_إيزي_يكسيبتيونس_ويبهوك_خطأ` | `solanaeasy.exceptions.WebhookError` | دالة |
| `سولانا_إيزي_يكسيبتيونس_ينسوفيسينت_فوندس` | `solanaeasy.exceptions.InsufficientFunds` | دالة |
