"""مولّد تلقائياً — مكتبة cppclean لـ APL.

مكتبة cpp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cpp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CPPCLEAN_FUNCS = {
    "كب_است_AST_بويلدير": "cpp.ast.ASTBuilder",
    "كب_است_AST_بويلدير_جلب_اسم": "cpp.ast.ASTBuilder.get_name",
    "كب_است_AST_بويلدير_جلب_سكوب": "cpp.ast.ASTBuilder.get_scope",
    "كب_است_AST_بويلدير_جلب_ميثود": "cpp.ast.ASTBuilder.get_method",
    "كب_است_AST_بويلدير_جينيرات": "cpp.ast.ASTBuilder.generate",
    "كب_است_AST_بويلدير_هاندل_اتحاد": "cpp.ast.ASTBuilder.handle_union",
    "كب_است_AST_بويلدير_هاندل_بروتيكتيد": "cpp.ast.ASTBuilder.handle_protected",
    "كب_است_AST_بويلدير_هاندل_بريفات": "cpp.ast.ASTBuilder.handle_private",
    "كب_است_AST_بويلدير_هاندل_بوبليك": "cpp.ast.ASTBuilder.handle_public",
    "كب_است_AST_بويلدير_هاندل_تيبيديف": "cpp.ast.ASTBuilder.handle_typedef",
    "كب_است_AST_بويلدير_هاندل_تيبينام": "cpp.ast.ASTBuilder.handle_typename",
    "كب_است_AST_بويلدير_هاندل_تيمبلات": "cpp.ast.ASTBuilder.handle_template",
    "كب_است_AST_بويلدير_هاندل_ستروكت": "cpp.ast.ASTBuilder.handle_struct",
    "كب_است_AST_بويلدير_هاندل_فريند": "cpp.ast.ASTBuilder.handle_friend",
    "كب_است_AST_بويلدير_هاندل_فيرتوال": "cpp.ast.ASTBuilder.handle_virtual",
    "كب_است_AST_بويلدير_هاندل_كلاس": "cpp.ast.ASTBuilder.handle_class",
    "كب_است_AST_بويلدير_هاندل_كونست": "cpp.ast.ASTBuilder.handle_const",
    "كب_است_AST_بويلدير_هاندل_ناميسباك": "cpp.ast.ASTBuilder.handle_namespace",
    "كب_است_AST_بويلدير_هاندل_وبيراتور": "cpp.ast.ASTBuilder.handle_operator",
    "كب_است_AST_بويلدير_هاندل_وسينج": "cpp.ast.ASTBuilder.handle_using",
    "كب_است_AST_بويلدير_هاندل_يكسبليسيت": "cpp.ast.ASTBuilder.handle_explicit",
    "كب_است_AST_بويلدير_هاندل_يكستيرن": "cpp.ast.ASTBuilder.handle_extern",
    "كب_است_AST_بويلدير_هاندل_ينلين": "cpp.ast.ASTBuilder.handle_inline",
    "كب_است_AST_بويلدير_هاندل_ينوم": "cpp.ast.ASTBuilder.handle_enum",
    "كب_است_اتحاد": "cpp.ast.Union",
    "كب_است_اسيرت_بارس": "cpp.ast.assert_parse",
    "كب_است_باراميتير": "cpp.ast.Parameter",
    "كب_است_بارس_خطأ": "cpp.ast.ParseError",
    "كب_است_بويلدير_فروم_ساورك": "cpp.ast.builder_from_source",
    "كب_است_تضمين": "cpp.ast.Include",
    "كب_است_تيبيديف": "cpp.ast.Typedef",
    "كب_است_تيبيديف_هل_ديفينيتيون": "cpp.ast.Typedef.is_definition",
    "كب_است_تيبيديف_هل_يكسبورتابل": "cpp.ast.Typedef.is_exportable",
    "كب_است_ديفين": "cpp.ast.Define",
    "كب_است_ديفين_هل_يكسبورتابل": "cpp.ast.Define.is_exportable",
    "كب_است_ستروكت": "cpp.ast.Struct",
    "كب_است_فاريابل_ديكلاراتيون": "cpp.ast.VariableDeclaration",
    "كب_است_فاريابل_ديكلاراتيون_إلى_نص": "cpp.ast.VariableDeclaration.to_string",
    "كب_است_فريند": "cpp.ast.Friend",
    "كب_است_فونكتيون": "cpp.ast.Function",
    "كب_است_فونكتيون_هل_ديفينيتيون": "cpp.ast.Function.is_definition",
    "كب_است_فونكتيون_هل_ديكلاراتيون": "cpp.ast.Function.is_declaration",
    "كب_است_فونكتيون_هل_يكسبورتابل": "cpp.ast.Function.is_exportable",
    "كب_است_كلاس": "cpp.ast.Class",
    "كب_است_كلاس_هل_ديفينيتيون": "cpp.ast.Class.is_definition",
    "كب_است_كلاس_هل_ديكلاراتيون": "cpp.ast.Class.is_declaration",
    "كب_است_كلاس_هل_يكسبورتابل": "cpp.ast.Class.is_exportable",
    "كب_است_ميثود": "cpp.ast.Method",
    "كب_است_نود": "cpp.ast.Node",
    "كب_است_نود_هل_ديفينيتيون": "cpp.ast.Node.is_definition",
    "كب_است_نود_هل_ديكلاراتيون": "cpp.ast.Node.is_declaration",
    "كب_است_نود_هل_يكسبورتابل": "cpp.ast.Node.is_exportable",
    "كب_است_نوع": "cpp.ast.Type",
    "كب_است_نوع_كونفيرتير": "cpp.ast.TypeConverter",
    "كب_است_نوع_كونفيرتير_إلى_باراميتيرس": "cpp.ast.TypeConverter.to_parameters",
    "كب_است_نوع_كونفيرتير_إلى_نوع": "cpp.ast.TypeConverter.to_type",
    "كب_است_نوع_كونفيرتير_إنشاء_ريتورن_نوع": "cpp.ast.TypeConverter.create_return_type",
    "كب_است_نوع_كونفيرتير_جلب_تيمبلات_ينديسيس": "cpp.ast.TypeConverter.get_template_indices",
    "كب_است_نوع_كونفيرتير_ديكلاراتيون_إلى_أجزاء": "cpp.ast.TypeConverter.declaration_to_parts",
    "كب_است_نوع_هل_ديفينيتيون": "cpp.ast.Type.is_definition",
    "كب_است_نوع_هل_ديكلاراتيون": "cpp.ast.Type.is_declaration",
    "كب_است_نوع_هل_يكسبورتابل": "cpp.ast.Type.is_exportable",
    "كب_است_وسينج": "cpp.ast.Using",
    "كب_است_يكسبر": "cpp.ast.Expr",
    "كب_است_ينوم": "cpp.ast.Enum",
    "كب_است_ينوم_هل_ديفينيتيون": "cpp.ast.Enum.is_definition",
    "كب_است_ينوم_هل_يكسبورتابل": "cpp.ast.Enum.is_exportable",
    "كب_توكينيز_توكين": "cpp.tokenize.Token",
    "كب_توكينيز_توكين_خطأ": "cpp.tokenize.TokenError",
    "كب_توكينيز_جلب_توكينس": "cpp.tokenize.get_tokens",
    "كب_جد_وارنينجس_جلب_سطر_رقم": "cpp.find_warnings.get_line_number",
    "كب_جد_وارنينجس_جلب_كوريكت_تضمين_فيلينام": "cpp.find_warnings.get_correct_include_filename",
    "كب_جد_وارنينجس_شغّل": "cpp.find_warnings.run",
    "كب_جد_وارنينجس_مودول": "cpp.find_warnings.Module",
    "كب_جد_وارنينجس_هل_كب_ملف": "cpp.find_warnings.is_cpp_file",
    "كب_جد_وارنينجس_هل_هيدير_ملف": "cpp.find_warnings.is_header_file",
    "كب_جد_وارنينجس_وارنينج_هونتير": "cpp.find_warnings.WarningHunter",
    "كب_جد_وارنينجس_وارنينج_هونتير_جد_وارنينجس": "cpp.find_warnings.WarningHunter.find_warnings",
    "كب_جد_وارنينجس_وارنينج_هونتير_شو_وارنينجس": "cpp.find_warnings.WarningHunter.show_warnings",
    "كب_ستاتيك_بيانات_شغّل": "cpp.static_data.run",
    "كب_سيمبولس_خطأ": "cpp.symbols.Error",
    "كب_سيمبولس_سيمبول": "cpp.symbols.Symbol",
    "كب_سيمبولس_سيمبول_تابل": "cpp.symbols.SymbolTable",
    "كب_سيمبولس_سيمبول_تابل_أضف_سيمبول": "cpp.symbols.SymbolTable.add_symbol",
    "كب_سيمبولس_سيمبول_تابل_جلب_ناميسباك": "cpp.symbols.SymbolTable.get_namespace",
    "كب_سيمبولس_سيمبول_تابل_لوكوب_سيمبول": "cpp.symbols.SymbolTable.lookup_symbol",
    "كب_كيوردس_هل_بويلتين_موديفيرس": "cpp.keywords.is_builtin_modifiers",
    "كب_كيوردس_هل_بويلتين_نوع": "cpp.keywords.is_builtin_type",
    "كب_كيوردس_هل_بويلتين_وثير_موديفيرس": "cpp.keywords.is_builtin_other_modifiers",
    "كب_كيوردس_هل_كيورد": "cpp.keywords.is_keyword",
    "كب_ميتريكس_ميتريكس": "cpp.metrics.Metrics",
    "كب_ميتريكس_ميتريكس_جلب_سطر_رقم": "cpp.metrics.Metrics.get_line_number",
    "كب_نونفيرتوال_دتورس_شغّل": "cpp.nonvirtual_dtors.run",
    "كب_هيديرس_اقرأ_ساورك": "cpp.headers.read_source",
    "كب_وتيلس_اقرأ_ملف": "cpp.utils.read_file",
}

CPPCLEAN_CONSTS = {
    "كب_است_فونكتيون_CTOR": "cpp.ast.FUNCTION_CTOR",
    "كب_است_فونكتيون_DTOR": "cpp.ast.FUNCTION_DTOR",
    "كب_است_فونكتيون_NONE": "cpp.ast.FUNCTION_NONE",
    "كب_است_فونكتيون_PURE_فيرتوال": "cpp.ast.FUNCTION_PURE_VIRTUAL",
    "كب_است_فونكتيون_THROW": "cpp.ast.FUNCTION_THROW",
    "كب_است_فونكتيون_اتريبوت": "cpp.ast.FUNCTION_ATTRIBUTE",
    "كب_است_فونكتيون_سبيسيفير": "cpp.ast.FUNCTION_SPECIFIER",
    "كب_است_فونكتيون_فيرتوال": "cpp.ast.FUNCTION_VIRTUAL",
    "كب_است_فونكتيون_ونكنون_انوتاتيون": "cpp.ast.FUNCTION_UNKNOWN_ANNOTATION",
    "كب_توكينيز_NAME": "cpp.tokenize.NAME",
    "كب_توكينيز_بريبروسيسور": "cpp.tokenize.PREPROCESSOR",
    "كب_توكينيز_سينتاكس": "cpp.tokenize.SYNTAX",
    "كب_توكينيز_كونستانت": "cpp.tokenize.CONSTANT",
    "كب_توكينيز_ونكنون": "cpp.tokenize.UNKNOWN",
    "كب_جد_وارنينجس_USES_ديكلاراتيون": "cpp.find_warnings.USES_DECLARATION",
    "كب_جد_وارنينجس_USES_ريفيرينك": "cpp.find_warnings.USES_REFERENCE",
    "كب_جد_وارنينجس_ونوسيد": "cpp.find_warnings.UNUSED",
}

IMPORT_MODULES = ['cpp', 'cpp.ast', 'cpp.find_warnings', 'cpp.headers', 'cpp.keywords', 'cpp.metrics', 'cpp.nonvirtual_dtors', 'cpp.static_data', 'cpp.symbols', 'cpp.tokenize', 'cpp.utils']
IMPORT_CHECK = r"(?<![\w.])(?:cpp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CPPCLEAN_HELP = [
    "# cppclean - مكتبة cpp للغة APL",
]

_CPPCLEAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cppclean_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CPPCLEAN_CONSTS:
        return CPPCLEAN_CONSTS[word]
    if word in CPPCLEAN_FUNCS:
        return CPPCLEAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CPPCLEAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CPPCLEAN_TOKEN.sub(_cppclean_replace, text)
