"""مولّد تلقائياً — مكتبة pytest_replay لـ APL.

مكتبة pytest_replay للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_replay، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_REPLAY_FUNCS = {
    "بيتيست_ريبلي_بيتيست_ادوبتيون": "pytest_replay.pytest_addoption",
    "بيتيست_ريبلي_بيتيست_حمّل_ينيتيال_كونفتيستس": "pytest_replay.pytest_load_initial_conftests",
    "بيتيست_ريبلي_بيتيست_ريبورت_هيدير": "pytest_replay.pytest_report_header",
    "بيتيست_ريبلي_بيتيست_كونفيجور": "pytest_replay.pytest_configure",
    "بيتيست_ريبلي_ديفير_بلوجين": "pytest_replay.DeferPlugin",
    "بيتيست_ريبلي_ديفير_بلوجين_بيتيست_كونفيجور_نود": "pytest_replay.DeferPlugin.pytest_configure_node",
    "بيتيست_ريبلي_ريبلي_بلوجين": "pytest_replay.ReplayPlugin",
    "بيتيست_ريبلي_ريبلي_بلوجين_ألحق_تيست_إلى_سكريبت": "pytest_replay.ReplayPlugin.append_test_to_script",
    "بيتيست_ريبلي_ريبلي_بلوجين_بيتيست_رونتيست_لوجستارت": "pytest_replay.ReplayPlugin.pytest_runtest_logstart",
    "بيتيست_ريبلي_ريبلي_بلوجين_بيتيست_رونتيست_ماكيريبورت": "pytest_replay.ReplayPlugin.pytest_runtest_makereport",
    "بيتيست_ريبلي_ريبلي_بلوجين_بيتيست_كوليكتيون_موديفيتيمس": "pytest_replay.ReplayPlugin.pytest_collection_modifyitems",
    "بيتيست_ريبلي_ريبلي_بلوجين_ريبلي_ميتاداتا": "pytest_replay.ReplayPlugin.replay_metadata",
    "بيتيست_ريبلي_ريبلي_بلوجين_كلينوب_سكريبتس": "pytest_replay.ReplayPlugin.cleanup_scripts",
    "بيتيست_ريبلي_ريبلي_تيست_معلومات": "pytest_replay.ReplayTestInfo",
    "بيتيست_ريبلي_ريبلي_تيست_معلومات_إلى_كلين_قاموس": "pytest_replay.ReplayTestInfo.to_clean_dict",
}

PYTEST_REPLAY_CONSTS = {
}

IMPORT_MODULES = ['pytest_replay']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_replay)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_REPLAY_HELP = [
    "# pytest_replay - مكتبة pytest_replay للغة APL",
]

_PYTEST_REPLAY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_replay_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_REPLAY_CONSTS:
        return PYTEST_REPLAY_CONSTS[word]
    if word in PYTEST_REPLAY_FUNCS:
        return PYTEST_REPLAY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_REPLAY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_REPLAY_TOKEN.sub(_pytest_replay_replace, text)
