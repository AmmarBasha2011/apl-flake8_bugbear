"""مولّد تلقائياً — مكتبة flake8_bugbear لـ APL.

مكتبة bugbear للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية bugbear، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLAKE8_BUGBEAR_FUNCS = {
    "بوجبير_B_008_ناميد_يكسبر_فيندير": "bugbear.B008NamedExprFinder",
    "بوجبير_B_008_ناميد_يكسبر_فيندير_فيسيت_جينيراتور_يكسب": "bugbear.B008NamedExprFinder.visit_GeneratorExp",
    "بوجبير_B_008_ناميد_يكسبر_فيندير_فيسيت_لامبدا": "bugbear.B008NamedExprFinder.visit_Lambda",
    "بوجبير_B_020_اتريبوت_فيندير": "bugbear.B020AttributeFinder",
    "بوجبير_B_020_اتريبوت_فيندير_فيسيت_اتريبوت": "bugbear.B020AttributeFinder.visit_Attribute",
    "بوجبير_B_020_اتريبوت_فيندير_فيسيت_لامبدا": "bugbear.B020AttributeFinder.visit_Lambda",
    "بوجبير_B_020_اسم_فيندير": "bugbear.B020NameFinder",
    "بوجبير_B_020_اسم_فيندير_فيسيت_جينيراتور_يكسب": "bugbear.B020NameFinder.visit_GeneratorExp",
    "بوجبير_B_020_اسم_فيندير_فيسيت_قائمة_كومب": "bugbear.B020NameFinder.visit_ListComp",
    "بوجبير_B_020_اسم_فيندير_فيسيت_قاموس_كومب": "bugbear.B020NameFinder.visit_DictComp",
    "بوجبير_B_020_اسم_فيندير_فيسيت_كومبريهينسيون": "bugbear.B020NameFinder.visit_comprehension",
    "بوجبير_B_020_اسم_فيندير_فيسيت_لامبدا": "bugbear.B020NameFinder.visit_Lambda",
    "بوجبير_B_040_كاوغت_استثناء": "bugbear.B040CaughtException",
    "بوجبير_B_041_فاريابل_مفتاح_نوع": "bugbear.B041VariableKeyType",
    "بوجبير_B_041_ونهاندليد_مفتاح_نوع": "bugbear.B041UnhandledKeyType",
    "بوجبير_B_909_تشيكير": "bugbear.B909Checker",
    "بوجبير_B_909_تشيكير_فيسيت": "bugbear.B909Checker.visit",
    "بوجبير_B_909_تشيكير_فيسيت_احذف": "bugbear.B909Checker.visit_Delete",
    "بوجبير_B_909_تشيكير_فيسيت_استدعاء": "bugbear.B909Checker.visit_Call",
    "بوجبير_B_909_تشيكير_فيسيت_اسيجن": "bugbear.B909Checker.visit_Assign",
    "بوجبير_B_909_تشيكير_فيسيت_ان_اسيجن": "bugbear.B909Checker.visit_AnnAssign",
    "بوجبير_B_909_تشيكير_فيسيت_اوج_اسيجن": "bugbear.B909Checker.visit_AugAssign",
    "بوجبير_B_909_تشيكير_فيسيت_يف": "bugbear.B909Checker.visit_If",
    "بوجبير_B_913_وساج_فيندير": "bugbear.B913UsageFinder",
    "بوجبير_B_913_وساج_فيندير_فيسيت_اسم": "bugbear.B913UsageFinder.visit_Name",
    "بوجبير_B_913_وساج_فيندير_فيسيت_اوج_اسيجن": "bugbear.B913UsageFinder.visit_AugAssign",
    "بوجبير_B_913_وساج_فيندير_فيسيت_جينيراتور_يكسب": "bugbear.B913UsageFinder.visit_GeneratorExp",
    "بوجبير_B_913_وساج_فيندير_فيسيت_ضبط_كومب": "bugbear.B913UsageFinder.visit_SetComp",
    "بوجبير_B_913_وساج_فيندير_فيسيت_قائمة_كومب": "bugbear.B913UsageFinder.visit_ListComp",
    "بوجبير_B_913_وساج_فيندير_فيسيت_قاموس_كومب": "bugbear.B913UsageFinder.visit_DictComp",
    "بوجبير_است_بوسيتيون_نود": "bugbear.AstPositionNode",
    "بوجبير_اسم_فيندير": "bugbear.NameFinder",
    "بوجبير_اسم_فيندير_فيسيت": "bugbear.NameFinder.visit",
    "بوجبير_اسم_فيندير_فيسيت_اسم": "bugbear.NameFinder.visit_Name",
    "بوجبير_بوج_بير_تشيكير": "bugbear.BugBearChecker",
    "بوجبير_بوج_بير_تشيكير_أضف_خيارات": "bugbear.BugBearChecker.add_options",
    "بوجبير_بوج_بير_تشيكير_ادابت_خطأ": "bugbear.BugBearChecker.adapt_error",
    "بوجبير_بوج_بير_تشيكير_جين_توكين_باسيد_تشيكس": "bugbear.BugBearChecker.gen_token_based_checks",
    "بوجبير_بوج_بير_تشيكير_جين_سطر_باسيد_تشيكس": "bugbear.BugBearChecker.gen_line_based_checks",
    "بوجبير_بوج_بير_تشيكير_حمّل_ملف": "bugbear.BugBearChecker.load_file",
    "بوجبير_بوج_بير_تشيكير_شاولد_وارن": "bugbear.BugBearChecker.should_warn",
    "بوجبير_بوج_بير_تشيكير_شغّل": "bugbear.BugBearChecker.run",
    "بوجبير_بوج_بير_فيسيتور": "bugbear.BugBearVisitor",
    "بوجبير_بوج_بير_فيسيتور_أضف_خطأ": "bugbear.BugBearVisitor.add_error",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_005": "bugbear.BugBearVisitor.check_for_b005",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_006_اند_ب_008": "bugbear.BugBearVisitor.check_for_b006_and_b008",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_007": "bugbear.BugBearVisitor.check_for_b007",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_011": "bugbear.BugBearVisitor.check_for_b011",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_012": "bugbear.BugBearVisitor.check_for_b012",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_013_ب_014_ب_029_ب_030": "bugbear.BugBearVisitor.check_for_b013_b014_b029_b030",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_015": "bugbear.BugBearVisitor.check_for_b015",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_016": "bugbear.BugBearVisitor.check_for_b016",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_017": "bugbear.BugBearVisitor.check_for_b017",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_018": "bugbear.BugBearVisitor.check_for_b018",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_019": "bugbear.BugBearVisitor.check_for_b019",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_020": "bugbear.BugBearVisitor.check_for_b020",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_021": "bugbear.BugBearVisitor.check_for_b021",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_022": "bugbear.BugBearVisitor.check_for_b022",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_023": "bugbear.BugBearVisitor.check_for_b023",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_024_اند_ب_027": "bugbear.BugBearVisitor.check_for_b024_and_b027",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_025": "bugbear.BugBearVisitor.check_for_b025",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_026": "bugbear.BugBearVisitor.check_for_b026",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_028": "bugbear.BugBearVisitor.check_for_b028",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_031": "bugbear.BugBearVisitor.check_for_b031",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_032": "bugbear.BugBearVisitor.check_for_b032",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_033": "bugbear.BugBearVisitor.check_for_b033",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_034": "bugbear.BugBearVisitor.check_for_b034",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_035": "bugbear.BugBearVisitor.check_for_b035",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_039": "bugbear.BugBearVisitor.check_for_b039",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_040_أضف_نوت": "bugbear.BugBearVisitor.check_for_b040_add_note",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_040_وساج": "bugbear.BugBearVisitor.check_for_b040_usage",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_041": "bugbear.BugBearVisitor.check_for_b041",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_042": "bugbear.BugBearVisitor.check_for_b042",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_044": "bugbear.BugBearVisitor.check_for_b044",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_045": "bugbear.BugBearVisitor.check_for_b045",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_046": "bugbear.BugBearVisitor.check_for_b046",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_047": "bugbear.BugBearVisitor.check_for_b047",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_048": "bugbear.BugBearVisitor.check_for_b048",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_049": "bugbear.BugBearVisitor.check_for_b049",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_901": "bugbear.BugBearVisitor.check_for_b901",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_902": "bugbear.BugBearVisitor.check_for_b902",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_903": "bugbear.BugBearVisitor.check_for_b903",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_904": "bugbear.BugBearVisitor.check_for_b904",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_905": "bugbear.BugBearVisitor.check_for_b905",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_906": "bugbear.BugBearVisitor.check_for_b906",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_907": "bugbear.BugBearVisitor.check_for_b907",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_908": "bugbear.BugBearVisitor.check_for_b908",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_909": "bugbear.BugBearVisitor.check_for_b909",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_910": "bugbear.BugBearVisitor.check_for_b910",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_911": "bugbear.BugBearVisitor.check_for_b911",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_912": "bugbear.BugBearVisitor.check_for_b912",
    "بوجبير_بوج_بير_فيسيتور_تشيك_فور_ب_913": "bugbear.BugBearVisitor.check_for_b913",
    "بوجبير_بوج_بير_فيسيتور_جد_مزخرف_اسم": "bugbear.BugBearVisitor.find_decorator_name",
    "بوجبير_بوج_بير_فيسيتور_فيسيت": "bugbear.BugBearVisitor.visit",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_U_أضف": "bugbear.BugBearVisitor.visit_UAdd",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_استدعاء": "bugbear.BugBearVisitor.visit_Call",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_اسم": "bugbear.BugBearVisitor.visit_Name",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_اسيجن": "bugbear.BugBearVisitor.visit_Assign",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_اسيرت": "bugbear.BugBearVisitor.visit_Assert",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_اسينك_فور": "bugbear.BugBearVisitor.visit_AsyncFor",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_اسينك_فونكتيون_ديف": "bugbear.BugBearVisitor.visit_AsyncFunctionDef",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_ان_اسيجن": "bugbear.BugBearVisitor.visit_AnnAssign",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_تري": "bugbear.BugBearVisitor.visit_Try",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_تري_ستار": "bugbear.BugBearVisitor.visit_TryStar",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_جلوبال": "bugbear.BugBearVisitor.visit_Global",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_جوينيد_نص": "bugbear.BugBearVisitor.visit_JoinedStr",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_جينيراتور_يكسب": "bugbear.BugBearVisitor.visit_GeneratorExp",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_ريتورن": "bugbear.BugBearVisitor.visit_Return",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_ريس": "bugbear.BugBearVisitor.visit_Raise",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_ضبط": "bugbear.BugBearVisitor.visit_Set",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_ضبط_كومب": "bugbear.BugBearVisitor.visit_SetComp",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_طابق_اس": "bugbear.BugBearVisitor.visit_MatchAs",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_طابق_ستار": "bugbear.BugBearVisitor.visit_MatchStar",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_طابق_مابينج": "bugbear.BugBearVisitor.visit_MatchMapping",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_فور": "bugbear.BugBearVisitor.visit_For",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_فونكتيون_ديف": "bugbear.BugBearVisitor.visit_FunctionDef",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_قائمة_كومب": "bugbear.BugBearVisitor.visit_ListComp",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_قاموس": "bugbear.BugBearVisitor.visit_Dict",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_قاموس_كومب": "bugbear.BugBearVisitor.visit_DictComp",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_كلاس_ديف": "bugbear.BugBearVisitor.visit_ClassDef",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_كومبار": "bugbear.BugBearVisitor.visit_Compare",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_مودول": "bugbear.BugBearVisitor.visit_Module",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_ناميد_يكسبر": "bugbear.BugBearVisitor.visit_NamedExpr",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_وهيل": "bugbear.BugBearVisitor.visit_While",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_ويث": "bugbear.BugBearVisitor.visit_With",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_يكسيبت_هاندلير": "bugbear.BugBearVisitor.visit_ExceptHandler",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_يلد": "bugbear.BugBearVisitor.visit_Yield",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_يلد_فروم": "bugbear.BugBearVisitor.visit_YieldFrom",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_يمبورت": "bugbear.BugBearVisitor.visit_Import",
    "بوجبير_بوج_بير_فيسيتور_فيسيت_يمبورت_فروم": "bugbear.BugBearVisitor.visit_ImportFrom",
    "بوجبير_بوج_بير_فيسيتور_والك_فونكتيون_بودي": "bugbear.BugBearVisitor.walk_function_body",
    "بوجبير_بوج_بير_فيسيتور_ين_كلاس_ينيت": "bugbear.BugBearVisitor.in_class_init",
    "بوجبير_تشيلدرين_ين_سكوب": "bugbear.children_in_scope",
    "بوجبير_خطأ": "bugbear.Error",
    "بوجبير_خطأ_2": "bugbear.error",
    "بوجبير_فونكتيون_ديف_ديفاولتس_فيسيتور": "bugbear.FunctionDefDefaultsVisitor",
    "بوجبير_فونكتيون_ديف_ديفاولتس_فيسيتور_فيسيت": "bugbear.FunctionDefDefaultsVisitor.visit",
    "بوجبير_فونكتيون_ديف_ديفاولتس_فيسيتور_فيسيت_استدعاء": "bugbear.FunctionDefDefaultsVisitor.visit_Call",
    "بوجبير_فونكتيون_ديف_ديفاولتس_فيسيتور_فيسيت_جينيراتور_يكسب": "bugbear.FunctionDefDefaultsVisitor.visit_GeneratorExp",
    "بوجبير_فونكتيون_ديف_ديفاولتس_فيسيتور_فيسيت_لامبدا": "bugbear.FunctionDefDefaultsVisitor.visit_Lambda",
    "بوجبير_فونكتيون_ديف_ديفاولتس_فيسيتور_فيسيت_موتابل_ليتيرال_ور_كومبريهينسيون": "bugbear.FunctionDefDefaultsVisitor.visit_mutable_literal_or_comprehension",
    "بوجبير_فونكتيون_ديف_ديفاولتس_فيسيتور_فيسيت_ناميد_يكسبر": "bugbear.FunctionDefDefaultsVisitor.visit_NamedExpr",
    "بوجبير_كومبوس_استدعاء_مسار": "bugbear.compose_call_path",
    "بوجبير_كونتيكست": "bugbear.Context",
    "بوجبير_ناميد_يكسبر_فيندير": "bugbear.NamedExprFinder",
    "بوجبير_ناميد_يكسبر_فيندير_فيسيت": "bugbear.NamedExprFinder.visit",
    "بوجبير_ناميد_يكسبر_فيندير_فيسيت_ناميد_يكسبر": "bugbear.NamedExprFinder.visit_NamedExpr",
    "بوجبير_ناميس_فروم_اسيجنمينتس": "bugbear.names_from_assignments",
    "بوجبير_هل_اسم": "bugbear.is_name",
    "بوجبير_يكسيبت_أساس_استثناء_فيسيتور": "bugbear.ExceptBaseExceptionVisitor",
    "بوجبير_يكسيبت_أساس_استثناء_فيسيتور_ري_ريسيد": "bugbear.ExceptBaseExceptionVisitor.re_raised",
    "بوجبير_يكسيبت_أساس_استثناء_فيسيتور_فيسيت_ريس": "bugbear.ExceptBaseExceptionVisitor.visit_Raise",
    "بوجبير_يكسيبت_أساس_استثناء_فيسيتور_فيسيت_يكسيبت_هاندلير": "bugbear.ExceptBaseExceptionVisitor.visit_ExceptHandler",
}

FLAKE8_BUGBEAR_CONSTS = {
    "بوجبير_بوج_بير_فيسيتور_NODE_نافذة_SIZE": "bugbear.BugBearVisitor.NODE_WINDOW_SIZE",
}

IMPORT_MODULES = ['bugbear']
IMPORT_CHECK = r"(?<![\w.])(?:bugbear)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLAKE8_BUGBEAR_HELP = [
    "# flake8_bugbear - مكتبة bugbear للغة APL",
]

_FLAKE8_BUGBEAR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flake8_bugbear_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLAKE8_BUGBEAR_CONSTS:
        return FLAKE8_BUGBEAR_CONSTS[word]
    if word in FLAKE8_BUGBEAR_FUNCS:
        return FLAKE8_BUGBEAR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLAKE8_BUGBEAR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLAKE8_BUGBEAR_TOKEN.sub(_flake8_bugbear_replace, text)
