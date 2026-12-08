"""مولّد تلقائياً — مكتبة moment لـ APL.

مكتبة moment للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية moment، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MOMENT_FUNCS = {
    "مومينت_ابي_تاريخ": "moment.api.date",
    "مومينت_ابي_نو": "moment.api.now",
    "مومينت_ابي_وتك": "moment.api.utc",
    "مومينت_ابي_وتكنو": "moment.api.utcnow",
    "مومينت_ابي_ونيكس": "moment.api.unix",
    "مومينت_بارس_بارس_تاريخ_اند_فورمولا": "moment.parse.parse_date_and_formula",
    "مومينت_بارس_بارس_جس_تاريخ": "moment.parse.parse_js_date",
    "مومينت_كور_مومينت": "moment.core.Moment",
    "مومينت_كور_مومينت_انسخ": "moment.core.Moment.copy",
    "مومينت_كور_مومينت_تيميزون": "moment.core.Moment.timezone",
    "مومينت_كور_مومينت_دون": "moment.core.Moment.done",
    "مومينت_كور_مومينت_ديف": "moment.core.Moment.diff",
    "مومينت_كور_مومينت_سترفتيم": "moment.core.Moment.strftime",
    "مومينت_كور_مومينت_فورمات": "moment.core.Moment.format",
    "مومينت_كور_مومينت_كلون": "moment.core.Moment.clone",
    "مومينت_كور_مومينت_لغة": "moment.core.Moment.locale",
    "مومينت_كور_مومينت_نو": "moment.core.Moment.now",
    "مومينت_كور_مومينت_وتك": "moment.core.Moment.utc",
    "مومينت_كور_مومينت_وتكنو": "moment.core.Moment.utcnow",
    "مومينت_كور_مومينت_ونيكس": "moment.core.Moment.unix",
}

MOMENT_CONSTS = {
}

IMPORT_MODULES = ['moment', 'moment.api', 'moment.core', 'moment.date', 'moment.parse']
IMPORT_CHECK = r"(?<![\w.])(?:moment)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MOMENT_HELP = [
    "# moment - مكتبة moment للغة APL",
]

_MOMENT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _moment_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MOMENT_CONSTS:
        return MOMENT_CONSTS[word]
    if word in MOMENT_FUNCS:
        return MOMENT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MOMENT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MOMENT_TOKEN.sub(_moment_replace, text)
