"""مولّد تلقائياً — مكتبة krira_augment_sdk لـ APL.

مكتبة krira_augment للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية krira_augment، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KRIRA_AUGMENT_SDK_FUNCS = {
    "كريرا_اوجمينت_كلينت_تشات_ريسبونس": "krira_augment.client.ChatResponse",
    "كريرا_اوجمينت_كلينت_كريرا_اوجمينت": "krira_augment.client.KriraAugment",
    "كريرا_اوجمينت_كلينت_كريرا_اوجمينت_أغلق": "krira_augment.client.KriraAugment.close",
    "كريرا_اوجمينت_كلينت_كريرا_اوجمينت_اسك": "krira_augment.client.KriraAugment.ask",
    "كريرا_اوجمينت_يكسيبتيونس_اوثينتيكاتيون_خطأ": "krira_augment.exceptions.AuthenticationError",
    "كريرا_اوجمينت_يكسيبتيونس_بيرميسيون_دينيد_خطأ": "krira_augment.exceptions.PermissionDeniedError",
    "كريرا_اوجمينت_يكسيبتيونس_ترانسبورت_خطأ": "krira_augment.exceptions.TransportError",
    "كريرا_اوجمينت_يكسيبتيونس_سيرفير_خطأ": "krira_augment.exceptions.ServerError",
    "كريرا_اوجمينت_يكسيبتيونس_كريرا_اوجمينت_خطأ": "krira_augment.exceptions.KriraAugmentError",
    "كريرا_اوجمينت_يكسيبتيونس_معدل_حد_خطأ": "krira_augment.exceptions.RateLimitError",
}

KRIRA_AUGMENT_SDK_CONSTS = {
    "كريرا_اوجمينت_كلينت_USER_AGENT": "krira_augment.client.USER_AGENT",
    "كريرا_اوجمينت_كلينت_افتراضي_BASE_URL": "krira_augment.client.DEFAULT_BASE_URL",
    "كريرا_اوجمينت_كلينت_افتراضي_ريتريس": "krira_augment.client.DEFAULT_RETRIES",
    "كريرا_اوجمينت_كلينت_افتراضي_مهلة": "krira_augment.client.DEFAULT_TIMEOUT",
}

IMPORT_MODULES = ['krira_augment', 'krira_augment.client', 'krira_augment.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:krira_augment)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KRIRA_AUGMENT_SDK_HELP = [
    "# krira_augment_sdk - مكتبة krira_augment للغة APL",
]

_KRIRA_AUGMENT_SDK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _krira_augment_sdk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KRIRA_AUGMENT_SDK_CONSTS:
        return KRIRA_AUGMENT_SDK_CONSTS[word]
    if word in KRIRA_AUGMENT_SDK_FUNCS:
        return KRIRA_AUGMENT_SDK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KRIRA_AUGMENT_SDK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KRIRA_AUGMENT_SDK_TOKEN.sub(_krira_augment_sdk_replace, text)
