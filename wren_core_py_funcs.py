"""مولّد تلقائياً — مكتبة wren_core_py لـ APL.

مكتبة wren_core للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية wren_core، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WREN_CORE_PY_FUNCS = {
    "ورين_كور_ورين_كور_إلى_جسون_أساس_64": "wren_core.wren_core.to_json_base64",
    "ورين_كور_ورين_كور_إلى_مانيفيست": "wren_core.wren_core.to_manifest",
    "ورين_كور_ورين_كور_فاليدات_رلاك_رول": "wren_core.wren_core.validate_rlac_rule",
    "ورين_كور_ورين_كور_كوب_كويري_إلى_سقل": "wren_core.wren_core.cube_query_to_sql",
    "ورين_كور_ورين_كور_ميجرات_مانيفيست_جسون": "wren_core.wren_core.migrate_manifest_json",
    "ورين_كور_ورين_كور_هل_باكوارد_كومباتيبل": "wren_core.wren_core.is_backward_compatible",
}

WREN_CORE_PY_CONSTS = {
}

IMPORT_MODULES = ['wren_core', 'wren_core.wren_core']
IMPORT_CHECK = r"(?<![\w.])(?:wren_core)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WREN_CORE_PY_HELP = [
    "# wren_core_py - مكتبة wren_core للغة APL",
]

_WREN_CORE_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _wren_core_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WREN_CORE_PY_CONSTS:
        return WREN_CORE_PY_CONSTS[word]
    if word in WREN_CORE_PY_FUNCS:
        return WREN_CORE_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WREN_CORE_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WREN_CORE_PY_TOKEN.sub(_wren_core_py_replace, text)
