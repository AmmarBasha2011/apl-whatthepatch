"""مولّد تلقائياً — مكتبة whatthepatch لـ APL.

مكتبة whatthepatch للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية whatthepatch، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

WHATTHEPATCH_FUNCS = {
    "وهاتثيباتش_ابلي_ابلي_باتش": "whatthepatch.apply.apply_patch",
    "وهاتثيباتش_ابلي_ابلي_ديف": "whatthepatch.apply.apply_diff",
    "وهاتثيباتش_باتش_بارس_افتراضي_ديف": "whatthepatch.patch.parse_default_diff",
    "وهاتثيباتش_باتش_بارس_باتش": "whatthepatch.patch.parse_patch",
    "وهاتثيباتش_باتش_بارس_جيت_بيناري_ديف": "whatthepatch.patch.parse_git_binary_diff",
    "وهاتثيباتش_باتش_بارس_جيت_هيدير": "whatthepatch.patch.parse_git_header",
    "وهاتثيباتش_باتش_بارس_ديف": "whatthepatch.patch.parse_diff",
    "وهاتثيباتش_باتش_بارس_ديف_هيدير": "whatthepatch.patch.parse_diff_header",
    "وهاتثيباتش_باتش_بارس_ديفكمد_هيدير": "whatthepatch.patch.parse_diffcmd_header",
    "وهاتثيباتش_باتش_بارس_ركس_يد_ديف": "whatthepatch.patch.parse_rcs_ed_diff",
    "وهاتثيباتش_باتش_بارس_سفن_هيدير": "whatthepatch.patch.parse_svn_header",
    "وهاتثيباتش_باتش_بارس_سكم_هيدير": "whatthepatch.patch.parse_scm_header",
    "وهاتثيباتش_باتش_بارس_كفس_هيدير": "whatthepatch.patch.parse_cvs_header",
    "وهاتثيباتش_باتش_بارس_كونتيكست_ديف": "whatthepatch.patch.parse_context_diff",
    "وهاتثيباتش_باتش_بارس_كونتيكست_هيدير": "whatthepatch.patch.parse_context_header",
    "وهاتثيباتش_باتش_بارس_هيدير": "whatthepatch.patch.parse_header",
    "وهاتثيباتش_باتش_بارس_ونيفيد_ديف": "whatthepatch.patch.parse_unified_diff",
    "وهاتثيباتش_باتش_بارس_ونيفيد_هيدير": "whatthepatch.patch.parse_unified_header",
    "وهاتثيباتش_باتش_بارس_يد_ديف": "whatthepatch.patch.parse_ed_diff",
    "وهاتثيباتش_باتش_تشانج": "whatthepatch.patch.Change",
    "وهاتثيباتش_باتش_هيدير": "whatthepatch.patch.header",
    "وهاتثيباتش_سنيبيتس_احذف": "whatthepatch.snippets.remove",
    "وهاتثيباتش_سنيبيتس_فيندال_ريجيكس": "whatthepatch.snippets.findall_regex",
    "وهاتثيباتش_سنيبيتس_قسّم_حسب_ريجيكس": "whatthepatch.snippets.split_by_regex",
    "وهاتثيباتش_سنيبيتس_وهيتش": "whatthepatch.snippets.which",
    "وهاتثيباتش_يكسيبتيونس_ابلي_استثناء": "whatthepatch.exceptions.ApplyException",
    "وهاتثيباتش_يكسيبتيونس_بارس_استثناء": "whatthepatch.exceptions.ParseException",
    "وهاتثيباتش_يكسيبتيونس_سوبروسيس_استثناء": "whatthepatch.exceptions.SubprocessException",
    "وهاتثيباتش_يكسيبتيونس_هونك_ابلي_استثناء": "whatthepatch.exceptions.HunkApplyException",
    "وهاتثيباتش_يكسيبتيونس_هونك_استثناء": "whatthepatch.exceptions.HunkException",
    "وهاتثيباتش_يكسيبتيونس_وهات_ث_باتش_استثناء": "whatthepatch.exceptions.WhatThePatchException",
}

WHATTHEPATCH_CONSTS = {
}

IMPORT_MODULES = ['whatthepatch', 'whatthepatch.apply', 'whatthepatch.exceptions', 'whatthepatch.patch', 'whatthepatch.snippets']
IMPORT_CHECK = r"(?<![\w.])(?:whatthepatch)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

WHATTHEPATCH_HELP = [
    "# whatthepatch - مكتبة whatthepatch للغة APL",
]

_WHATTHEPATCH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _whatthepatch_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in WHATTHEPATCH_CONSTS:
        return WHATTHEPATCH_CONSTS[word]
    if word in WHATTHEPATCH_FUNCS:
        return WHATTHEPATCH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def WHATTHEPATCH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _WHATTHEPATCH_TOKEN.sub(_whatthepatch_replace, text)
