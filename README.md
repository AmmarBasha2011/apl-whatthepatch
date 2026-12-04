# مكتبة whatthepatch للغة APL

مكتبة whatthepatch للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `whatthepatch`.

## التثبيت

```
عمار مكتبة تحميل whatthepatch
```

أو من داخل مشروعك:

```apl
استورد whatthepatch
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `whatthepatch`، فلازم تكون متسطبة:

```
pip install whatthepatch
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 31، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وهاتثيباتش_ابلي_ابلي_باتش` | `whatthepatch.apply.apply_patch` | دالة |
| `وهاتثيباتش_ابلي_ابلي_ديف` | `whatthepatch.apply.apply_diff` | دالة |
| `وهاتثيباتش_باتش_بارس_افتراضي_ديف` | `whatthepatch.patch.parse_default_diff` | دالة |
| `وهاتثيباتش_باتش_بارس_باتش` | `whatthepatch.patch.parse_patch` | دالة |
| `وهاتثيباتش_باتش_بارس_جيت_بيناري_ديف` | `whatthepatch.patch.parse_git_binary_diff` | دالة |
| `وهاتثيباتش_باتش_بارس_جيت_هيدير` | `whatthepatch.patch.parse_git_header` | دالة |
| `وهاتثيباتش_باتش_بارس_ديف` | `whatthepatch.patch.parse_diff` | دالة |
| `وهاتثيباتش_باتش_بارس_ديف_هيدير` | `whatthepatch.patch.parse_diff_header` | دالة |
| `وهاتثيباتش_باتش_بارس_ديفكمد_هيدير` | `whatthepatch.patch.parse_diffcmd_header` | دالة |
| `وهاتثيباتش_باتش_بارس_ركس_يد_ديف` | `whatthepatch.patch.parse_rcs_ed_diff` | دالة |
| `وهاتثيباتش_باتش_بارس_سفن_هيدير` | `whatthepatch.patch.parse_svn_header` | دالة |
| `وهاتثيباتش_باتش_بارس_سكم_هيدير` | `whatthepatch.patch.parse_scm_header` | دالة |
| `وهاتثيباتش_باتش_بارس_كفس_هيدير` | `whatthepatch.patch.parse_cvs_header` | دالة |
| `وهاتثيباتش_باتش_بارس_كونتيكست_ديف` | `whatthepatch.patch.parse_context_diff` | دالة |
| `وهاتثيباتش_باتش_بارس_كونتيكست_هيدير` | `whatthepatch.patch.parse_context_header` | دالة |
| `وهاتثيباتش_باتش_بارس_هيدير` | `whatthepatch.patch.parse_header` | دالة |
| `وهاتثيباتش_باتش_بارس_ونيفيد_ديف` | `whatthepatch.patch.parse_unified_diff` | دالة |
| `وهاتثيباتش_باتش_بارس_ونيفيد_هيدير` | `whatthepatch.patch.parse_unified_header` | دالة |
| `وهاتثيباتش_باتش_بارس_يد_ديف` | `whatthepatch.patch.parse_ed_diff` | دالة |
| `وهاتثيباتش_باتش_تشانج` | `whatthepatch.patch.Change` | دالة |
| `وهاتثيباتش_باتش_هيدير` | `whatthepatch.patch.header` | دالة |
| `وهاتثيباتش_سنيبيتس_احذف` | `whatthepatch.snippets.remove` | دالة |
| `وهاتثيباتش_سنيبيتس_فيندال_ريجيكس` | `whatthepatch.snippets.findall_regex` | دالة |
| `وهاتثيباتش_سنيبيتس_قسّم_حسب_ريجيكس` | `whatthepatch.snippets.split_by_regex` | دالة |
| `وهاتثيباتش_سنيبيتس_وهيتش` | `whatthepatch.snippets.which` | دالة |
| `وهاتثيباتش_يكسيبتيونس_ابلي_استثناء` | `whatthepatch.exceptions.ApplyException` | دالة |
| `وهاتثيباتش_يكسيبتيونس_بارس_استثناء` | `whatthepatch.exceptions.ParseException` | دالة |
| `وهاتثيباتش_يكسيبتيونس_سوبروسيس_استثناء` | `whatthepatch.exceptions.SubprocessException` | دالة |
| `وهاتثيباتش_يكسيبتيونس_هونك_ابلي_استثناء` | `whatthepatch.exceptions.HunkApplyException` | دالة |
| `وهاتثيباتش_يكسيبتيونس_هونك_استثناء` | `whatthepatch.exceptions.HunkException` | دالة |
| `وهاتثيباتش_يكسيبتيونس_وهات_ث_باتش_استثناء` | `whatthepatch.exceptions.WhatThePatchException` | دالة |
