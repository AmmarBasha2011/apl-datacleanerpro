"""مولّد تلقائياً — مكتبة datacleanerpro لـ APL.

مكتبة datacleanerpro للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية datacleanerpro، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATACLEANERPRO_FUNCS = {
    "داتاكلينيربرو_بيانات_كلينير": "datacleanerpro.DataCleaner",
    "داتاكلينيربرو_بيانات_كلينير_أسقط_كولومنس": "datacleanerpro.DataCleaner.drop_columns",
    "داتاكلينيربرو_بيانات_كلينير_احذف_دوبليكاتيس": "datacleanerpro.DataCleaner.remove_duplicates",
    "داتاكلينيربرو_بيانات_كلينير_ساف_كلينيد_بيانات": "datacleanerpro.DataCleaner.save_cleaned_data",
    "داتاكلينيربرو_بيانات_كلينير_فيل_ميسينج": "datacleanerpro.DataCleaner.fill_missing",
}

DATACLEANERPRO_CONSTS = {
}

IMPORT_MODULES = ['datacleanerpro']
IMPORT_CHECK = r"(?<![\w.])(?:datacleanerpro)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATACLEANERPRO_HELP = [
    "# datacleanerpro - مكتبة datacleanerpro للغة APL",
]

_DATACLEANERPRO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _datacleanerpro_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATACLEANERPRO_CONSTS:
        return DATACLEANERPRO_CONSTS[word]
    if word in DATACLEANERPRO_FUNCS:
        return DATACLEANERPRO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATACLEANERPRO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATACLEANERPRO_TOKEN.sub(_datacleanerpro_replace, text)
