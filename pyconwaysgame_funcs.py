"""مولّد تلقائياً — مكتبة pyconwaysgame لـ APL.

مكتبة pyconwaysgame للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyconwaysgame، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYCONWAYSGAME_FUNCS = {
    "بيكونويسجام_ارجس_جلب_ينف_ريبورت": "pyconwaysgame.args.get_env_report",
    "بيكونويسجام_ارجس_كومبوت_ارجس": "pyconwaysgame.args.compute_args",
    "بيكونويسجام_بيكونويسجام_برينت_توتوريال": "pyconwaysgame.pyconwaysgame.print_tutorial",
    "بيكونويسجام_بيكونويسجام_برينتوارنينج": "pyconwaysgame.pyconwaysgame.printwarning",
    "بيكونويسجام_بيكونويسجام_بيكونويسجام": "pyconwaysgame.pyconwaysgame.pyconwaysgame",
    "بيكونويسجام_بيكونويسجام_توتوريال": "pyconwaysgame.pyconwaysgame.tutorial",
    "بيكونويسجام_بيكونويسجام_جينيرات_جديد_جريد": "pyconwaysgame.pyconwaysgame.generate_new_grid",
    "بيكونويسجام_بيكونويسجام_جينيرات_عشوائي_جريد": "pyconwaysgame.pyconwaysgame.generate_random_grid",
    "بيكونويسجام_بيكونويسجام_ديسبلي_جريد": "pyconwaysgame.pyconwaysgame.display_grid",
    "بيكونويسجام_بيكونويسجام_عدد_فويسينس": "pyconwaysgame.pyconwaysgame.count_voisins",
    "بيكونويسجام_بيكونويسجام_ينيت_ارجس": "pyconwaysgame.pyconwaysgame.init_args",
}

PYCONWAYSGAME_CONSTS = {
    "بيكونويسجام_بيكونويسجام_BONE_EMOJI": "pyconwaysgame.pyconwaysgame.BONE_EMOJI",
    "بيكونويسجام_بيكونويسجام_ميكروب_EMOJI": "pyconwaysgame.pyconwaysgame.MICROB_EMOJI",
}

IMPORT_MODULES = ['pyconwaysgame', 'pyconwaysgame.args', 'pyconwaysgame.pyconwaysgame']
IMPORT_CHECK = r"(?<![\w.])(?:pyconwaysgame)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYCONWAYSGAME_HELP = [
    "# pyconwaysgame - مكتبة pyconwaysgame للغة APL",
]

_PYCONWAYSGAME_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyconwaysgame_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYCONWAYSGAME_CONSTS:
        return PYCONWAYSGAME_CONSTS[word]
    if word in PYCONWAYSGAME_FUNCS:
        return PYCONWAYSGAME_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYCONWAYSGAME_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYCONWAYSGAME_TOKEN.sub(_pyconwaysgame_replace, text)
