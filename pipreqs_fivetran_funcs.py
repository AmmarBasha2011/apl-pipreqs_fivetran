"""مولّد تلقائياً — مكتبة pipreqs_fivetran لـ APL.

مكتبة pipreqs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pipreqs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PIPREQS_FIVETRAN_FUNCS = {
    "بيبريقس_بيبريقس_اربط": "pipreqs.pipreqs.join",
    "بيبريقس_بيبريقس_اقرأ_ملف_كونتينت": "pipreqs.pipreqs.read_file_content",
    "بيبريقس_بيبريقس_اوتبوت_ريكويريمينتس": "pipreqs.pipreqs.output_requirements",
    "بيبريقس_بيبريقس_بارس_ريكويريمينتس": "pipreqs.pipreqs.parse_requirements",
    "بيبريقس_بيبريقس_جلب_اسم_ويثاوت_الياس": "pipreqs.pipreqs.get_name_without_alias",
    "بيبريقس_بيبريقس_جلب_بكج_ناميس": "pipreqs.pipreqs.get_pkg_names",
    "بيبريقس_بيبريقس_جلب_كل_يمبورتس": "pipreqs.pipreqs.get_all_imports",
    "بيبريقس_بيبريقس_جلب_لوكالي_ينستاليد_باكاجيس": "pipreqs.pipreqs.get_locally_installed_packages",
    "بيبريقس_بيبريقس_جلب_ملف_يكستينسيونس": "pipreqs.pipreqs.get_file_extensions",
    "بيبريقس_بيبريقس_جلب_يمبورت_لوكال": "pipreqs.pipreqs.get_import_local",
    "بيبريقس_بيبريقس_جلب_يمبورتس_معلومات": "pipreqs.pipreqs.get_imports_info",
    "بيبريقس_بيبريقس_جينيرات_ريكويريمينتس_ملف": "pipreqs.pipreqs.generate_requirements_file",
    "بيبريقس_بيبريقس_ديف": "pipreqs.pipreqs.diff",
    "بيبريقس_بيبريقس_ديناميك_فيرسيونينج": "pipreqs.pipreqs.dynamic_versioning",
    "بيبريقس_بيبريقس_كلين": "pipreqs.pipreqs.clean",
    "بيبريقس_بيبريقس_كومبار_مودوليس": "pipreqs.pipreqs.compare_modules",
    "بيبريقس_بيبريقس_ملف_يكست_هل_الويد": "pipreqs.pipreqs.file_ext_is_allowed",
    "بيبريقس_بيبريقس_مين": "pipreqs.pipreqs.main",
    "بيبريقس_بيبريقس_نبكونفيرت_نوت_ينستاليد": "pipreqs.pipreqs.NbconvertNotInstalled",
    "بيبريقس_بيبريقس_هاندل_سكان_نوتيبوكس": "pipreqs.pipreqs.handle_scan_noteboooks",
    "بيبريقس_بيبريقس_يبينب_2_بي": "pipreqs.pipreqs.ipynb_2_py",
    "بيبريقس_بيبريقس_ينيت": "pipreqs.pipreqs.init",
}

PIPREQS_FIVETRAN_CONSTS = {
}

IMPORT_MODULES = ['pipreqs', 'pipreqs.pipreqs']
IMPORT_CHECK = r"(?<![\w.])(?:pipreqs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PIPREQS_FIVETRAN_HELP = [
    "# pipreqs_fivetran - مكتبة pipreqs للغة APL",
]

_PIPREQS_FIVETRAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pipreqs_fivetran_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PIPREQS_FIVETRAN_CONSTS:
        return PIPREQS_FIVETRAN_CONSTS[word]
    if word in PIPREQS_FIVETRAN_FUNCS:
        return PIPREQS_FIVETRAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PIPREQS_FIVETRAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PIPREQS_FIVETRAN_TOKEN.sub(_pipreqs_fivetran_replace, text)
