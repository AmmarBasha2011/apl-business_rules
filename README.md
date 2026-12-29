Last updated: 2026-12-06

# مكتبة business_rules للغة APL

مكتبة business_rules للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `business_rules`.

## التثبيت

```
عمار مكتبة تحميل business_rules
```

أو من داخل مشروعك:

```apl
استورد business_rules
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `business_rules`، فلازم تكون متسطبة:

```
pip install business-rules
```

## الكلمات اللي بتضيفها

**60 عنصراً عربياً** (الدوال: 49، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بوسينيس_روليس_اكتيونس_أساس_اكتيونس` | `business_rules.actions.BaseActions` | دالة |
| `بوسينيس_روليس_اكتيونس_أساس_اكتيونس_جلب_كل_اكتيونس` | `business_rules.actions.BaseActions.get_all_actions` | دالة |
| `بوسينيس_روليس_اكتيونس_رول_اكتيون` | `business_rules.actions.rule_action` | دالة |
| `بوسينيس_روليس_فاريابليس_أساس_فاريابليس` | `business_rules.variables.BaseVariables` | دالة |
| `بوسينيس_روليس_فاريابليس_أساس_فاريابليس_جلب_كل_فاريابليس` | `business_rules.variables.BaseVariables.get_all_variables` | دالة |
| `بوسينيس_روليس_فاريابليس_بولين_رول_فاريابل` | `business_rules.variables.boolean_rule_variable` | دالة |
| `بوسينيس_روليس_فاريابليس_رول_فاريابل` | `business_rules.variables.rule_variable` | دالة |
| `بوسينيس_روليس_فاريابليس_سيليكت_رول_فاريابل` | `business_rules.variables.select_rule_variable` | دالة |
| `بوسينيس_روليس_فاريابليس_سيليكت_مولتيبل_رول_فاريابل` | `business_rules.variables.select_multiple_rule_variable` | دالة |
| `بوسينيس_روليس_فاريابليس_نص_رول_فاريابل` | `business_rules.variables.string_rule_variable` | دالة |
| `بوسينيس_روليس_فاريابليس_نوميريك_رول_فاريابل` | `business_rules.variables.numeric_rule_variable` | دالة |
| `بوسينيس_روليس_وبيراتورس_أساس_نوع` | `business_rules.operators.BaseType` | دالة |
| `بوسينيس_روليس_وبيراتورس_أساس_نوع_جلب_كل_وبيراتورس` | `business_rules.operators.BaseType.get_all_operators` | دالة |
| `بوسينيس_روليس_وبيراتورس_بولين_نوع` | `business_rules.operators.BooleanType` | دالة |
| `بوسينيس_روليس_وبيراتورس_بولين_نوع_هل_خطأ` | `business_rules.operators.BooleanType.is_false` | دالة |
| `بوسينيس_روليس_وبيراتورس_بولين_نوع_هل_صحيح` | `business_rules.operators.BooleanType.is_true` | دالة |
| `بوسينيس_روليس_وبيراتورس_سيليكت_مولتيبل_نوع` | `business_rules.operators.SelectMultipleType` | دالة |
| `بوسينيس_روليس_وبيراتورس_سيليكت_مولتيبل_نوع_شاريس_بالضبط_واحد_يليمينت_ويث` | `business_rules.operators.SelectMultipleType.shares_exactly_one_element_with` | دالة |
| `بوسينيس_روليس_وبيراتورس_سيليكت_مولتيبل_نوع_شاريس_عند_ليست_واحد_يليمينت_ويث` | `business_rules.operators.SelectMultipleType.shares_at_least_one_element_with` | دالة |
| `بوسينيس_روليس_وبيراتورس_سيليكت_مولتيبل_نوع_شاريس_نو_يليمينتس_ويث` | `business_rules.operators.SelectMultipleType.shares_no_elements_with` | دالة |
| `بوسينيس_روليس_وبيراتورس_سيليكت_مولتيبل_نوع_هل_كونتينيد_حسب` | `business_rules.operators.SelectMultipleType.is_contained_by` | دالة |
| `بوسينيس_روليس_وبيراتورس_سيليكت_مولتيبل_نوع_يحتوي_كل` | `business_rules.operators.SelectMultipleType.contains_all` | دالة |
| `بوسينيس_روليس_وبيراتورس_سيليكت_نوع` | `business_rules.operators.SelectType` | دالة |
| `بوسينيس_روليس_وبيراتورس_سيليكت_نوع_دويس_نوت_يحتوي` | `business_rules.operators.SelectType.does_not_contain` | دالة |
| `بوسينيس_روليس_وبيراتورس_سيليكت_نوع_يحتوي` | `business_rules.operators.SelectType.contains` | دالة |
| `بوسينيس_روليس_وبيراتورس_نص_نوع` | `business_rules.operators.StringType` | دالة |
| `بوسينيس_روليس_وبيراتورس_نص_نوع_ستارتس_ويث` | `business_rules.operators.StringType.starts_with` | دالة |
| `بوسينيس_روليس_وبيراتورس_نص_نوع_مطابقات_ريجيكس` | `business_rules.operators.StringType.matches_regex` | دالة |
| `بوسينيس_روليس_وبيراتورس_نص_نوع_نهاية_ويث` | `business_rules.operators.StringType.ends_with` | دالة |
| `بوسينيس_روليس_وبيراتورس_نص_نوع_نون_يمبتي` | `business_rules.operators.StringType.non_empty` | دالة |
| `بوسينيس_روليس_وبيراتورس_نص_نوع_يحتوي` | `business_rules.operators.StringType.contains` | دالة |
| `بوسينيس_روليس_وبيراتورس_نص_نوع_يكوال_إلى` | `business_rules.operators.StringType.equal_to` | دالة |
| `بوسينيس_روليس_وبيراتورس_نص_نوع_يكوال_إلى_كاس_ينسينسيتيف` | `business_rules.operators.StringType.equal_to_case_insensitive` | دالة |
| `بوسينيس_روليس_وبيراتورس_نوع_وبيراتور` | `business_rules.operators.type_operator` | دالة |
| `بوسينيس_روليس_وبيراتورس_نوميريك_نوع` | `business_rules.operators.NumericType` | دالة |
| `بوسينيس_روليس_وبيراتورس_نوميريك_نوع_جريتير_ثان` | `business_rules.operators.NumericType.greater_than` | دالة |
| `بوسينيس_روليس_وبيراتورس_نوميريك_نوع_جريتير_ثان_ور_يكوال_إلى` | `business_rules.operators.NumericType.greater_than_or_equal_to` | دالة |
| `بوسينيس_روليس_وبيراتورس_نوميريك_نوع_ليس_ثان` | `business_rules.operators.NumericType.less_than` | دالة |
| `بوسينيس_روليس_وبيراتورس_نوميريك_نوع_ليس_ثان_ور_يكوال_إلى` | `business_rules.operators.NumericType.less_than_or_equal_to` | دالة |
| `بوسينيس_روليس_وبيراتورس_نوميريك_نوع_يكوال_إلى` | `business_rules.operators.NumericType.equal_to` | دالة |
| `بوسينيس_روليس_وبيراتورس_يكسبورت_نوع` | `business_rules.operators.export_type` | دالة |
| `بوسينيس_روليس_وتيلس_عشري_إلى_ديسيمال` | `business_rules.utils.float_to_decimal` | دالة |
| `بوسينيس_روليس_وتيلس_فن_اسم_إلى_بريتي_لابيل` | `business_rules.utils.fn_name_to_pretty_label` | دالة |
| `بوسينيس_روليس_وتيلس_يكسبورت_رول_بيانات` | `business_rules.utils.export_rule_data` | دالة |
| `بوسينيس_روليس_ينجين_تشيك_شرط` | `business_rules.engine.check_condition` | دالة |
| `بوسينيس_روليس_ينجين_تشيك_كونديتيونس_ريكورسيفيلي` | `business_rules.engine.check_conditions_recursively` | دالة |
| `بوسينيس_روليس_ينجين_دو_اكتيونس` | `business_rules.engine.do_actions` | دالة |
| `بوسينيس_روليس_ينجين_شغّل` | `business_rules.engine.run` | دالة |
| `بوسينيس_روليس_ينجين_شغّل_كل` | `business_rules.engine.run_all` | دالة |
| `بوسينيس_روليس_فيلدس_FIELD_NO_INPUT` | `business_rules.fields.FIELD_NO_INPUT` | ثابت |
| `بوسينيس_روليس_فيلدس_FIELD_TEXT` | `business_rules.fields.FIELD_TEXT` | ثابت |
| `بوسينيس_روليس_فيلدس_FIELD_سيليكت` | `business_rules.fields.FIELD_SELECT` | ثابت |
| `بوسينيس_روليس_فيلدس_FIELD_سيليكت_مولتيبل` | `business_rules.fields.FIELD_SELECT_MULTIPLE` | ثابت |
| `بوسينيس_روليس_فيلدس_FIELD_نوميريك` | `business_rules.fields.FIELD_NUMERIC` | ثابت |
| `بوسينيس_روليس_وبيراتورس_FIELD_NO_INPUT` | `business_rules.operators.FIELD_NO_INPUT` | ثابت |
| `بوسينيس_روليس_وبيراتورس_FIELD_TEXT` | `business_rules.operators.FIELD_TEXT` | ثابت |
| `بوسينيس_روليس_وبيراتورس_FIELD_سيليكت` | `business_rules.operators.FIELD_SELECT` | ثابت |
| `بوسينيس_روليس_وبيراتورس_FIELD_سيليكت_مولتيبل` | `business_rules.operators.FIELD_SELECT_MULTIPLE` | ثابت |
| `بوسينيس_روليس_وبيراتورس_FIELD_نوميريك` | `business_rules.operators.FIELD_NUMERIC` | ثابت |
| `بوسينيس_روليس_ينجين_FIELD_NO_INPUT` | `business_rules.engine.FIELD_NO_INPUT` | ثابت |
