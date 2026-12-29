Last updated: 2026-12-07

# مكتبة flake8_bugbear للغة APL

مكتبة bugbear للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `bugbear`.

## التثبيت

```
عمار مكتبة تحميل flake8_bugbear
```

أو من داخل مشروعك:

```apl
استورد bugbear
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `bugbear`، فلازم تكون متسطبة:

```
pip install flake8-bugbear
```

## الكلمات اللي بتضيفها

**154 عنصراً عربياً** (الدوال: 153، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بوجبير_B_008_ناميد_يكسبر_فيندير` | `bugbear.B008NamedExprFinder` | دالة |
| `بوجبير_B_008_ناميد_يكسبر_فيندير_فيسيت_جينيراتور_يكسب` | `bugbear.B008NamedExprFinder.visit_GeneratorExp` | دالة |
| `بوجبير_B_008_ناميد_يكسبر_فيندير_فيسيت_لامبدا` | `bugbear.B008NamedExprFinder.visit_Lambda` | دالة |
| `بوجبير_B_020_اتريبوت_فيندير` | `bugbear.B020AttributeFinder` | دالة |
| `بوجبير_B_020_اتريبوت_فيندير_فيسيت_اتريبوت` | `bugbear.B020AttributeFinder.visit_Attribute` | دالة |
| `بوجبير_B_020_اتريبوت_فيندير_فيسيت_لامبدا` | `bugbear.B020AttributeFinder.visit_Lambda` | دالة |
| `بوجبير_B_020_اسم_فيندير` | `bugbear.B020NameFinder` | دالة |
| `بوجبير_B_020_اسم_فيندير_فيسيت_جينيراتور_يكسب` | `bugbear.B020NameFinder.visit_GeneratorExp` | دالة |
| `بوجبير_B_020_اسم_فيندير_فيسيت_قائمة_كومب` | `bugbear.B020NameFinder.visit_ListComp` | دالة |
| `بوجبير_B_020_اسم_فيندير_فيسيت_قاموس_كومب` | `bugbear.B020NameFinder.visit_DictComp` | دالة |
| `بوجبير_B_020_اسم_فيندير_فيسيت_كومبريهينسيون` | `bugbear.B020NameFinder.visit_comprehension` | دالة |
| `بوجبير_B_020_اسم_فيندير_فيسيت_لامبدا` | `bugbear.B020NameFinder.visit_Lambda` | دالة |
| `بوجبير_B_040_كاوغت_استثناء` | `bugbear.B040CaughtException` | دالة |
| `بوجبير_B_041_فاريابل_مفتاح_نوع` | `bugbear.B041VariableKeyType` | دالة |
| `بوجبير_B_041_ونهاندليد_مفتاح_نوع` | `bugbear.B041UnhandledKeyType` | دالة |
| `بوجبير_B_909_تشيكير` | `bugbear.B909Checker` | دالة |
| `بوجبير_B_909_تشيكير_فيسيت` | `bugbear.B909Checker.visit` | دالة |
| `بوجبير_B_909_تشيكير_فيسيت_احذف` | `bugbear.B909Checker.visit_Delete` | دالة |
| `بوجبير_B_909_تشيكير_فيسيت_استدعاء` | `bugbear.B909Checker.visit_Call` | دالة |
| `بوجبير_B_909_تشيكير_فيسيت_اسيجن` | `bugbear.B909Checker.visit_Assign` | دالة |
| `بوجبير_B_909_تشيكير_فيسيت_ان_اسيجن` | `bugbear.B909Checker.visit_AnnAssign` | دالة |
| `بوجبير_B_909_تشيكير_فيسيت_اوج_اسيجن` | `bugbear.B909Checker.visit_AugAssign` | دالة |
| `بوجبير_B_909_تشيكير_فيسيت_يف` | `bugbear.B909Checker.visit_If` | دالة |
| `بوجبير_B_913_وساج_فيندير` | `bugbear.B913UsageFinder` | دالة |
| `بوجبير_B_913_وساج_فيندير_فيسيت_اسم` | `bugbear.B913UsageFinder.visit_Name` | دالة |
| `بوجبير_B_913_وساج_فيندير_فيسيت_اوج_اسيجن` | `bugbear.B913UsageFinder.visit_AugAssign` | دالة |
| `بوجبير_B_913_وساج_فيندير_فيسيت_جينيراتور_يكسب` | `bugbear.B913UsageFinder.visit_GeneratorExp` | دالة |
| `بوجبير_B_913_وساج_فيندير_فيسيت_ضبط_كومب` | `bugbear.B913UsageFinder.visit_SetComp` | دالة |
| `بوجبير_B_913_وساج_فيندير_فيسيت_قائمة_كومب` | `bugbear.B913UsageFinder.visit_ListComp` | دالة |
| `بوجبير_B_913_وساج_فيندير_فيسيت_قاموس_كومب` | `bugbear.B913UsageFinder.visit_DictComp` | دالة |
| `بوجبير_است_بوسيتيون_نود` | `bugbear.AstPositionNode` | دالة |
| `بوجبير_اسم_فيندير` | `bugbear.NameFinder` | دالة |
| `بوجبير_اسم_فيندير_فيسيت` | `bugbear.NameFinder.visit` | دالة |
| `بوجبير_اسم_فيندير_فيسيت_اسم` | `bugbear.NameFinder.visit_Name` | دالة |
| `بوجبير_بوج_بير_تشيكير` | `bugbear.BugBearChecker` | دالة |
| `بوجبير_بوج_بير_تشيكير_أضف_خيارات` | `bugbear.BugBearChecker.add_options` | دالة |
| `بوجبير_بوج_بير_تشيكير_ادابت_خطأ` | `bugbear.BugBearChecker.adapt_error` | دالة |
| `بوجبير_بوج_بير_تشيكير_جين_توكين_باسيد_تشيكس` | `bugbear.BugBearChecker.gen_token_based_checks` | دالة |
| `بوجبير_بوج_بير_تشيكير_جين_سطر_باسيد_تشيكس` | `bugbear.BugBearChecker.gen_line_based_checks` | دالة |
| `بوجبير_بوج_بير_تشيكير_حمّل_ملف` | `bugbear.BugBearChecker.load_file` | دالة |
| `بوجبير_بوج_بير_تشيكير_شاولد_وارن` | `bugbear.BugBearChecker.should_warn` | دالة |
| `بوجبير_بوج_بير_تشيكير_شغّل` | `bugbear.BugBearChecker.run` | دالة |
| `بوجبير_بوج_بير_فيسيتور` | `bugbear.BugBearVisitor` | دالة |
| `بوجبير_بوج_بير_فيسيتور_أضف_خطأ` | `bugbear.BugBearVisitor.add_error` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_005` | `bugbear.BugBearVisitor.check_for_b005` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_006_اند_ب_008` | `bugbear.BugBearVisitor.check_for_b006_and_b008` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_007` | `bugbear.BugBearVisitor.check_for_b007` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_011` | `bugbear.BugBearVisitor.check_for_b011` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_012` | `bugbear.BugBearVisitor.check_for_b012` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_013_ب_014_ب_029_ب_030` | `bugbear.BugBearVisitor.check_for_b013_b014_b029_b030` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_015` | `bugbear.BugBearVisitor.check_for_b015` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_016` | `bugbear.BugBearVisitor.check_for_b016` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_017` | `bugbear.BugBearVisitor.check_for_b017` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_018` | `bugbear.BugBearVisitor.check_for_b018` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_019` | `bugbear.BugBearVisitor.check_for_b019` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_020` | `bugbear.BugBearVisitor.check_for_b020` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_021` | `bugbear.BugBearVisitor.check_for_b021` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_022` | `bugbear.BugBearVisitor.check_for_b022` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_023` | `bugbear.BugBearVisitor.check_for_b023` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_024_اند_ب_027` | `bugbear.BugBearVisitor.check_for_b024_and_b027` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_025` | `bugbear.BugBearVisitor.check_for_b025` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_026` | `bugbear.BugBearVisitor.check_for_b026` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_028` | `bugbear.BugBearVisitor.check_for_b028` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_031` | `bugbear.BugBearVisitor.check_for_b031` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_032` | `bugbear.BugBearVisitor.check_for_b032` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_033` | `bugbear.BugBearVisitor.check_for_b033` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_034` | `bugbear.BugBearVisitor.check_for_b034` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_035` | `bugbear.BugBearVisitor.check_for_b035` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_039` | `bugbear.BugBearVisitor.check_for_b039` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_040_أضف_نوت` | `bugbear.BugBearVisitor.check_for_b040_add_note` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_040_وساج` | `bugbear.BugBearVisitor.check_for_b040_usage` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_041` | `bugbear.BugBearVisitor.check_for_b041` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_042` | `bugbear.BugBearVisitor.check_for_b042` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_044` | `bugbear.BugBearVisitor.check_for_b044` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_045` | `bugbear.BugBearVisitor.check_for_b045` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_046` | `bugbear.BugBearVisitor.check_for_b046` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_047` | `bugbear.BugBearVisitor.check_for_b047` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_048` | `bugbear.BugBearVisitor.check_for_b048` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_049` | `bugbear.BugBearVisitor.check_for_b049` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_901` | `bugbear.BugBearVisitor.check_for_b901` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_902` | `bugbear.BugBearVisitor.check_for_b902` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_903` | `bugbear.BugBearVisitor.check_for_b903` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_904` | `bugbear.BugBearVisitor.check_for_b904` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_905` | `bugbear.BugBearVisitor.check_for_b905` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_906` | `bugbear.BugBearVisitor.check_for_b906` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_907` | `bugbear.BugBearVisitor.check_for_b907` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_908` | `bugbear.BugBearVisitor.check_for_b908` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_909` | `bugbear.BugBearVisitor.check_for_b909` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_910` | `bugbear.BugBearVisitor.check_for_b910` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_911` | `bugbear.BugBearVisitor.check_for_b911` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_912` | `bugbear.BugBearVisitor.check_for_b912` | دالة |
| `بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_913` | `bugbear.BugBearVisitor.check_for_b913` | دالة |
| `بوجبير_بوج_بير_فيسيتور_جد_مزخرف_اسم` | `bugbear.BugBearVisitor.find_decorator_name` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت` | `bugbear.BugBearVisitor.visit` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_U_أضف` | `bugbear.BugBearVisitor.visit_UAdd` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_استدعاء` | `bugbear.BugBearVisitor.visit_Call` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_اسم` | `bugbear.BugBearVisitor.visit_Name` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_اسيجن` | `bugbear.BugBearVisitor.visit_Assign` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_اسيرت` | `bugbear.BugBearVisitor.visit_Assert` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_اسينك_فور` | `bugbear.BugBearVisitor.visit_AsyncFor` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_اسينك_فونكتيون_ديف` | `bugbear.BugBearVisitor.visit_AsyncFunctionDef` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_ان_اسيجن` | `bugbear.BugBearVisitor.visit_AnnAssign` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_تري` | `bugbear.BugBearVisitor.visit_Try` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_تري_ستار` | `bugbear.BugBearVisitor.visit_TryStar` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_جلوبال` | `bugbear.BugBearVisitor.visit_Global` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_جوينيد_نص` | `bugbear.BugBearVisitor.visit_JoinedStr` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_جينيراتور_يكسب` | `bugbear.BugBearVisitor.visit_GeneratorExp` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_ريتورن` | `bugbear.BugBearVisitor.visit_Return` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_ريس` | `bugbear.BugBearVisitor.visit_Raise` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_ضبط` | `bugbear.BugBearVisitor.visit_Set` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_ضبط_كومب` | `bugbear.BugBearVisitor.visit_SetComp` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_طابق_اس` | `bugbear.BugBearVisitor.visit_MatchAs` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_طابق_ستار` | `bugbear.BugBearVisitor.visit_MatchStar` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_طابق_مابينج` | `bugbear.BugBearVisitor.visit_MatchMapping` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_فور` | `bugbear.BugBearVisitor.visit_For` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_فونكتيون_ديف` | `bugbear.BugBearVisitor.visit_FunctionDef` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_قائمة_كومب` | `bugbear.BugBearVisitor.visit_ListComp` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_قاموس` | `bugbear.BugBearVisitor.visit_Dict` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_قاموس_كومب` | `bugbear.BugBearVisitor.visit_DictComp` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_كلاس_ديف` | `bugbear.BugBearVisitor.visit_ClassDef` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_كومبار` | `bugbear.BugBearVisitor.visit_Compare` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_مودول` | `bugbear.BugBearVisitor.visit_Module` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_ناميد_يكسبر` | `bugbear.BugBearVisitor.visit_NamedExpr` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_وهيل` | `bugbear.BugBearVisitor.visit_While` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_ويث` | `bugbear.BugBearVisitor.visit_With` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_يكسيبت_هاندلير` | `bugbear.BugBearVisitor.visit_ExceptHandler` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_يلد` | `bugbear.BugBearVisitor.visit_Yield` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_يلد_فروم` | `bugbear.BugBearVisitor.visit_YieldFrom` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_يمبورت` | `bugbear.BugBearVisitor.visit_Import` | دالة |
| `بوجبير_بوج_بير_فيسيتور_فيسيت_يمبورت_فروم` | `bugbear.BugBearVisitor.visit_ImportFrom` | دالة |
| `بوجبير_بوج_بير_فيسيتور_والك_فونكتيون_بودي` | `bugbear.BugBearVisitor.walk_function_body` | دالة |
| `بوجبير_بوج_بير_فيسيتور_ين_كلاس_ينيت` | `bugbear.BugBearVisitor.in_class_init` | دالة |
| `بوجبير_تشيلدرين_ين_سكوب` | `bugbear.children_in_scope` | دالة |
| `بوجبير_خطأ` | `bugbear.Error` | دالة |
| `بوجبير_خطأ_2` | `bugbear.error` | دالة |
| `بوجبير_فونكتيون_ديف_ديفاولتس_فيسيتور` | `bugbear.FunctionDefDefaultsVisitor` | دالة |
| `بوجبير_فونكتيون_ديف_ديفاولتس_فيسيتور_فيسيت` | `bugbear.FunctionDefDefaultsVisitor.visit` | دالة |
| `بوجبير_فونكتيون_ديف_ديفاولتس_فيسيتور_فيسيت_استدعاء` | `bugbear.FunctionDefDefaultsVisitor.visit_Call` | دالة |
| `بوجبير_فونكتيون_ديف_ديفاولتس_فيسيتور_فيسيت_جينيراتور_يكسب` | `bugbear.FunctionDefDefaultsVisitor.visit_GeneratorExp` | دالة |
| `بوجبير_فونكتيون_ديف_ديفاولتس_فيسيتور_فيسيت_لامبدا` | `bugbear.FunctionDefDefaultsVisitor.visit_Lambda` | دالة |
| `بوجبير_فونكتيون_ديف_ديفاولتس_فيسيتور_فيسيت_موتابل_ليتيرال_ور_كومبريهينسيون` | `bugbear.FunctionDefDefaultsVisitor.visit_mutable_literal_or_comprehension` | دالة |
| `بوجبير_فونكتيون_ديف_ديفاولتس_فيسيتور_فيسيت_ناميد_يكسبر` | `bugbear.FunctionDefDefaultsVisitor.visit_NamedExpr` | دالة |
| `بوجبير_كومبوس_استدعاء_مسار` | `bugbear.compose_call_path` | دالة |
| `بوجبير_كونتيكست` | `bugbear.Context` | دالة |
| `بوجبير_ناميد_يكسبر_فيندير` | `bugbear.NamedExprFinder` | دالة |
| `بوجبير_ناميد_يكسبر_فيندير_فيسيت` | `bugbear.NamedExprFinder.visit` | دالة |
| `بوجبير_ناميد_يكسبر_فيندير_فيسيت_ناميد_يكسبر` | `bugbear.NamedExprFinder.visit_NamedExpr` | دالة |
| `بوجبير_ناميس_فروم_اسيجنمينتس` | `bugbear.names_from_assignments` | دالة |
| `بوجبير_هل_اسم` | `bugbear.is_name` | دالة |
| `بوجبير_يكسيبت_أساس_استثناء_فيسيتور` | `bugbear.ExceptBaseExceptionVisitor` | دالة |
| `بوجبير_يكسيبت_أساس_استثناء_فيسيتور_ري_ريسيد` | `bugbear.ExceptBaseExceptionVisitor.re_raised` | دالة |
| `بوجبير_يكسيبت_أساس_استثناء_فيسيتور_فيسيت_ريس` | `bugbear.ExceptBaseExceptionVisitor.visit_Raise` | دالة |
| `بوجبير_يكسيبت_أساس_استثناء_فيسيتور_فيسيت_يكسيبت_هاندلير` | `bugbear.ExceptBaseExceptionVisitor.visit_ExceptHandler` | دالة |
| `بوجبير_بوج_بير_فيسيتور_NODE_نافذة_SIZE` | `bugbear.BugBearVisitor.NODE_WINDOW_SIZE` | ثابت |
