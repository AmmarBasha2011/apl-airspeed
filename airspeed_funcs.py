"""مولّد تلقائياً — مكتبة airspeed لـ APL.

مكتبة airspeed للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية airspeed، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AIRSPEED_FUNCS = {
    "يرسبيد_إيقاف_ديريكتيف": "airspeed.StopDirective",
    "يرسبيد_إيقاف_ديريكتيف_بارس": "airspeed.StopDirective.parse",
    "يرسبيد_إيقاف_ديريكتيف_يفالوات_راو": "airspeed.StopDirective.evaluate_raw",
    "يرسبيد_ابي_يرسبيد": "airspeed.api.Airspeed",
    "يرسبيد_اري_ضبط": "airspeed.array_set",
    "يرسبيد_اري_فهرس": "airspeed.ArrayIndex",
    "يرسبيد_اري_فهرس_بارس": "airspeed.ArrayIndex.parse",
    "يرسبيد_اري_فهرس_كالكولات": "airspeed.ArrayIndex.calculate",
    "يرسبيد_اري_ليتيرال": "airspeed.ArrayLiteral",
    "يرسبيد_اري_ليتيرال_بارس": "airspeed.ArrayLiteral.parse",
    "يرسبيد_اسم_ور_استدعاء": "airspeed.NameOrCall",
    "يرسبيد_اسم_ور_استدعاء_بارس": "airspeed.NameOrCall.parse",
    "يرسبيد_اسم_ور_استدعاء_كالكولات": "airspeed.NameOrCall.calculate",
    "يرسبيد_التيرنات_قيمة": "airspeed.AlternateValue",
    "يرسبيد_التيرنات_قيمة_بارس": "airspeed.AlternateValue.parse",
    "يرسبيد_باراميتير_قائمة": "airspeed.ParameterList",
    "يرسبيد_باراميتير_قائمة_بارس": "airspeed.ParameterList.parse",
    "يرسبيد_باراميتير_قائمة_كالكولات": "airspeed.ParameterList.calculate",
    "يرسبيد_بارس_ديريكتيف": "airspeed.ParseDirective",
    "يرسبيد_بارس_ديريكتيف_بارس": "airspeed.ParseDirective.parse",
    "يرسبيد_بارس_ديريكتيف_يفالوات_راو": "airspeed.ParseDirective.evaluate_raw",
    "يرسبيد_بارينثيسيزيد_يكسبريسيون": "airspeed.ParenthesizedExpression",
    "يرسبيد_بارينثيسيزيد_يكسبريسيون_بارس": "airspeed.ParenthesizedExpression.parse",
    "يرسبيد_بلوك": "airspeed.Block",
    "يرسبيد_بلوك_بارس": "airspeed.Block.parse",
    "يرسبيد_بلوك_يفالوات_راو": "airspeed.Block.evaluate_raw",
    "يرسبيد_بولين_ليتيرال": "airspeed.BooleanLiteral",
    "يرسبيد_بولين_ليتيرال_بارس": "airspeed.BooleanLiteral.parse",
    "يرسبيد_بولين_ليتيرال_كالكولات": "airspeed.BooleanLiteral.calculate",
    "يرسبيد_بيناري_وبيراتور": "airspeed.BinaryOperator",
    "يرسبيد_بيناري_وبيراتور_بارس": "airspeed.BinaryOperator.parse",
    "يرسبيد_بيناري_وبيراتور_جريتير_بريسيدينك_ثان": "airspeed.BinaryOperator.greater_precedence_than",
    "يرسبيد_تضمين_ديريكتيف": "airspeed.IncludeDirective",
    "يرسبيد_تضمين_ديريكتيف_بارس": "airspeed.IncludeDirective.parse",
    "يرسبيد_تضمين_ديريكتيف_يفالوات_راو": "airspeed.IncludeDirective.evaluate_raw",
    "يرسبيد_تيمبلات": "airspeed.Template",
    "يرسبيد_تيمبلات_بودي": "airspeed.TemplateBody",
    "يرسبيد_تيمبلات_بودي_بارس": "airspeed.TemplateBody.parse",
    "يرسبيد_تيمبلات_بودي_يفالوات_راو": "airspeed.TemplateBody.evaluate_raw",
    "يرسبيد_تيمبلات_خطأ": "airspeed.TemplateError",
    "يرسبيد_تيمبلات_سينتاكس_خطأ": "airspeed.TemplateSyntaxError",
    "يرسبيد_تيمبلات_سينتاكس_خطأ_جلب_بوسيتيون_سترينجس": "airspeed.TemplateSyntaxError.get_position_strings",
    "يرسبيد_تيمبلات_سينتاكس_خطأ_يليمينت_اسم": "airspeed.TemplateSyntaxError.element_name",
    "يرسبيد_تيمبلات_ميرج": "airspeed.Template.merge",
    "يرسبيد_تيمبلات_ميرج_إلى": "airspeed.Template.merge_to",
    "يرسبيد_تيمبلات_يكسيكوتيون_خطأ": "airspeed.TemplateExecutionError",
    "يرسبيد_تيمبلات_ينسور_كومبيليد": "airspeed.Template.ensure_compiled",
    "يرسبيد_ديفين_ديفينيتيون": "airspeed.DefineDefinition",
    "يرسبيد_ديفين_ديفينيتيون_يفالوات_راو": "airspeed.DefineDefinition.evaluate_raw",
    "يرسبيد_ديكتيوناري_ليتيرال": "airspeed.DictionaryLiteral",
    "يرسبيد_ديكتيوناري_ليتيرال_بارس": "airspeed.DictionaryLiteral.parse",
    "يرسبيد_ديكتيوناري_ليتيرال_كالكولات": "airspeed.DictionaryLiteral.calculate",
    "يرسبيد_ستوبابل_تدفق": "airspeed.StoppableStream",
    "يرسبيد_ستوبابل_تدفق_اكتب": "airspeed.StoppableStream.write",
    "يرسبيد_سوب_يكسبريسيون": "airspeed.SubExpression",
    "يرسبيد_سوب_يكسبريسيون_بارس": "airspeed.SubExpression.parse",
    "يرسبيد_سوب_يكسبريسيون_كالكولات": "airspeed.SubExpression.calculate",
    "يرسبيد_شرط": "airspeed.Condition",
    "يرسبيد_شرط_بارس": "airspeed.Condition.parse",
    "يرسبيد_ضبط_ديريكتيف": "airspeed.SetDirective",
    "يرسبيد_ضبط_ديريكتيف_بارس": "airspeed.SetDirective.parse",
    "يرسبيد_ضبط_ديريكتيف_يفالوات_راو": "airspeed.SetDirective.evaluate_raw",
    "يرسبيد_فاريابل_يكسبريسيون": "airspeed.VariableExpression",
    "يرسبيد_فاريابل_يكسبريسيون_بارس": "airspeed.VariableExpression.parse",
    "يرسبيد_فاريابل_يكسبريسيون_كالكولات": "airspeed.VariableExpression.calculate",
    "يرسبيد_فالثراوغ_هاش_نص": "airspeed.FallthroughHashText",
    "يرسبيد_فالثراوغ_هاش_نص_بارس": "airspeed.FallthroughHashText.parse",
    "يرسبيد_فالثراوغ_هاش_نص_يفالوات_راو": "airspeed.FallthroughHashText.evaluate_raw",
    "يرسبيد_فلوتينج_بوينت_ليتيرال": "airspeed.FloatingPointLiteral",
    "يرسبيد_فلوتينج_بوينت_ليتيرال_بارس": "airspeed.FloatingPointLiteral.parse",
    "يرسبيد_فلوتينج_بوينت_ليتيرال_كالكولات": "airspeed.FloatingPointLiteral.calculate",
    "يرسبيد_فورمال_ريفيرينك": "airspeed.FormalReference",
    "يرسبيد_فورمال_ريفيرينك_بارس": "airspeed.FormalReference.parse",
    "يرسبيد_فورمال_ريفيرينك_يفالوات_راو": "airspeed.FormalReference.evaluate_raw",
    "يرسبيد_فوريتش_ديريكتيف": "airspeed.ForeachDirective",
    "يرسبيد_فوريتش_ديريكتيف_بارس": "airspeed.ForeachDirective.parse",
    "يرسبيد_فوريتش_ديريكتيف_يفالوات_راو": "airspeed.ForeachDirective.evaluate_raw",
    "يرسبيد_قاموس_إلى_نص": "airspeed.dict_to_string",
    "يرسبيد_قيمة": "airspeed.Value",
    "يرسبيد_قيمة_بارس": "airspeed.Value.parse",
    "يرسبيد_قيمة_قائمة": "airspeed.ValueList",
    "يرسبيد_قيمة_قائمة_بارس": "airspeed.ValueList.parse",
    "يرسبيد_قيمة_قائمة_كالكولات": "airspeed.ValueList.calculate",
    "يرسبيد_قيمة_كالكولات": "airspeed.Value.calculate",
    "يرسبيد_كاتشينج_ملف_لودير": "airspeed.CachingFileLoader",
    "يرسبيد_كاتشينج_ملف_لودير_حمّل_تيمبلات": "airspeed.CachingFileLoader.load_template",
    "يرسبيد_كاتشينج_ملف_لودير_حمّل_نص": "airspeed.CachingFileLoader.load_text",
    "يرسبيد_كاتشينج_ملف_لودير_فيلينام_من": "airspeed.CachingFileLoader.filename_of",
    "يرسبيد_كومينت": "airspeed.Comment",
    "يرسبيد_كومينت_بارس": "airspeed.Comment.parse",
    "يرسبيد_لوكال_ناميسباك": "airspeed.LocalNamespace",
    "يرسبيد_لوكال_ناميسباك_توب": "airspeed.LocalNamespace.top",
    "يرسبيد_لوكال_ناميسباك_جد_اوتيرموست": "airspeed.LocalNamespace.find_outermost",
    "يرسبيد_لوكال_ناميسباك_ضبط_ينهيريتيد": "airspeed.LocalNamespace.set_inherited",
    "يرسبيد_ماكرو_استدعاء": "airspeed.MacroCall",
    "يرسبيد_ماكرو_استدعاء_بارس": "airspeed.MacroCall.parse",
    "يرسبيد_ماكرو_استدعاء_يفالوات_راو": "airspeed.MacroCall.evaluate_raw",
    "يرسبيد_ماكرو_ديفينيتيون": "airspeed.MacroDefinition",
    "يرسبيد_ماكرو_ديفينيتيون_يفالوات_راو": "airspeed.MacroDefinition.evaluate_raw",
    "يرسبيد_مدى": "airspeed.Range",
    "يرسبيد_مدى_بارس": "airspeed.Range.parse",
    "يرسبيد_مدى_كالكولات": "airspeed.Range.calculate",
    "يرسبيد_نص": "airspeed.Text",
    "يرسبيد_نص_بارس": "airspeed.Text.parse",
    "يرسبيد_نص_ليتيرال": "airspeed.StringLiteral",
    "يرسبيد_نص_ليتيرال_بارس": "airspeed.StringLiteral.parse",
    "يرسبيد_نص_ليتيرال_كالكولات": "airspeed.StringLiteral.calculate",
    "يرسبيد_نص_يفالوات_راو": "airspeed.Text.evaluate_raw",
    "يرسبيد_نهاية": "airspeed.End",
    "يرسبيد_نهاية_بارس": "airspeed.End.parse",
    "يرسبيد_نو_طابق": "airspeed.NoMatch",
    "يرسبيد_نول": "airspeed.Null",
    "يرسبيد_نول_لودير": "airspeed.NullLoader",
    "يرسبيد_نول_لودير_حمّل_تيمبلات": "airspeed.NullLoader.load_template",
    "يرسبيد_نول_لودير_حمّل_نص": "airspeed.NullLoader.load_text",
    "يرسبيد_نول_ليتيرال": "airspeed.NullLiteral",
    "يرسبيد_نول_ليتيرال_بارس": "airspeed.NullLiteral.parse",
    "يرسبيد_نول_ليتيرال_كالكولات": "airspeed.NullLiteral.calculate",
    "يرسبيد_نول_يفالوات": "airspeed.Null.evaluate",
    "يرسبيد_وسير_ديفينيد_ديريكتيف": "airspeed.UserDefinedDirective",
    "يرسبيد_وسير_ديفينيد_ديريكتيف_بارس": "airspeed.UserDefinedDirective.parse",
    "يرسبيد_وسير_ديفينيد_ديريكتيف_يفالوات_راو": "airspeed.UserDefinedDirective.evaluate_raw",
    "يرسبيد_وناري_وبيراتور_قيمة": "airspeed.UnaryOperatorValue",
    "يرسبيد_وناري_وبيراتور_قيمة_بارس": "airspeed.UnaryOperatorValue.parse",
    "يرسبيد_وناري_وبيراتور_قيمة_كالكولات": "airspeed.UnaryOperatorValue.calculate",
    "يرسبيد_يف_ديريكتيف": "airspeed.IfDirective",
    "يرسبيد_يف_ديريكتيف_بارس": "airspeed.IfDirective.parse",
    "يرسبيد_يف_ديريكتيف_يفالوات_راو": "airspeed.IfDirective.evaluate_raw",
    "يرسبيد_يفالوات_ديريكتيف": "airspeed.EvaluateDirective",
    "يرسبيد_يفالوات_ديريكتيف_بارس": "airspeed.EvaluateDirective.parse",
    "يرسبيد_يفالوات_ديريكتيف_يفالوات_راو": "airspeed.EvaluateDirective.evaluate_raw",
    "يرسبيد_يكسبريسيون": "airspeed.Expression",
    "يرسبيد_يكسبريسيون_بارس": "airspeed.Expression.parse",
    "يرسبيد_يكسبريسيون_كالكولات": "airspeed.Expression.calculate",
    "يرسبيد_يلس_بلوك": "airspeed.ElseBlock",
    "يرسبيد_يلس_بلوك_بارس": "airspeed.ElseBlock.parse",
    "يرسبيد_يلسيف_بلوك": "airspeed.ElseifBlock",
    "يرسبيد_يلسيف_بلوك_بارس": "airspeed.ElseifBlock.parse",
    "يرسبيد_ينتيجير_ليتيرال": "airspeed.IntegerLiteral",
    "يرسبيد_ينتيجير_ليتيرال_بارس": "airspeed.IntegerLiteral.parse",
    "يرسبيد_ينتيجير_ليتيرال_كالكولات": "airspeed.IntegerLiteral.calculate",
    "يرسبيد_ينتيربولاتيد_نص_ليتيرال": "airspeed.InterpolatedStringLiteral",
    "يرسبيد_ينتيربولاتيد_نص_ليتيرال_بارس": "airspeed.InterpolatedStringLiteral.parse",
    "يرسبيد_ينتيربولاتيد_نص_ليتيرال_كالكولات": "airspeed.InterpolatedStringLiteral.calculate",
}

AIRSPEED_CONSTS = {
}

IMPORT_MODULES = ['airspeed', 'airspeed.api']
IMPORT_CHECK = r"(?<![\w.])(?:airspeed)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AIRSPEED_HELP = [
    "# airspeed - مكتبة airspeed للغة APL",
]

_AIRSPEED_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _airspeed_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AIRSPEED_CONSTS:
        return AIRSPEED_CONSTS[word]
    if word in AIRSPEED_FUNCS:
        return AIRSPEED_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AIRSPEED_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AIRSPEED_TOKEN.sub(_airspeed_replace, text)
