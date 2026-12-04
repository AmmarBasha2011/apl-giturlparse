"""مولّد تلقائياً — مكتبة giturlparse لـ APL.

مكتبة giturlparse للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية giturlparse، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GITURLPARSE_FUNCS = {
    "جيتورلبارس_بارس": "giturlparse.parse",
    "جيتورلبارس_بارسير_بارس": "giturlparse.parser.parse",
    "جيتورلبارس_بلاتفورمس_أساس_أساس_بلاتفورم": "giturlparse.platforms.base.BasePlatform",
    "جيتورلبارس_بلاتفورمس_أساس_أساس_بلاتفورم_كلين_بيانات": "giturlparse.platforms.base.BasePlatform.clean_data",
    "جيتورلبارس_بلاتفورمس_اسيمبلا_اسيمبلا_بلاتفورم": "giturlparse.platforms.assembla.AssemblaPlatform",
    "جيتورلبارس_بلاتفورمس_بيتبوكيت_بيتبوكيت_بلاتفورم": "giturlparse.platforms.bitbucket.BitbucketPlatform",
    "جيتورلبارس_بلاتفورمس_جيتلاب_جيت_لاب_بلاتفورم": "giturlparse.platforms.gitlab.GitLabPlatform",
    "جيتورلبارس_بلاتفورمس_جيتلاب_جيت_لاب_بلاتفورم_كلين_بيانات": "giturlparse.platforms.gitlab.GitLabPlatform.clean_data",
    "جيتورلبارس_بلاتفورمس_جيثوب_جيت_هوب_بلاتفورم": "giturlparse.platforms.github.GitHubPlatform",
    "جيتورلبارس_بلاتفورمس_جيثوب_جيت_هوب_بلاتفورم_كلين_بيانات": "giturlparse.platforms.github.GitHubPlatform.clean_data",
    "جيتورلبارس_بلاتفورمس_فريندكود_فريند_كود_بلاتفورم": "giturlparse.platforms.friendcode.FriendCodePlatform",
    "جيتورلبارس_فاليدات": "giturlparse.validate",
    "جيتورلبارس_نتيجة_جيت_ورل_بارسيد": "giturlparse.result.GitUrlParsed",
    "جيتورلبارس_نتيجة_جيت_ورل_بارسيد_فورمات": "giturlparse.result.GitUrlParsed.format",
}

GITURLPARSE_CONSTS = {
}

IMPORT_MODULES = ['giturlparse', 'giturlparse.parser', 'giturlparse.platforms.assembla', 'giturlparse.platforms.base', 'giturlparse.platforms.bitbucket', 'giturlparse.platforms.friendcode', 'giturlparse.platforms.github', 'giturlparse.platforms.gitlab', 'giturlparse.result']
IMPORT_CHECK = r"(?<![\w.])(?:giturlparse)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GITURLPARSE_HELP = [
    "# giturlparse - مكتبة giturlparse للغة APL",
]

_GITURLPARSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _giturlparse_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GITURLPARSE_CONSTS:
        return GITURLPARSE_CONSTS[word]
    if word in GITURLPARSE_FUNCS:
        return GITURLPARSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GITURLPARSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GITURLPARSE_TOKEN.sub(_giturlparse_replace, text)
