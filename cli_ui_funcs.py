"""مولّد تلقائياً — مكتبة cli_ui لـ APL.

مكتبة cli_ui للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cli_ui، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLI_UI_FUNCS = {
    "كلي_وي_اسك_باسورد": "cli_ui.ask_password",
    "كلي_وي_اسك_تشويك": "cli_ui.ask_choice",
    "كلي_وي_اسك_نص": "cli_ui.ask_string",
    "كلي_وي_اسك_يس_نو": "cli_ui.ask_yes_no",
    "كلي_وي_اقرأ_باسورد": "cli_ui.read_password",
    "كلي_وي_اقرأ_ينبوت": "cli_ui.read_input",
    "كلي_وي_اكتب_اند_فلوش": "cli_ui.write_and_flush",
    "كلي_وي_اكتب_تيتل_نص": "cli_ui.write_title_string",
    "كلي_وي_بروسيس_توكينس": "cli_ui.process_tokens",
    "كلي_وي_تابس": "cli_ui.tabs",
    "كلي_وي_تيمير": "cli_ui.Timer",
    "كلي_وي_تيمير_إيقاف": "cli_ui.Timer.stop",
    "كلي_وي_تيمير_بدء": "cli_ui.Timer.start",
    "كلي_وي_جلب_اسك_توكينس": "cli_ui.get_ask_tokens",
    "كلي_وي_خطأ": "cli_ui.error",
    "كلي_وي_دوت": "cli_ui.dot",
    "كلي_وي_ديبوج": "cli_ui.debug",
    "كلي_وي_ديد_ياو_متوسط": "cli_ui.did_you_mean",
    "كلي_وي_سيتوب": "cli_ui.setup",
    "كلي_وي_سيليكت_تشويسيس": "cli_ui.select_choices",
    "كلي_وي_سيمبول": "cli_ui.Symbol",
    "كلي_وي_سيمبول_صف": "cli_ui.Symbol.tuple",
    "كلي_وي_فاتال": "cli_ui.fatal",
    "كلي_وي_كولور": "cli_ui.Color",
    "كلي_وي_كولورس_ينابليد": "cli_ui.colors_enabled",
    "كلي_وي_معلومات": "cli_ui.info",
    "كلي_وي_معلومات_1": "cli_ui.info_1",
    "كلي_وي_معلومات_2": "cli_ui.info_2",
    "كلي_وي_معلومات_3": "cli_ui.info_3",
    "كلي_وي_معلومات_بروجريس": "cli_ui.info_progress",
    "كلي_وي_معلومات_تابل": "cli_ui.info_table",
    "كلي_وي_معلومات_سيكتيون": "cli_ui.info_section",
    "كلي_وي_معلومات_عدد": "cli_ui.info_count",
    "كلي_وي_ميساج": "cli_ui.message",
    "كلي_وي_ميساج_فور_استثناء": "cli_ui.message_for_exception",
    "كلي_وي_مين": "cli_ui.main",
    "كلي_وي_مين_تيست_كولورس": "cli_ui.main_test_colors",
    "كلي_وي_مين_ديمو": "cli_ui.main_demo",
    "كلي_وي_وارنينج": "cli_ui.warning",
    "كلي_وي_ونيكود_تسلسل": "cli_ui.UnicodeSequence",
    "كلي_وي_ونيكود_تسلسل_صف": "cli_ui.UnicodeSequence.tuple",
    "كلي_وي_يراس_آخر_سطر": "cli_ui.erase_last_line",
    "كلي_وي_يندينت": "cli_ui.indent",
    "كلي_وي_يندينت_يتيرابل": "cli_ui.indent_iterable",
}

CLI_UI_CONSTS = {
}

IMPORT_MODULES = ['cli_ui']
IMPORT_CHECK = r"(?<![\w.])(?:cli_ui)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLI_UI_HELP = [
    "# cli_ui - مكتبة cli_ui للغة APL",
]

_CLI_UI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cli_ui_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLI_UI_CONSTS:
        return CLI_UI_CONSTS[word]
    if word in CLI_UI_FUNCS:
        return CLI_UI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLI_UI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLI_UI_TOKEN.sub(_cli_ui_replace, text)
