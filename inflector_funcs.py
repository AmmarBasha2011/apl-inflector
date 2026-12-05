"""مولّد تلقائياً — مكتبة inflector لـ APL.

مكتبة inflector للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية inflector، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INFLECTOR_FUNCS = {
    "ينفليكتور_لانجواجيس_أساس_أساس": "inflector.languages.base.Base",
    "ينفليكتور_لانجواجيس_أساس_أساس_تابليز": "inflector.languages.base.Base.tableize",
    "ينفليكتور_لانجواجيس_أساس_أساس_تيتليز": "inflector.languages.base.Base.titleize",
    "ينفليكتور_لانجواجيس_أساس_أساس_ديمودوليز": "inflector.languages.base.Base.demodulize",
    "ينفليكتور_لانجواجيس_أساس_أساس_فاريابليز": "inflector.languages.base.Base.variablize",
    "ينفليكتور_لانجواجيس_أساس_أساس_فوريجن_مفتاح": "inflector.languages.base.Base.foreign_key",
    "ينفليكتور_لانجواجيس_أساس_أساس_كاميليز": "inflector.languages.base.Base.camelize",
    "ينفليكتور_لانجواجيس_أساس_أساس_كلاسيفي": "inflector.languages.base.Base.classify",
    "ينفليكتور_لانجواجيس_أساس_أساس_كونديتيونال_بلورال": "inflector.languages.base.Base.conditional_plural",
    "ينفليكتور_لانجواجيس_أساس_أساس_مودوليز": "inflector.languages.base.Base.modulize",
    "ينفليكتور_لانجواجيس_أساس_أساس_نص_ريبلاك": "inflector.languages.base.Base.string_replace",
    "ينفليكتور_لانجواجيس_أساس_أساس_هومانيز": "inflector.languages.base.Base.humanize",
    "ينفليكتور_لانجواجيس_أساس_أساس_ورديناليز": "inflector.languages.base.Base.ordinalize",
    "ينفليكتور_لانجواجيس_أساس_أساس_ورليز": "inflector.languages.base.Base.urlize",
    "ينفليكتور_لانجواجيس_أساس_أساس_وناكسينت": "inflector.languages.base.Base.unaccent",
    "ينفليكتور_لانجواجيس_أساس_أساس_ونديرسكور": "inflector.languages.base.Base.underscore",
    "ينفليكتور_لانجواجيس_سبانيش_سبانيش": "inflector.languages.spanish.Spanish",
    "ينفليكتور_لانجواجيس_سبانيش_سبانيش_بلوراليز": "inflector.languages.spanish.Spanish.pluralize",
    "ينفليكتور_لانجواجيس_سبانيش_سبانيش_سينجولاريز": "inflector.languages.spanish.Spanish.singularize",
    "ينفليكتور_لانجواجيس_ينجليش_ينجليش": "inflector.languages.english.English",
    "ينفليكتور_لانجواجيس_ينجليش_ينجليش_بلوراليز": "inflector.languages.english.English.pluralize",
    "ينفليكتور_لانجواجيس_ينجليش_ينجليش_سينجولاريز": "inflector.languages.english.English.singularize",
    "ينفليكتور_ينفليكتور": "inflector.Inflector",
    "ينفليكتور_ينفليكتور_بلوراليز": "inflector.Inflector.pluralize",
    "ينفليكتور_ينفليكتور_تابليز": "inflector.Inflector.tableize",
    "ينفليكتور_ينفليكتور_تيتليز": "inflector.Inflector.titleize",
    "ينفليكتور_ينفليكتور_ديمودوليز": "inflector.Inflector.demodulize",
    "ينفليكتور_ينفليكتور_سينجولاريز": "inflector.Inflector.singularize",
    "ينفليكتور_ينفليكتور_فاريابليز": "inflector.Inflector.variablize",
    "ينفليكتور_ينفليكتور_فوريجن_مفتاح": "inflector.Inflector.foreignKey",
    "ينفليكتور_ينفليكتور_فوريجن_مفتاح_2": "inflector.Inflector.foreign_key",
    "ينفليكتور_ينفليكتور_كاميليز": "inflector.Inflector.camelize",
    "ينفليكتور_ينفليكتور_كلاسيفي": "inflector.Inflector.classify",
    "ينفليكتور_ينفليكتور_كونديتيونال_بلورال": "inflector.Inflector.conditionalPlural",
    "ينفليكتور_ينفليكتور_كونديتيونال_بلورال_2": "inflector.Inflector.conditional_plural",
    "ينفليكتور_ينفليكتور_مودوليز": "inflector.Inflector.modulize",
    "ينفليكتور_ينفليكتور_هومانيز": "inflector.Inflector.humanize",
    "ينفليكتور_ينفليكتور_ورديناليز": "inflector.Inflector.ordinalize",
    "ينفليكتور_ينفليكتور_ورليز": "inflector.Inflector.urlize",
    "ينفليكتور_ينفليكتور_وناكسينت": "inflector.Inflector.unaccent",
    "ينفليكتور_ينفليكتور_ونديرسكور": "inflector.Inflector.underscore",
}

INFLECTOR_CONSTS = {
}

IMPORT_MODULES = ['inflector', 'inflector.languages.base', 'inflector.languages.english', 'inflector.languages.spanish']
IMPORT_CHECK = r"(?<![\w.])(?:inflector)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INFLECTOR_HELP = [
    "# inflector - مكتبة inflector للغة APL",
]

_INFLECTOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _inflector_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INFLECTOR_CONSTS:
        return INFLECTOR_CONSTS[word]
    if word in INFLECTOR_FUNCS:
        return INFLECTOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INFLECTOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INFLECTOR_TOKEN.sub(_inflector_replace, text)
