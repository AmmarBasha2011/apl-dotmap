"""مولّد تلقائياً — مكتبة dotmap لـ APL.

مكتبة dotmap للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dotmap، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DOTMAP_FUNCS = {
    "دوتماب_دوت_طبّق": "dotmap.DotMap",
    "دوتماب_دوت_طبّق_إلى_قاموس": "dotmap.DotMap.toDict",
    "دوتماب_دوت_طبّق_اسحب": "dotmap.DotMap.pop",
    "دوتماب_دوت_طبّق_اسحب_عنصراً": "dotmap.DotMap.popitem",
    "دوتماب_دوت_طبّق_التالي": "dotmap.DotMap.next",
    "دوتماب_دوت_طبّق_امسح": "dotmap.DotMap.clear",
    "دوتماب_دوت_طبّق_انسخ": "dotmap.DotMap.copy",
    "دوتماب_دوت_طبّق_بارس_وثير": "dotmap.DotMap.parseOther",
    "دوتماب_دوت_طبّق_بانير_نص": "dotmap.DotMap.bannerStr",
    "دوتماب_دوت_طبّق_برينت": "dotmap.DotMap.pprint",
    "دوتماب_دوت_طبّق_جلب": "dotmap.DotMap.get",
    "دوتماب_دوت_طبّق_حدّث": "dotmap.DotMap.update",
    "دوتماب_دوت_طبّق_ضبط_افتراضي": "dotmap.DotMap.setdefault",
    "دوتماب_دوت_طبّق_عناصر": "dotmap.DotMap.items",
    "دوتماب_دوت_طبّق_فرومكيس": "dotmap.DotMap.fromkeys",
    "دوتماب_دوت_طبّق_فيوفالويس": "dotmap.DotMap.viewvalues",
    "دوتماب_دوت_طبّق_فيوكيس": "dotmap.DotMap.viewkeys",
    "دوتماب_دوت_طبّق_فيويتيمس": "dotmap.DotMap.viewitems",
    "دوتماب_دوت_طبّق_قيم": "dotmap.DotMap.values",
    "دوتماب_دوت_طبّق_مفاتيح": "dotmap.DotMap.keys",
    "دوتماب_دوت_طبّق_يتيرفالويس": "dotmap.DotMap.itervalues",
    "دوتماب_دوت_طبّق_يتيركيس": "dotmap.DotMap.iterkeys",
    "دوتماب_دوت_طبّق_يتيريتيمس": "dotmap.DotMap.iteritems",
    "دوتماب_دوت_طبّق_يمبتي": "dotmap.DotMap.empty",
    "دوتماب_دوت_طبّق_يملك_مفتاح": "dotmap.DotMap.has_key",
    "دوتماب_هير": "dotmap.here",
}

DOTMAP_CONSTS = {
}

IMPORT_MODULES = ['dotmap']
IMPORT_CHECK = r"(?<![\w.])(?:dotmap)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DOTMAP_HELP = [
    "# dotmap - مكتبة dotmap للغة APL",
]

_DOTMAP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dotmap_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DOTMAP_CONSTS:
        return DOTMAP_CONSTS[word]
    if word in DOTMAP_FUNCS:
        return DOTMAP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DOTMAP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DOTMAP_TOKEN.sub(_dotmap_replace, text)
