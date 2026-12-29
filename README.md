Last updated: 2026-12-07

# مكتبة cppclean للغة APL

مكتبة cpp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cpp`.

## التثبيت

```
عمار مكتبة تحميل cppclean
```

أو من داخل مشروعك:

```apl
استورد cpp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cpp`، فلازم تكون متسطبة:

```
pip install cppclean
```

## الكلمات اللي بتضيفها

**112 عنصراً عربياً** (الدوال: 95، الثوابت: 17).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كب_است_AST_بويلدير` | `cpp.ast.ASTBuilder` | دالة |
| `كب_است_AST_بويلدير_جلب_اسم` | `cpp.ast.ASTBuilder.get_name` | دالة |
| `كب_است_AST_بويلدير_جلب_سكوب` | `cpp.ast.ASTBuilder.get_scope` | دالة |
| `كب_است_AST_بويلدير_جلب_ميثود` | `cpp.ast.ASTBuilder.get_method` | دالة |
| `كب_است_AST_بويلدير_جينيرات` | `cpp.ast.ASTBuilder.generate` | دالة |
| `كب_است_AST_بويلدير_هاندل_اتحاد` | `cpp.ast.ASTBuilder.handle_union` | دالة |
| `كب_است_AST_بويلدير_هاندل_بروتيكتيد` | `cpp.ast.ASTBuilder.handle_protected` | دالة |
| `كب_است_AST_بويلدير_هاندل_بريفات` | `cpp.ast.ASTBuilder.handle_private` | دالة |
| `كب_است_AST_بويلدير_هاندل_بوبليك` | `cpp.ast.ASTBuilder.handle_public` | دالة |
| `كب_است_AST_بويلدير_هاندل_تيبيديف` | `cpp.ast.ASTBuilder.handle_typedef` | دالة |
| `كب_است_AST_بويلدير_هاندل_تيبينام` | `cpp.ast.ASTBuilder.handle_typename` | دالة |
| `كب_است_AST_بويلدير_هاندل_تيمبلات` | `cpp.ast.ASTBuilder.handle_template` | دالة |
| `كب_است_AST_بويلدير_هاندل_ستروكت` | `cpp.ast.ASTBuilder.handle_struct` | دالة |
| `كب_است_AST_بويلدير_هاندل_فريند` | `cpp.ast.ASTBuilder.handle_friend` | دالة |
| `كب_است_AST_بويلدير_هاندل_فيرتوال` | `cpp.ast.ASTBuilder.handle_virtual` | دالة |
| `كب_است_AST_بويلدير_هاندل_كلاس` | `cpp.ast.ASTBuilder.handle_class` | دالة |
| `كب_است_AST_بويلدير_هاندل_كونست` | `cpp.ast.ASTBuilder.handle_const` | دالة |
| `كب_است_AST_بويلدير_هاندل_ناميسباك` | `cpp.ast.ASTBuilder.handle_namespace` | دالة |
| `كب_است_AST_بويلدير_هاندل_وبيراتور` | `cpp.ast.ASTBuilder.handle_operator` | دالة |
| `كب_است_AST_بويلدير_هاندل_وسينج` | `cpp.ast.ASTBuilder.handle_using` | دالة |
| `كب_است_AST_بويلدير_هاندل_يكسبليسيت` | `cpp.ast.ASTBuilder.handle_explicit` | دالة |
| `كب_است_AST_بويلدير_هاندل_يكستيرن` | `cpp.ast.ASTBuilder.handle_extern` | دالة |
| `كب_است_AST_بويلدير_هاندل_ينلين` | `cpp.ast.ASTBuilder.handle_inline` | دالة |
| `كب_است_AST_بويلدير_هاندل_ينوم` | `cpp.ast.ASTBuilder.handle_enum` | دالة |
| `كب_است_اتحاد` | `cpp.ast.Union` | دالة |
| `كب_است_اسيرت_بارس` | `cpp.ast.assert_parse` | دالة |
| `كب_است_باراميتير` | `cpp.ast.Parameter` | دالة |
| `كب_است_بارس_خطأ` | `cpp.ast.ParseError` | دالة |
| `كب_است_بويلدير_فروم_ساورك` | `cpp.ast.builder_from_source` | دالة |
| `كب_است_تضمين` | `cpp.ast.Include` | دالة |
| `كب_است_تيبيديف` | `cpp.ast.Typedef` | دالة |
| `كب_است_تيبيديف_هل_ديفينيتيون` | `cpp.ast.Typedef.is_definition` | دالة |
| `كب_است_تيبيديف_هل_يكسبورتابل` | `cpp.ast.Typedef.is_exportable` | دالة |
| `كب_است_ديفين` | `cpp.ast.Define` | دالة |
| `كب_است_ديفين_هل_يكسبورتابل` | `cpp.ast.Define.is_exportable` | دالة |
| `كب_است_ستروكت` | `cpp.ast.Struct` | دالة |
| `كب_است_فاريابل_ديكلاراتيون` | `cpp.ast.VariableDeclaration` | دالة |
| `كب_است_فاريابل_ديكلاراتيون_إلى_نص` | `cpp.ast.VariableDeclaration.to_string` | دالة |
| `كب_است_فريند` | `cpp.ast.Friend` | دالة |
| `كب_است_فونكتيون` | `cpp.ast.Function` | دالة |
| `كب_است_فونكتيون_هل_ديفينيتيون` | `cpp.ast.Function.is_definition` | دالة |
| `كب_است_فونكتيون_هل_ديكلاراتيون` | `cpp.ast.Function.is_declaration` | دالة |
| `كب_است_فونكتيون_هل_يكسبورتابل` | `cpp.ast.Function.is_exportable` | دالة |
| `كب_است_كلاس` | `cpp.ast.Class` | دالة |
| `كب_است_كلاس_هل_ديفينيتيون` | `cpp.ast.Class.is_definition` | دالة |
| `كب_است_كلاس_هل_ديكلاراتيون` | `cpp.ast.Class.is_declaration` | دالة |
| `كب_است_كلاس_هل_يكسبورتابل` | `cpp.ast.Class.is_exportable` | دالة |
| `كب_است_ميثود` | `cpp.ast.Method` | دالة |
| `كب_است_نود` | `cpp.ast.Node` | دالة |
| `كب_است_نود_هل_ديفينيتيون` | `cpp.ast.Node.is_definition` | دالة |
| `كب_است_نود_هل_ديكلاراتيون` | `cpp.ast.Node.is_declaration` | دالة |
| `كب_است_نود_هل_يكسبورتابل` | `cpp.ast.Node.is_exportable` | دالة |
| `كب_است_نوع` | `cpp.ast.Type` | دالة |
| `كب_است_نوع_كونفيرتير` | `cpp.ast.TypeConverter` | دالة |
| `كب_است_نوع_كونفيرتير_إلى_باراميتيرس` | `cpp.ast.TypeConverter.to_parameters` | دالة |
| `كب_است_نوع_كونفيرتير_إلى_نوع` | `cpp.ast.TypeConverter.to_type` | دالة |
| `كب_است_نوع_كونفيرتير_إنشاء_ريتورن_نوع` | `cpp.ast.TypeConverter.create_return_type` | دالة |
| `كب_است_نوع_كونفيرتير_جلب_تيمبلات_ينديسيس` | `cpp.ast.TypeConverter.get_template_indices` | دالة |
| `كب_است_نوع_كونفيرتير_ديكلاراتيون_إلى_أجزاء` | `cpp.ast.TypeConverter.declaration_to_parts` | دالة |
| `كب_است_نوع_هل_ديفينيتيون` | `cpp.ast.Type.is_definition` | دالة |
| `كب_است_نوع_هل_ديكلاراتيون` | `cpp.ast.Type.is_declaration` | دالة |
| `كب_است_نوع_هل_يكسبورتابل` | `cpp.ast.Type.is_exportable` | دالة |
| `كب_است_وسينج` | `cpp.ast.Using` | دالة |
| `كب_است_يكسبر` | `cpp.ast.Expr` | دالة |
| `كب_است_ينوم` | `cpp.ast.Enum` | دالة |
| `كب_است_ينوم_هل_ديفينيتيون` | `cpp.ast.Enum.is_definition` | دالة |
| `كب_است_ينوم_هل_يكسبورتابل` | `cpp.ast.Enum.is_exportable` | دالة |
| `كب_توكينيز_توكين` | `cpp.tokenize.Token` | دالة |
| `كب_توكينيز_توكين_خطأ` | `cpp.tokenize.TokenError` | دالة |
| `كب_توكينيز_جلب_توكينس` | `cpp.tokenize.get_tokens` | دالة |
| `كب_جد_وارنينجس_جلب_سطر_رقم` | `cpp.find_warnings.get_line_number` | دالة |
| `كب_جد_وارنينجس_جلب_كوريكت_تضمين_فيلينام` | `cpp.find_warnings.get_correct_include_filename` | دالة |
| `كب_جد_وارنينجس_شغّل` | `cpp.find_warnings.run` | دالة |
| `كب_جد_وارنينجس_مودول` | `cpp.find_warnings.Module` | دالة |
| `كب_جد_وارنينجس_هل_كب_ملف` | `cpp.find_warnings.is_cpp_file` | دالة |
| `كب_جد_وارنينجس_هل_هيدير_ملف` | `cpp.find_warnings.is_header_file` | دالة |
| `كب_جد_وارنينجس_وارنينج_هونتير` | `cpp.find_warnings.WarningHunter` | دالة |
| `كب_جد_وارنينجس_وارنينج_هونتير_جد_وارنينجس` | `cpp.find_warnings.WarningHunter.find_warnings` | دالة |
| `كب_جد_وارنينجس_وارنينج_هونتير_شو_وارنينجس` | `cpp.find_warnings.WarningHunter.show_warnings` | دالة |
| `كب_ستاتيك_بيانات_شغّل` | `cpp.static_data.run` | دالة |
| `كب_سيمبولس_خطأ` | `cpp.symbols.Error` | دالة |
| `كب_سيمبولس_سيمبول` | `cpp.symbols.Symbol` | دالة |
| `كب_سيمبولس_سيمبول_تابل` | `cpp.symbols.SymbolTable` | دالة |
| `كب_سيمبولس_سيمبول_تابل_أضف_سيمبول` | `cpp.symbols.SymbolTable.add_symbol` | دالة |
| `كب_سيمبولس_سيمبول_تابل_جلب_ناميسباك` | `cpp.symbols.SymbolTable.get_namespace` | دالة |
| `كب_سيمبولس_سيمبول_تابل_لوكوب_سيمبول` | `cpp.symbols.SymbolTable.lookup_symbol` | دالة |
| `كب_كيوردس_هل_بويلتين_موديفيرس` | `cpp.keywords.is_builtin_modifiers` | دالة |
| `كب_كيوردس_هل_بويلتين_نوع` | `cpp.keywords.is_builtin_type` | دالة |
| `كب_كيوردس_هل_بويلتين_وثير_موديفيرس` | `cpp.keywords.is_builtin_other_modifiers` | دالة |
| `كب_كيوردس_هل_كيورد` | `cpp.keywords.is_keyword` | دالة |
| `كب_ميتريكس_ميتريكس` | `cpp.metrics.Metrics` | دالة |
| `كب_ميتريكس_ميتريكس_جلب_سطر_رقم` | `cpp.metrics.Metrics.get_line_number` | دالة |
| `كب_نونفيرتوال_دتورس_شغّل` | `cpp.nonvirtual_dtors.run` | دالة |
| `كب_هيديرس_اقرأ_ساورك` | `cpp.headers.read_source` | دالة |
| `كب_وتيلس_اقرأ_ملف` | `cpp.utils.read_file` | دالة |
| `كب_است_فونكتيون_CTOR` | `cpp.ast.FUNCTION_CTOR` | ثابت |
| `كب_است_فونكتيون_DTOR` | `cpp.ast.FUNCTION_DTOR` | ثابت |
| `كب_است_فونكتيون_NONE` | `cpp.ast.FUNCTION_NONE` | ثابت |
| `كب_است_فونكتيون_PURE_فيرتوال` | `cpp.ast.FUNCTION_PURE_VIRTUAL` | ثابت |
| `كب_است_فونكتيون_THROW` | `cpp.ast.FUNCTION_THROW` | ثابت |
| `كب_است_فونكتيون_اتريبوت` | `cpp.ast.FUNCTION_ATTRIBUTE` | ثابت |
| `كب_است_فونكتيون_سبيسيفير` | `cpp.ast.FUNCTION_SPECIFIER` | ثابت |
| `كب_است_فونكتيون_فيرتوال` | `cpp.ast.FUNCTION_VIRTUAL` | ثابت |
| `كب_است_فونكتيون_ونكنون_انوتاتيون` | `cpp.ast.FUNCTION_UNKNOWN_ANNOTATION` | ثابت |
| `كب_توكينيز_NAME` | `cpp.tokenize.NAME` | ثابت |
| `كب_توكينيز_بريبروسيسور` | `cpp.tokenize.PREPROCESSOR` | ثابت |
| `كب_توكينيز_سينتاكس` | `cpp.tokenize.SYNTAX` | ثابت |
| `كب_توكينيز_كونستانت` | `cpp.tokenize.CONSTANT` | ثابت |
| `كب_توكينيز_ونكنون` | `cpp.tokenize.UNKNOWN` | ثابت |
| `كب_جد_وارنينجس_USES_ديكلاراتيون` | `cpp.find_warnings.USES_DECLARATION` | ثابت |
| `كب_جد_وارنينجس_USES_ريفيرينك` | `cpp.find_warnings.USES_REFERENCE` | ثابت |
| `كب_جد_وارنينجس_ونوسيد` | `cpp.find_warnings.UNUSED` | ثابت |
