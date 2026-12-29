Last updated: 2026-12-06

# مكتبة airspeed للغة APL

مكتبة airspeed للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `airspeed`.

## التثبيت

```
عمار مكتبة تحميل airspeed
```

أو من داخل مشروعك:

```apl
استورد airspeed
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `airspeed`، فلازم تكون متسطبة:

```
pip install airspeed
```

## الكلمات اللي بتضيفها

**144 عنصراً عربياً** (الدوال: 144، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `يرسبيد_إيقاف_ديريكتيف` | `airspeed.StopDirective` | دالة |
| `يرسبيد_إيقاف_ديريكتيف_بارس` | `airspeed.StopDirective.parse` | دالة |
| `يرسبيد_إيقاف_ديريكتيف_يفالوات_راو` | `airspeed.StopDirective.evaluate_raw` | دالة |
| `يرسبيد_ابي_يرسبيد` | `airspeed.api.Airspeed` | دالة |
| `يرسبيد_اري_ضبط` | `airspeed.array_set` | دالة |
| `يرسبيد_اري_فهرس` | `airspeed.ArrayIndex` | دالة |
| `يرسبيد_اري_فهرس_بارس` | `airspeed.ArrayIndex.parse` | دالة |
| `يرسبيد_اري_فهرس_كالكولات` | `airspeed.ArrayIndex.calculate` | دالة |
| `يرسبيد_اري_ليتيرال` | `airspeed.ArrayLiteral` | دالة |
| `يرسبيد_اري_ليتيرال_بارس` | `airspeed.ArrayLiteral.parse` | دالة |
| `يرسبيد_اسم_ور_استدعاء` | `airspeed.NameOrCall` | دالة |
| `يرسبيد_اسم_ور_استدعاء_بارس` | `airspeed.NameOrCall.parse` | دالة |
| `يرسبيد_اسم_ور_استدعاء_كالكولات` | `airspeed.NameOrCall.calculate` | دالة |
| `يرسبيد_التيرنات_قيمة` | `airspeed.AlternateValue` | دالة |
| `يرسبيد_التيرنات_قيمة_بارس` | `airspeed.AlternateValue.parse` | دالة |
| `يرسبيد_باراميتير_قائمة` | `airspeed.ParameterList` | دالة |
| `يرسبيد_باراميتير_قائمة_بارس` | `airspeed.ParameterList.parse` | دالة |
| `يرسبيد_باراميتير_قائمة_كالكولات` | `airspeed.ParameterList.calculate` | دالة |
| `يرسبيد_بارس_ديريكتيف` | `airspeed.ParseDirective` | دالة |
| `يرسبيد_بارس_ديريكتيف_بارس` | `airspeed.ParseDirective.parse` | دالة |
| `يرسبيد_بارس_ديريكتيف_يفالوات_راو` | `airspeed.ParseDirective.evaluate_raw` | دالة |
| `يرسبيد_بارينثيسيزيد_يكسبريسيون` | `airspeed.ParenthesizedExpression` | دالة |
| `يرسبيد_بارينثيسيزيد_يكسبريسيون_بارس` | `airspeed.ParenthesizedExpression.parse` | دالة |
| `يرسبيد_بلوك` | `airspeed.Block` | دالة |
| `يرسبيد_بلوك_بارس` | `airspeed.Block.parse` | دالة |
| `يرسبيد_بلوك_يفالوات_راو` | `airspeed.Block.evaluate_raw` | دالة |
| `يرسبيد_بولين_ليتيرال` | `airspeed.BooleanLiteral` | دالة |
| `يرسبيد_بولين_ليتيرال_بارس` | `airspeed.BooleanLiteral.parse` | دالة |
| `يرسبيد_بولين_ليتيرال_كالكولات` | `airspeed.BooleanLiteral.calculate` | دالة |
| `يرسبيد_بيناري_وبيراتور` | `airspeed.BinaryOperator` | دالة |
| `يرسبيد_بيناري_وبيراتور_بارس` | `airspeed.BinaryOperator.parse` | دالة |
| `يرسبيد_بيناري_وبيراتور_جريتير_بريسيدينك_ثان` | `airspeed.BinaryOperator.greater_precedence_than` | دالة |
| `يرسبيد_تضمين_ديريكتيف` | `airspeed.IncludeDirective` | دالة |
| `يرسبيد_تضمين_ديريكتيف_بارس` | `airspeed.IncludeDirective.parse` | دالة |
| `يرسبيد_تضمين_ديريكتيف_يفالوات_راو` | `airspeed.IncludeDirective.evaluate_raw` | دالة |
| `يرسبيد_تيمبلات` | `airspeed.Template` | دالة |
| `يرسبيد_تيمبلات_بودي` | `airspeed.TemplateBody` | دالة |
| `يرسبيد_تيمبلات_بودي_بارس` | `airspeed.TemplateBody.parse` | دالة |
| `يرسبيد_تيمبلات_بودي_يفالوات_راو` | `airspeed.TemplateBody.evaluate_raw` | دالة |
| `يرسبيد_تيمبلات_خطأ` | `airspeed.TemplateError` | دالة |
| `يرسبيد_تيمبلات_سينتاكس_خطأ` | `airspeed.TemplateSyntaxError` | دالة |
| `يرسبيد_تيمبلات_سينتاكس_خطأ_جلب_بوسيتيون_سترينجس` | `airspeed.TemplateSyntaxError.get_position_strings` | دالة |
| `يرسبيد_تيمبلات_سينتاكس_خطأ_يليمينت_اسم` | `airspeed.TemplateSyntaxError.element_name` | دالة |
| `يرسبيد_تيمبلات_ميرج` | `airspeed.Template.merge` | دالة |
| `يرسبيد_تيمبلات_ميرج_إلى` | `airspeed.Template.merge_to` | دالة |
| `يرسبيد_تيمبلات_يكسيكوتيون_خطأ` | `airspeed.TemplateExecutionError` | دالة |
| `يرسبيد_تيمبلات_ينسور_كومبيليد` | `airspeed.Template.ensure_compiled` | دالة |
| `يرسبيد_ديفين_ديفينيتيون` | `airspeed.DefineDefinition` | دالة |
| `يرسبيد_ديفين_ديفينيتيون_يفالوات_راو` | `airspeed.DefineDefinition.evaluate_raw` | دالة |
| `يرسبيد_ديكتيوناري_ليتيرال` | `airspeed.DictionaryLiteral` | دالة |
| `يرسبيد_ديكتيوناري_ليتيرال_بارس` | `airspeed.DictionaryLiteral.parse` | دالة |
| `يرسبيد_ديكتيوناري_ليتيرال_كالكولات` | `airspeed.DictionaryLiteral.calculate` | دالة |
| `يرسبيد_ستوبابل_تدفق` | `airspeed.StoppableStream` | دالة |
| `يرسبيد_ستوبابل_تدفق_اكتب` | `airspeed.StoppableStream.write` | دالة |
| `يرسبيد_سوب_يكسبريسيون` | `airspeed.SubExpression` | دالة |
| `يرسبيد_سوب_يكسبريسيون_بارس` | `airspeed.SubExpression.parse` | دالة |
| `يرسبيد_سوب_يكسبريسيون_كالكولات` | `airspeed.SubExpression.calculate` | دالة |
| `يرسبيد_شرط` | `airspeed.Condition` | دالة |
| `يرسبيد_شرط_بارس` | `airspeed.Condition.parse` | دالة |
| `يرسبيد_ضبط_ديريكتيف` | `airspeed.SetDirective` | دالة |
| `يرسبيد_ضبط_ديريكتيف_بارس` | `airspeed.SetDirective.parse` | دالة |
| `يرسبيد_ضبط_ديريكتيف_يفالوات_راو` | `airspeed.SetDirective.evaluate_raw` | دالة |
| `يرسبيد_فاريابل_يكسبريسيون` | `airspeed.VariableExpression` | دالة |
| `يرسبيد_فاريابل_يكسبريسيون_بارس` | `airspeed.VariableExpression.parse` | دالة |
| `يرسبيد_فاريابل_يكسبريسيون_كالكولات` | `airspeed.VariableExpression.calculate` | دالة |
| `يرسبيد_فالثراوغ_هاش_نص` | `airspeed.FallthroughHashText` | دالة |
| `يرسبيد_فالثراوغ_هاش_نص_بارس` | `airspeed.FallthroughHashText.parse` | دالة |
| `يرسبيد_فالثراوغ_هاش_نص_يفالوات_راو` | `airspeed.FallthroughHashText.evaluate_raw` | دالة |
| `يرسبيد_فلوتينج_بوينت_ليتيرال` | `airspeed.FloatingPointLiteral` | دالة |
| `يرسبيد_فلوتينج_بوينت_ليتيرال_بارس` | `airspeed.FloatingPointLiteral.parse` | دالة |
| `يرسبيد_فلوتينج_بوينت_ليتيرال_كالكولات` | `airspeed.FloatingPointLiteral.calculate` | دالة |
| `يرسبيد_فورمال_ريفيرينك` | `airspeed.FormalReference` | دالة |
| `يرسبيد_فورمال_ريفيرينك_بارس` | `airspeed.FormalReference.parse` | دالة |
| `يرسبيد_فورمال_ريفيرينك_يفالوات_راو` | `airspeed.FormalReference.evaluate_raw` | دالة |
| `يرسبيد_فوريتش_ديريكتيف` | `airspeed.ForeachDirective` | دالة |
| `يرسبيد_فوريتش_ديريكتيف_بارس` | `airspeed.ForeachDirective.parse` | دالة |
| `يرسبيد_فوريتش_ديريكتيف_يفالوات_راو` | `airspeed.ForeachDirective.evaluate_raw` | دالة |
| `يرسبيد_قاموس_إلى_نص` | `airspeed.dict_to_string` | دالة |
| `يرسبيد_قيمة` | `airspeed.Value` | دالة |
| `يرسبيد_قيمة_بارس` | `airspeed.Value.parse` | دالة |
| `يرسبيد_قيمة_قائمة` | `airspeed.ValueList` | دالة |
| `يرسبيد_قيمة_قائمة_بارس` | `airspeed.ValueList.parse` | دالة |
| `يرسبيد_قيمة_قائمة_كالكولات` | `airspeed.ValueList.calculate` | دالة |
| `يرسبيد_قيمة_كالكولات` | `airspeed.Value.calculate` | دالة |
| `يرسبيد_كاتشينج_ملف_لودير` | `airspeed.CachingFileLoader` | دالة |
| `يرسبيد_كاتشينج_ملف_لودير_حمّل_تيمبلات` | `airspeed.CachingFileLoader.load_template` | دالة |
| `يرسبيد_كاتشينج_ملف_لودير_حمّل_نص` | `airspeed.CachingFileLoader.load_text` | دالة |
| `يرسبيد_كاتشينج_ملف_لودير_فيلينام_من` | `airspeed.CachingFileLoader.filename_of` | دالة |
| `يرسبيد_كومينت` | `airspeed.Comment` | دالة |
| `يرسبيد_كومينت_بارس` | `airspeed.Comment.parse` | دالة |
| `يرسبيد_لوكال_ناميسباك` | `airspeed.LocalNamespace` | دالة |
| `يرسبيد_لوكال_ناميسباك_توب` | `airspeed.LocalNamespace.top` | دالة |
| `يرسبيد_لوكال_ناميسباك_جد_اوتيرموست` | `airspeed.LocalNamespace.find_outermost` | دالة |
| `يرسبيد_لوكال_ناميسباك_ضبط_ينهيريتيد` | `airspeed.LocalNamespace.set_inherited` | دالة |
| `يرسبيد_ماكرو_استدعاء` | `airspeed.MacroCall` | دالة |
| `يرسبيد_ماكرو_استدعاء_بارس` | `airspeed.MacroCall.parse` | دالة |
| `يرسبيد_ماكرو_استدعاء_يفالوات_راو` | `airspeed.MacroCall.evaluate_raw` | دالة |
| `يرسبيد_ماكرو_ديفينيتيون` | `airspeed.MacroDefinition` | دالة |
| `يرسبيد_ماكرو_ديفينيتيون_يفالوات_راو` | `airspeed.MacroDefinition.evaluate_raw` | دالة |
| `يرسبيد_مدى` | `airspeed.Range` | دالة |
| `يرسبيد_مدى_بارس` | `airspeed.Range.parse` | دالة |
| `يرسبيد_مدى_كالكولات` | `airspeed.Range.calculate` | دالة |
| `يرسبيد_نص` | `airspeed.Text` | دالة |
| `يرسبيد_نص_بارس` | `airspeed.Text.parse` | دالة |
| `يرسبيد_نص_ليتيرال` | `airspeed.StringLiteral` | دالة |
| `يرسبيد_نص_ليتيرال_بارس` | `airspeed.StringLiteral.parse` | دالة |
| `يرسبيد_نص_ليتيرال_كالكولات` | `airspeed.StringLiteral.calculate` | دالة |
| `يرسبيد_نص_يفالوات_راو` | `airspeed.Text.evaluate_raw` | دالة |
| `يرسبيد_نهاية` | `airspeed.End` | دالة |
| `يرسبيد_نهاية_بارس` | `airspeed.End.parse` | دالة |
| `يرسبيد_نو_طابق` | `airspeed.NoMatch` | دالة |
| `يرسبيد_نول` | `airspeed.Null` | دالة |
| `يرسبيد_نول_لودير` | `airspeed.NullLoader` | دالة |
| `يرسبيد_نول_لودير_حمّل_تيمبلات` | `airspeed.NullLoader.load_template` | دالة |
| `يرسبيد_نول_لودير_حمّل_نص` | `airspeed.NullLoader.load_text` | دالة |
| `يرسبيد_نول_ليتيرال` | `airspeed.NullLiteral` | دالة |
| `يرسبيد_نول_ليتيرال_بارس` | `airspeed.NullLiteral.parse` | دالة |
| `يرسبيد_نول_ليتيرال_كالكولات` | `airspeed.NullLiteral.calculate` | دالة |
| `يرسبيد_نول_يفالوات` | `airspeed.Null.evaluate` | دالة |
| `يرسبيد_وسير_ديفينيد_ديريكتيف` | `airspeed.UserDefinedDirective` | دالة |
| `يرسبيد_وسير_ديفينيد_ديريكتيف_بارس` | `airspeed.UserDefinedDirective.parse` | دالة |
| `يرسبيد_وسير_ديفينيد_ديريكتيف_يفالوات_راو` | `airspeed.UserDefinedDirective.evaluate_raw` | دالة |
| `يرسبيد_وناري_وبيراتور_قيمة` | `airspeed.UnaryOperatorValue` | دالة |
| `يرسبيد_وناري_وبيراتور_قيمة_بارس` | `airspeed.UnaryOperatorValue.parse` | دالة |
| `يرسبيد_وناري_وبيراتور_قيمة_كالكولات` | `airspeed.UnaryOperatorValue.calculate` | دالة |
| `يرسبيد_يف_ديريكتيف` | `airspeed.IfDirective` | دالة |
| `يرسبيد_يف_ديريكتيف_بارس` | `airspeed.IfDirective.parse` | دالة |
| `يرسبيد_يف_ديريكتيف_يفالوات_راو` | `airspeed.IfDirective.evaluate_raw` | دالة |
| `يرسبيد_يفالوات_ديريكتيف` | `airspeed.EvaluateDirective` | دالة |
| `يرسبيد_يفالوات_ديريكتيف_بارس` | `airspeed.EvaluateDirective.parse` | دالة |
| `يرسبيد_يفالوات_ديريكتيف_يفالوات_راو` | `airspeed.EvaluateDirective.evaluate_raw` | دالة |
| `يرسبيد_يكسبريسيون` | `airspeed.Expression` | دالة |
| `يرسبيد_يكسبريسيون_بارس` | `airspeed.Expression.parse` | دالة |
| `يرسبيد_يكسبريسيون_كالكولات` | `airspeed.Expression.calculate` | دالة |
| `يرسبيد_يلس_بلوك` | `airspeed.ElseBlock` | دالة |
| `يرسبيد_يلس_بلوك_بارس` | `airspeed.ElseBlock.parse` | دالة |
| `يرسبيد_يلسيف_بلوك` | `airspeed.ElseifBlock` | دالة |
| `يرسبيد_يلسيف_بلوك_بارس` | `airspeed.ElseifBlock.parse` | دالة |
| `يرسبيد_ينتيجير_ليتيرال` | `airspeed.IntegerLiteral` | دالة |
| `يرسبيد_ينتيجير_ليتيرال_بارس` | `airspeed.IntegerLiteral.parse` | دالة |
| `يرسبيد_ينتيجير_ليتيرال_كالكولات` | `airspeed.IntegerLiteral.calculate` | دالة |
| `يرسبيد_ينتيربولاتيد_نص_ليتيرال` | `airspeed.InterpolatedStringLiteral` | دالة |
| `يرسبيد_ينتيربولاتيد_نص_ليتيرال_بارس` | `airspeed.InterpolatedStringLiteral.parse` | دالة |
| `يرسبيد_ينتيربولاتيد_نص_ليتيرال_كالكولات` | `airspeed.InterpolatedStringLiteral.calculate` | دالة |
