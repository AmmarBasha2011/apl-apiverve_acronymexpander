"""مولّد تلقائياً — مكتبة apiverve_acronymexpander لـ APL.

مكتبة apiverve_acronymexpander للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية apiverve_acronymexpander، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

APIVERVE_ACRONYMEXPANDER_FUNCS = {
    "ابيفيرف_اكرونيميكسباندير_ابي_كلينت_اكرونيميكسباندير_API_كلينت": "apiverve_acronymexpander.apiClient.AcronymexpanderAPIClient",
    "ابيفيرف_اكرونيميكسباندير_ابي_كلينت_اكرونيميكسباندير_API_كلينت_أغلق": "apiverve_acronymexpander.apiClient.AcronymexpanderAPIClient.close",
    "ابيفيرف_اكرونيميكسباندير_ابي_كلينت_اكرونيميكسباندير_API_كلينت_خطأ": "apiverve_acronymexpander.apiClient.AcronymexpanderAPIClientError",
    "ابيفيرف_اكرونيميكسباندير_ابي_كلينت_اكرونيميكسباندير_API_كلينت_يكسيكوت": "apiverve_acronymexpander.apiClient.AcronymexpanderAPIClient.execute",
    "ابيفيرف_اكرونيميكسباندير_ابي_كلينت_فاليداتيون_خطأ": "apiverve_acronymexpander.apiClient.ValidationError",
    "ابيفيرف_اكرونيميكسباندير_يكسيبتيونس_اكرونيميكسباندير_اكرونيم_يكسباندير_API_خطأ": "apiverve_acronymexpander.exceptions.AcronymexpanderAcronymExpanderAPIError",
}

APIVERVE_ACRONYMEXPANDER_CONSTS = {
}

IMPORT_MODULES = ['apiverve_acronymexpander', 'apiverve_acronymexpander.apiClient', 'apiverve_acronymexpander.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:apiverve_acronymexpander)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

APIVERVE_ACRONYMEXPANDER_HELP = [
    "# apiverve_acronymexpander - مكتبة apiverve_acronymexpander للغة APL",
]

_APIVERVE_ACRONYMEXPANDER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _apiverve_acronymexpander_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in APIVERVE_ACRONYMEXPANDER_CONSTS:
        return APIVERVE_ACRONYMEXPANDER_CONSTS[word]
    if word in APIVERVE_ACRONYMEXPANDER_FUNCS:
        return APIVERVE_ACRONYMEXPANDER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def APIVERVE_ACRONYMEXPANDER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _APIVERVE_ACRONYMEXPANDER_TOKEN.sub(_apiverve_acronymexpander_replace, text)
