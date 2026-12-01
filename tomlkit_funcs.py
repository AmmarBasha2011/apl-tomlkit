"""مولّد تلقائياً — مكتبة tomlkit لـ APL.

TOML مع حفظ التنسيق.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tomlkit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TOMLKIT_FUNCS = {
    "تومل_كيت_ابي_اري": "tomlkit.api.array",
    "تومل_كيت_ابي_اوت": "tomlkit.api.aot",
    "تومل_كيت_ابي_بارس": "tomlkit.api.parse",
    "تومل_كيت_ابي_بولين": "tomlkit.api.boolean",
    "تومل_كيت_ابي_تابل": "tomlkit.api.table",
    "تومل_كيت_ابي_تاريخ": "tomlkit.api.date",
    "تومل_كيت_ابي_تاريخ_ووقت": "tomlkit.api.datetime",
    "تومل_كيت_ابي_حمّل": "tomlkit.api.load",
    "تومل_كيت_ابي_دوكومينت": "tomlkit.api.document",
    "تومل_كيت_ابي_دومبس": "tomlkit.api.dumps",
    "تومل_كيت_ابي_ريجيستير_ينكودير": "tomlkit.api.register_encoder",
    "تومل_كيت_ابي_عشري": "tomlkit.api.float_",
    "تومل_كيت_ابي_فرّغ": "tomlkit.api.dump",
    "تومل_كيت_ابي_قيمة": "tomlkit.api.value",
    "تومل_كيت_ابي_كومينت": "tomlkit.api.comment",
    "تومل_كيت_ابي_لودس": "tomlkit.api.loads",
    "تومل_كيت_ابي_مفتاح": "tomlkit.api.key",
    "تومل_كيت_ابي_مفتاح_قيمة": "tomlkit.api.key_value",
    "تومل_كيت_ابي_نص": "tomlkit.api.string",
    "تومل_كيت_ابي_نل": "tomlkit.api.nl",
    "تومل_كيت_ابي_وس": "tomlkit.api.ws",
    "تومل_كيت_ابي_وقت": "tomlkit.api.time",
    "تومل_كيت_ابي_ونريجيستير_ينكودير": "tomlkit.api.unregister_encoder",
    "تومل_كيت_ابي_ينتيجير": "tomlkit.api.integer",
    "تومل_كيت_ابي_ينلين_تابل": "tomlkit.api.inline_table",
    "تومل_كيت_بارسير_بارسير": "tomlkit.parser.Parser",
    "تومل_كيت_بارسير_بارسير_استهلك": "tomlkit.parser.Parser.consume",
    "تومل_كيت_بارسير_بارسير_بارس": "tomlkit.parser.Parser.parse",
    "تومل_كيت_بارسير_بارسير_بارس_خطأ": "tomlkit.parser.Parser.parse_error",
    "تومل_كيت_بارسير_بارسير_مارك": "tomlkit.parser.Parser.mark",
    "تومل_كيت_بارسير_بارسير_نهاية": "tomlkit.parser.Parser.end",
    "تومل_كيت_بارسير_بارسير_يكستراكت": "tomlkit.parser.Parser.extract",
    "تومل_كيت_بارسير_بارسير_ينك": "tomlkit.parser.Parser.inc",
    "تومل_كيت_بارسير_بارسير_ينك_ن": "tomlkit.parser.Parser.inc_n",
    "تومل_كيت_تومل_دوكومينت_TOML_دوكومينت": "tomlkit.toml_document.TOMLDocument",
    "تومل_كيت_تومل_ملف_TOML_ملف": "tomlkit.toml_file.TOMLFile",
    "تومل_كيت_تومل_ملف_TOML_ملف_اقرأ": "tomlkit.toml_file.TOMLFile.read",
    "تومل_كيت_تومل_ملف_TOML_ملف_اكتب": "tomlkit.toml_file.TOMLFile.write",
    "تومل_كيت_ساورك_ساورك": "tomlkit.source.Source",
    "تومل_كيت_ساورك_ساورك_ادفانك_ونتيل": "tomlkit.source.Source.advance_until",
    "تومل_كيت_ساورك_ساورك_ادفانك_وهيل": "tomlkit.source.Source.advance_while",
    "تومل_كيت_ساورك_ساورك_استهلك": "tomlkit.source.Source.consume",
    "تومل_كيت_ساورك_ساورك_بارس_خطأ": "tomlkit.source.Source.parse_error",
    "تومل_كيت_ساورك_ساورك_ريسيت": "tomlkit.source.Source.reset",
    "تومل_كيت_ساورك_ساورك_مارك": "tomlkit.source.Source.mark",
    "تومل_كيت_ساورك_ساورك_نهاية": "tomlkit.source.Source.end",
    "تومل_كيت_ساورك_ساورك_يكستراكت": "tomlkit.source.Source.extract",
    "تومل_كيت_ساورك_ساورك_ينك": "tomlkit.source.Source.inc",
    "تومل_كيت_ساورك_ساورك_ينك_ن": "tomlkit.source.Source.inc_n",
    "تومل_كيت_عناصر_اري": "tomlkit.items.Array",
    "تومل_كيت_عناصر_اري_أدرج": "tomlkit.items.Array.insert",
    "تومل_كيت_عناصر_اري_أضف_سطر": "tomlkit.items.Array.add_line",
    "تومل_كيت_عناصر_اري_اس_نص": "tomlkit.items.Array.as_string",
    "تومل_كيت_عناصر_اري_امسح": "tomlkit.items.Array.clear",
    "تومل_كيت_عناصر_اري_رتّب": "tomlkit.items.Array.sort",
    "تومل_كيت_عناصر_اري_عنصر": "tomlkit.items.Array.item",
    "تومل_كيت_عناصر_اري_مولتيلين": "tomlkit.items.Array.multiline",
    "تومل_كيت_عناصر_اري_ونوراب": "tomlkit.items.Array.unwrap",
    "تومل_كيت_عناصر_او_T": "tomlkit.items.AoT",
    "تومل_كيت_عناصر_او_T_أدرج": "tomlkit.items.AoT.insert",
    "تومل_كيت_عناصر_او_T_اس_نص": "tomlkit.items.AoT.as_string",
    "تومل_كيت_عناصر_او_T_ونوراب": "tomlkit.items.AoT.unwrap",
    "تومل_كيت_عناصر_او_T_ينفاليدات_ديسبلي_اسم": "tomlkit.items.AoT.invalidate_display_name",
    "تومل_كيت_عناصر_تابل": "tomlkit.items.Table",
    "تومل_كيت_عناصر_تابل_ألحق": "tomlkit.items.Table.append",
    "تومل_كيت_عناصر_تابل_اس_نص": "tomlkit.items.Table.as_string",
    "تومل_كيت_عناصر_تابل_راو_ألحق": "tomlkit.items.Table.raw_append",
    "تومل_كيت_عناصر_تابل_هل_اوت_يليمينت": "tomlkit.items.Table.is_aot_element",
    "تومل_كيت_عناصر_تابل_هل_سوبير_تابل": "tomlkit.items.Table.is_super_table",
    "تومل_كيت_عناصر_تابل_يندينت": "tomlkit.items.Table.indent",
    "تومل_كيت_عناصر_تابل_ينفاليدات_ديسبلي_اسم": "tomlkit.items.Table.invalidate_display_name",
    "تومل_كيت_عناصر_تاريخ": "tomlkit.items.Date",
    "تومل_كيت_عناصر_تاريخ_اس_نص": "tomlkit.items.Date.as_string",
    "تومل_كيت_عناصر_تاريخ_ريبلاك": "tomlkit.items.Date.replace",
    "تومل_كيت_عناصر_تاريخ_ونوراب": "tomlkit.items.Date.unwrap",
    "تومل_كيت_عناصر_تاريخ_ووقت": "tomlkit.items.DateTime",
    "تومل_كيت_عناصر_تاريخ_ووقت_اس_نص": "tomlkit.items.DateTime.as_string",
    "تومل_كيت_عناصر_تاريخ_ووقت_استيميزون": "tomlkit.items.DateTime.astimezone",
    "تومل_كيت_عناصر_تاريخ_ووقت_ريبلاك": "tomlkit.items.DateTime.replace",
    "تومل_كيت_عناصر_تاريخ_ووقت_ونوراب": "tomlkit.items.DateTime.unwrap",
    "تومل_كيت_عناصر_تريفيا": "tomlkit.items.Trivia",
    "تومل_كيت_عناصر_تريفيا_انسخ": "tomlkit.items.Trivia.copy",
    "تومل_كيت_عناصر_دوتيد_مفتاح": "tomlkit.items.DottedKey",
    "تومل_كيت_عناصر_سينجل_مفتاح": "tomlkit.items.SingleKey",
    "تومل_كيت_عناصر_سينجل_مفتاح_هل_بار": "tomlkit.items.SingleKey.is_bare",
    "تومل_كيت_عناصر_عشري": "tomlkit.items.Float",
    "تومل_كيت_عناصر_عشري_اس_نص": "tomlkit.items.Float.as_string",
    "تومل_كيت_عناصر_عشري_ونوراب": "tomlkit.items.Float.unwrap",
    "تومل_كيت_عناصر_عنصر": "tomlkit.items.Item",
    "تومل_كيت_عناصر_عنصر_2": "tomlkit.items.item",
    "تومل_كيت_عناصر_عنصر_اس_نص": "tomlkit.items.Item.as_string",
    "تومل_كيت_عناصر_عنصر_كومينت": "tomlkit.items.Item.comment",
    "تومل_كيت_عناصر_عنصر_هل_اوت": "tomlkit.items.Item.is_aot",
    "تومل_كيت_عناصر_عنصر_هل_بولين": "tomlkit.items.Item.is_boolean",
    "تومل_كيت_عناصر_عنصر_هل_تابل": "tomlkit.items.Item.is_table",
    "تومل_كيت_عناصر_عنصر_هل_ينلين_تابل": "tomlkit.items.Item.is_inline_table",
    "تومل_كيت_عناصر_عنصر_ونوراب": "tomlkit.items.Item.unwrap",
    "تومل_كيت_عناصر_عنصر_يندينت": "tomlkit.items.Item.indent",
    "تومل_كيت_عناصر_كومينت": "tomlkit.items.Comment",
    "تومل_كيت_عناصر_كومينت_اس_نص": "tomlkit.items.Comment.as_string",
    "تومل_كيت_عناصر_مجرد_تابل": "tomlkit.items.AbstractTable",
    "تومل_كيت_عناصر_مجرد_تابل_أضف": "tomlkit.items.AbstractTable.add",
    "تومل_كيت_عناصر_مجرد_تابل_ألحق": "tomlkit.items.AbstractTable.append",
    "تومل_كيت_عناصر_مجرد_تابل_احذف": "tomlkit.items.AbstractTable.remove",
    "تومل_كيت_عناصر_مجرد_تابل_انسخ": "tomlkit.items.AbstractTable.copy",
    "تومل_كيت_عناصر_مجرد_تابل_ضبط_افتراضي": "tomlkit.items.AbstractTable.setdefault",
    "تومل_كيت_عناصر_مجرد_تابل_عنصر": "tomlkit.items.AbstractTable.item",
    "تومل_كيت_عناصر_مجرد_تابل_ونوراب": "tomlkit.items.AbstractTable.unwrap",
    "تومل_كيت_عناصر_مفتاح": "tomlkit.items.Key",
    "تومل_كيت_عناصر_مفتاح_اس_نص": "tomlkit.items.Key.as_string",
    "تومل_كيت_عناصر_مفتاح_كونكات": "tomlkit.items.Key.concat",
    "تومل_كيت_عناصر_مفتاح_نوع": "tomlkit.items.KeyType",
    "تومل_كيت_عناصر_مفتاح_هل_دوتيد": "tomlkit.items.Key.is_dotted",
    "تومل_كيت_عناصر_مفتاح_هل_مولتي": "tomlkit.items.Key.is_multi",
    "تومل_كيت_عناصر_منطقي": "tomlkit.items.Bool",
    "تومل_كيت_عناصر_منطقي_اس_نص": "tomlkit.items.Bool.as_string",
    "تومل_كيت_عناصر_منطقي_نوع": "tomlkit.items.BoolType",
    "تومل_كيت_عناصر_منطقي_ونوراب": "tomlkit.items.Bool.unwrap",
    "تومل_كيت_عناصر_نص": "tomlkit.items.String",
    "تومل_كيت_عناصر_نص_اس_نص": "tomlkit.items.String.as_string",
    "تومل_كيت_عناصر_نص_فروم_راو": "tomlkit.items.String.from_raw",
    "تومل_كيت_عناصر_نص_نوع": "tomlkit.items.StringType",
    "تومل_كيت_عناصر_نص_نوع_توجل": "tomlkit.items.StringType.toggle",
    "تومل_كيت_عناصر_نص_نوع_سيليكت": "tomlkit.items.StringType.select",
    "تومل_كيت_عناصر_نص_نوع_هل_باسيك": "tomlkit.items.StringType.is_basic",
    "تومل_كيت_عناصر_نص_نوع_هل_سينجليلين": "tomlkit.items.StringType.is_singleline",
    "تومل_كيت_عناصر_نص_نوع_هل_ليتيرال": "tomlkit.items.StringType.is_literal",
    "تومل_كيت_عناصر_نص_نوع_هل_مولتيلين": "tomlkit.items.StringType.is_multiline",
    "تومل_كيت_عناصر_نص_ونوراب": "tomlkit.items.String.unwrap",
    "تومل_كيت_عناصر_نول": "tomlkit.items.Null",
    "تومل_كيت_عناصر_نول_اس_نص": "tomlkit.items.Null.as_string",
    "تومل_كيت_عناصر_نول_ونوراب": "tomlkit.items.Null.unwrap",
    "تومل_كيت_عناصر_وقت": "tomlkit.items.Time",
    "تومل_كيت_عناصر_وقت_اس_نص": "tomlkit.items.Time.as_string",
    "تومل_كيت_عناصر_وقت_ريبلاك": "tomlkit.items.Time.replace",
    "تومل_كيت_عناصر_وقت_ونوراب": "tomlkit.items.Time.unwrap",
    "تومل_كيت_عناصر_وهيتيسباك": "tomlkit.items.Whitespace",
    "تومل_كيت_عناصر_وهيتيسباك_اس_نص": "tomlkit.items.Whitespace.as_string",
    "تومل_كيت_عناصر_وهيتيسباك_هل_ثابت": "tomlkit.items.Whitespace.is_fixed",
    "تومل_كيت_عناصر_ينتيجير": "tomlkit.items.Integer",
    "تومل_كيت_عناصر_ينتيجير_اس_نص": "tomlkit.items.Integer.as_string",
    "تومل_كيت_عناصر_ينتيجير_ونوراب": "tomlkit.items.Integer.unwrap",
    "تومل_كيت_عناصر_ينلين_تابل": "tomlkit.items.InlineTable",
    "تومل_كيت_عناصر_ينلين_تابل_ألحق": "tomlkit.items.InlineTable.append",
    "تومل_كيت_عناصر_ينلين_تابل_اس_نص": "tomlkit.items.InlineTable.as_string",
    "تومل_كيت_كونتينير_اوت_من_وردير_تابل_بروكسي": "tomlkit.container.OutOfOrderTableProxy",
    "تومل_كيت_كونتينير_اوت_من_وردير_تابل_بروكسي_ضبط_افتراضي": "tomlkit.container.OutOfOrderTableProxy.setdefault",
    "تومل_كيت_كونتينير_اوت_من_وردير_تابل_بروكسي_فاليدات": "tomlkit.container.OutOfOrderTableProxy.validate",
    "تومل_كيت_كونتينير_اوت_من_وردير_تابل_بروكسي_ونوراب": "tomlkit.container.OutOfOrderTableProxy.unwrap",
    "تومل_كيت_كونتينير_كونتينير": "tomlkit.container.Container",
    "تومل_كيت_كونتينير_كونتينير_آخر_عنصر": "tomlkit.container.Container.last_item",
    "تومل_كيت_كونتينير_كونتينير_أضف": "tomlkit.container.Container.add",
    "تومل_كيت_كونتينير_كونتينير_ألحق": "tomlkit.container.Container.append",
    "تومل_كيت_كونتينير_كونتينير_احذف": "tomlkit.container.Container.remove",
    "تومل_كيت_كونتينير_كونتينير_اس_نص": "tomlkit.container.Container.as_string",
    "تومل_كيت_كونتينير_كونتينير_انسخ": "tomlkit.container.Container.copy",
    "تومل_كيت_كونتينير_كونتينير_بارسينج": "tomlkit.container.Container.parsing",
    "تومل_كيت_كونتينير_كونتينير_ضبط_افتراضي": "tomlkit.container.Container.setdefault",
    "تومل_كيت_كونتينير_كونتينير_عنصر": "tomlkit.container.Container.item",
    "تومل_كيت_كونتينير_كونتينير_ونوراب": "tomlkit.container.Container.unwrap",
    "تومل_كيت_كونتينير_نهاية_ويث_وهيتيسباك": "tomlkit.container.ends_with_whitespace",
    "تومل_كيت_يكسيبتيونس_TOML_كيت_خطأ": "tomlkit.exceptions.TOMLKitError",
    "تومل_كيت_يكسيبتيونس_بارس_خطأ": "tomlkit.exceptions.ParseError",
    "تومل_كيت_يكسيبتيونس_كونفيرت_خطأ": "tomlkit.exceptions.ConvertError",
    "تومل_كيت_يكسيبتيونس_مفتاح_الريدي_بريسينت": "tomlkit.exceptions.KeyAlreadyPresent",
    "تومل_كيت_يكسيبتيونس_ميكسيد_اري_أنواع_خطأ": "tomlkit.exceptions.MixedArrayTypesError",
    "تومل_كيت_يكسيبتيونس_نون_يكسيستينت_مفتاح": "tomlkit.exceptions.NonExistentKey",
    "تومل_كيت_يكسيبتيونس_ونيكسبيكتيد_حرف_خطأ": "tomlkit.exceptions.UnexpectedCharError",
    "تومل_كيت_يكسيبتيونس_ونيكسبيكتيد_يوف_خطأ": "tomlkit.exceptions.UnexpectedEofError",
    "تومل_كيت_يكسيبتيونس_يمبتي_تابل_اسم_خطأ": "tomlkit.exceptions.EmptyTableNameError",
    "تومل_كيت_يكسيبتيونس_يمبتي_مفتاح_خطأ": "tomlkit.exceptions.EmptyKeyError",
    "تومل_كيت_يكسيبتيونس_ينتيرنال_بارسير_خطأ": "tomlkit.exceptions.InternalParserError",
    "تومل_كيت_يكسيبتيونس_ينفاليد_تاريخ_خطأ": "tomlkit.exceptions.InvalidDateError",
    "تومل_كيت_يكسيبتيونس_ينفاليد_تاريخ_وقت_خطأ": "tomlkit.exceptions.InvalidDateTimeError",
    "تومل_كيت_يكسيبتيونس_ينفاليد_حرف_ين_نص_خطأ": "tomlkit.exceptions.InvalidCharInStringError",
    "تومل_كيت_يكسيبتيونس_ينفاليد_رقم_خطأ": "tomlkit.exceptions.InvalidNumberError",
    "تومل_كيت_يكسيبتيونس_ينفاليد_رقم_ور_تاريخ_خطأ": "tomlkit.exceptions.InvalidNumberOrDateError",
    "تومل_كيت_يكسيبتيونس_ينفاليد_كونترول_حرف": "tomlkit.exceptions.InvalidControlChar",
    "تومل_كيت_يكسيبتيونس_ينفاليد_نص_خطأ": "tomlkit.exceptions.InvalidStringError",
    "تومل_كيت_يكسيبتيونس_ينفاليد_وقت_خطأ": "tomlkit.exceptions.InvalidTimeError",
    "تومل_كيت_يكسيبتيونس_ينفاليد_ونيكود_قيمة_خطأ": "tomlkit.exceptions.InvalidUnicodeValueError",
}

TOMLKIT_CONSTS = {
    "تومل_كيت_ابي_TYPE_تشيكينج": "tomlkit.api.TYPE_CHECKING",
    "تومل_كيت_بارسير_CHR_DEL": "tomlkit.parser.CHR_DEL",
    "تومل_كيت_بارسير_CTRL_CHAR_LIMIT": "tomlkit.parser.CTRL_CHAR_LIMIT",
    "تومل_كيت_بارسير_CTRL_I": "tomlkit.parser.CTRL_I",
    "تومل_كيت_بارسير_CTRL_J": "tomlkit.parser.CTRL_J",
    "تومل_كيت_بارسير_CTRL_M": "tomlkit.parser.CTRL_M",
    "تومل_كيت_بارسير_بارسير_MAX_نيستينج_DEPTH": "tomlkit.parser.Parser.MAX_NESTING_DEPTH",
    "تومل_كيت_تومل_ملف_TYPE_تشيكينج": "tomlkit.toml_file.TYPE_CHECKING",
    "تومل_كيت_ساورك_ساورك_EOF": "tomlkit.source.Source.EOF",
    "تومل_كيت_عناصر_PY38": "tomlkit.items.PY38",
    "تومل_كيت_عناصر_TYPE_تشيكينج": "tomlkit.items.TYPE_CHECKING",
    "تومل_كيت_كونتينير_TYPE_تشيكينج": "tomlkit.container.TYPE_CHECKING",
}

IMPORT_MODULES = ['tomlkit', 'tomlkit.api', 'tomlkit.container', 'tomlkit.exceptions', 'tomlkit.items', 'tomlkit.parser', 'tomlkit.source', 'tomlkit.toml_document', 'tomlkit.toml_file']
IMPORT_CHECK = r"(?<![\w.])(?:tomlkit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TOMLKIT_HELP = [
    "# tomlkit - TOML مع حفظ التنسيق",
]

_TOMLKIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tomlkit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TOMLKIT_CONSTS:
        return TOMLKIT_CONSTS[word]
    if word in TOMLKIT_FUNCS:
        return TOMLKIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TOMLKIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TOMLKIT_TOKEN.sub(_tomlkit_replace, text)
