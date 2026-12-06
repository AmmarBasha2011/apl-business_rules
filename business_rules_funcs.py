"""مولّد تلقائياً — مكتبة business_rules لـ APL.

مكتبة business_rules للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية business_rules، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BUSINESS_RULES_FUNCS = {
    "بوسينيس_روليس_اكتيونس_أساس_اكتيونس": "business_rules.actions.BaseActions",
    "بوسينيس_روليس_اكتيونس_أساس_اكتيونس_جلب_كل_اكتيونس": "business_rules.actions.BaseActions.get_all_actions",
    "بوسينيس_روليس_اكتيونس_رول_اكتيون": "business_rules.actions.rule_action",
    "بوسينيس_روليس_فاريابليس_أساس_فاريابليس": "business_rules.variables.BaseVariables",
    "بوسينيس_روليس_فاريابليس_أساس_فاريابليس_جلب_كل_فاريابليس": "business_rules.variables.BaseVariables.get_all_variables",
    "بوسينيس_روليس_فاريابليس_بولين_رول_فاريابل": "business_rules.variables.boolean_rule_variable",
    "بوسينيس_روليس_فاريابليس_رول_فاريابل": "business_rules.variables.rule_variable",
    "بوسينيس_روليس_فاريابليس_سيليكت_رول_فاريابل": "business_rules.variables.select_rule_variable",
    "بوسينيس_روليس_فاريابليس_سيليكت_مولتيبل_رول_فاريابل": "business_rules.variables.select_multiple_rule_variable",
    "بوسينيس_روليس_فاريابليس_نص_رول_فاريابل": "business_rules.variables.string_rule_variable",
    "بوسينيس_روليس_فاريابليس_نوميريك_رول_فاريابل": "business_rules.variables.numeric_rule_variable",
    "بوسينيس_روليس_وبيراتورس_أساس_نوع": "business_rules.operators.BaseType",
    "بوسينيس_روليس_وبيراتورس_أساس_نوع_جلب_كل_وبيراتورس": "business_rules.operators.BaseType.get_all_operators",
    "بوسينيس_روليس_وبيراتورس_بولين_نوع": "business_rules.operators.BooleanType",
    "بوسينيس_روليس_وبيراتورس_بولين_نوع_هل_خطأ": "business_rules.operators.BooleanType.is_false",
    "بوسينيس_روليس_وبيراتورس_بولين_نوع_هل_صحيح": "business_rules.operators.BooleanType.is_true",
    "بوسينيس_روليس_وبيراتورس_سيليكت_مولتيبل_نوع": "business_rules.operators.SelectMultipleType",
    "بوسينيس_روليس_وبيراتورس_سيليكت_مولتيبل_نوع_شاريس_بالضبط_واحد_يليمينت_ويث": "business_rules.operators.SelectMultipleType.shares_exactly_one_element_with",
    "بوسينيس_روليس_وبيراتورس_سيليكت_مولتيبل_نوع_شاريس_عند_ليست_واحد_يليمينت_ويث": "business_rules.operators.SelectMultipleType.shares_at_least_one_element_with",
    "بوسينيس_روليس_وبيراتورس_سيليكت_مولتيبل_نوع_شاريس_نو_يليمينتس_ويث": "business_rules.operators.SelectMultipleType.shares_no_elements_with",
    "بوسينيس_روليس_وبيراتورس_سيليكت_مولتيبل_نوع_هل_كونتينيد_حسب": "business_rules.operators.SelectMultipleType.is_contained_by",
    "بوسينيس_روليس_وبيراتورس_سيليكت_مولتيبل_نوع_يحتوي_كل": "business_rules.operators.SelectMultipleType.contains_all",
    "بوسينيس_روليس_وبيراتورس_سيليكت_نوع": "business_rules.operators.SelectType",
    "بوسينيس_روليس_وبيراتورس_سيليكت_نوع_دويس_نوت_يحتوي": "business_rules.operators.SelectType.does_not_contain",
    "بوسينيس_روليس_وبيراتورس_سيليكت_نوع_يحتوي": "business_rules.operators.SelectType.contains",
    "بوسينيس_روليس_وبيراتورس_نص_نوع": "business_rules.operators.StringType",
    "بوسينيس_روليس_وبيراتورس_نص_نوع_ستارتس_ويث": "business_rules.operators.StringType.starts_with",
    "بوسينيس_روليس_وبيراتورس_نص_نوع_مطابقات_ريجيكس": "business_rules.operators.StringType.matches_regex",
    "بوسينيس_روليس_وبيراتورس_نص_نوع_نهاية_ويث": "business_rules.operators.StringType.ends_with",
    "بوسينيس_روليس_وبيراتورس_نص_نوع_نون_يمبتي": "business_rules.operators.StringType.non_empty",
    "بوسينيس_روليس_وبيراتورس_نص_نوع_يحتوي": "business_rules.operators.StringType.contains",
    "بوسينيس_روليس_وبيراتورس_نص_نوع_يكوال_إلى": "business_rules.operators.StringType.equal_to",
    "بوسينيس_روليس_وبيراتورس_نص_نوع_يكوال_إلى_كاس_ينسينسيتيف": "business_rules.operators.StringType.equal_to_case_insensitive",
    "بوسينيس_روليس_وبيراتورس_نوع_وبيراتور": "business_rules.operators.type_operator",
    "بوسينيس_روليس_وبيراتورس_نوميريك_نوع": "business_rules.operators.NumericType",
    "بوسينيس_روليس_وبيراتورس_نوميريك_نوع_جريتير_ثان": "business_rules.operators.NumericType.greater_than",
    "بوسينيس_روليس_وبيراتورس_نوميريك_نوع_جريتير_ثان_ور_يكوال_إلى": "business_rules.operators.NumericType.greater_than_or_equal_to",
    "بوسينيس_روليس_وبيراتورس_نوميريك_نوع_ليس_ثان": "business_rules.operators.NumericType.less_than",
    "بوسينيس_روليس_وبيراتورس_نوميريك_نوع_ليس_ثان_ور_يكوال_إلى": "business_rules.operators.NumericType.less_than_or_equal_to",
    "بوسينيس_روليس_وبيراتورس_نوميريك_نوع_يكوال_إلى": "business_rules.operators.NumericType.equal_to",
    "بوسينيس_روليس_وبيراتورس_يكسبورت_نوع": "business_rules.operators.export_type",
    "بوسينيس_روليس_وتيلس_عشري_إلى_ديسيمال": "business_rules.utils.float_to_decimal",
    "بوسينيس_روليس_وتيلس_فن_اسم_إلى_بريتي_لابيل": "business_rules.utils.fn_name_to_pretty_label",
    "بوسينيس_روليس_وتيلس_يكسبورت_رول_بيانات": "business_rules.utils.export_rule_data",
    "بوسينيس_روليس_ينجين_تشيك_شرط": "business_rules.engine.check_condition",
    "بوسينيس_روليس_ينجين_تشيك_كونديتيونس_ريكورسيفيلي": "business_rules.engine.check_conditions_recursively",
    "بوسينيس_روليس_ينجين_دو_اكتيونس": "business_rules.engine.do_actions",
    "بوسينيس_روليس_ينجين_شغّل": "business_rules.engine.run",
    "بوسينيس_روليس_ينجين_شغّل_كل": "business_rules.engine.run_all",
}

BUSINESS_RULES_CONSTS = {
    "بوسينيس_روليس_فيلدس_FIELD_NO_INPUT": "business_rules.fields.FIELD_NO_INPUT",
    "بوسينيس_روليس_فيلدس_FIELD_TEXT": "business_rules.fields.FIELD_TEXT",
    "بوسينيس_روليس_فيلدس_FIELD_سيليكت": "business_rules.fields.FIELD_SELECT",
    "بوسينيس_روليس_فيلدس_FIELD_سيليكت_مولتيبل": "business_rules.fields.FIELD_SELECT_MULTIPLE",
    "بوسينيس_روليس_فيلدس_FIELD_نوميريك": "business_rules.fields.FIELD_NUMERIC",
    "بوسينيس_روليس_وبيراتورس_FIELD_NO_INPUT": "business_rules.operators.FIELD_NO_INPUT",
    "بوسينيس_روليس_وبيراتورس_FIELD_TEXT": "business_rules.operators.FIELD_TEXT",
    "بوسينيس_روليس_وبيراتورس_FIELD_سيليكت": "business_rules.operators.FIELD_SELECT",
    "بوسينيس_روليس_وبيراتورس_FIELD_سيليكت_مولتيبل": "business_rules.operators.FIELD_SELECT_MULTIPLE",
    "بوسينيس_روليس_وبيراتورس_FIELD_نوميريك": "business_rules.operators.FIELD_NUMERIC",
    "بوسينيس_روليس_ينجين_FIELD_NO_INPUT": "business_rules.engine.FIELD_NO_INPUT",
}

IMPORT_MODULES = ['business_rules', 'business_rules.actions', 'business_rules.engine', 'business_rules.fields', 'business_rules.operators', 'business_rules.utils', 'business_rules.variables']
IMPORT_CHECK = r"(?<![\w.])(?:business_rules)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BUSINESS_RULES_HELP = [
    "# business_rules - مكتبة business_rules للغة APL",
]

_BUSINESS_RULES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _business_rules_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BUSINESS_RULES_CONSTS:
        return BUSINESS_RULES_CONSTS[word]
    if word in BUSINESS_RULES_FUNCS:
        return BUSINESS_RULES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BUSINESS_RULES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BUSINESS_RULES_TOKEN.sub(_business_rules_replace, text)
