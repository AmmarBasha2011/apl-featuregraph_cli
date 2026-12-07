"""مولّد تلقائياً — مكتبة featuregraph_cli لـ APL.

مكتبة featuregraph للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية featuregraph، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FEATUREGRAPH_CLI_FUNCS = {
    "فيتوريجراف_سكيلس_سكيل_ماناجير_سكيل_ماناجير": "featuregraph.skills.skill_manager.SkillManager",
    "فيتوريجراف_سكيلس_سكيل_ماناجير_سكيل_ماناجير_جلب_سكيل_كونتينت": "featuregraph.skills.skill_manager.SkillManager.get_skill_content",
    "فيتوريجراف_سكيلس_سكيل_ماناجير_سكيل_ماناجير_ينستال_جلوبال_سكيلس": "featuregraph.skills.skill_manager.SkillManager.install_global_skills",
    "فيتوريجراف_سكيلس_سكيل_ماناجير_سكيل_ماناجير_ينستال_وركسباك_سكيل": "featuregraph.skills.skill_manager.SkillManager.install_workspace_skill",
    "فيتوريجراف_كلي_مين": "featuregraph.cli.main",
}

FEATUREGRAPH_CLI_CONSTS = {
}

IMPORT_MODULES = ['featuregraph', 'featuregraph.cli', 'featuregraph.skills.skill_manager']
IMPORT_CHECK = r"(?<![\w.])(?:featuregraph)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FEATUREGRAPH_CLI_HELP = [
    "# featuregraph_cli - مكتبة featuregraph للغة APL",
]

_FEATUREGRAPH_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _featuregraph_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FEATUREGRAPH_CLI_CONSTS:
        return FEATUREGRAPH_CLI_CONSTS[word]
    if word in FEATUREGRAPH_CLI_FUNCS:
        return FEATUREGRAPH_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FEATUREGRAPH_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FEATUREGRAPH_CLI_TOKEN.sub(_featuregraph_cli_replace, text)
