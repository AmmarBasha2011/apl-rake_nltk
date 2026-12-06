"""مولّد تلقائياً — مكتبة rake_nltk لـ APL.

مكتبة rake_nltk للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rake_nltk، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RAKE_NLTK_FUNCS = {
    "راك_نلتك_راك_راك": "rake_nltk.rake.Rake",
    "راك_نلتك_راك_راك_جلب_رانكيد_فراسيس": "rake_nltk.rake.Rake.get_ranked_phrases",
    "راك_نلتك_راك_راك_جلب_رانكيد_فراسيس_ويث_سكوريس": "rake_nltk.rake.Rake.get_ranked_phrases_with_scores",
    "راك_نلتك_راك_راك_جلب_كلمة_ديجريس": "rake_nltk.rake.Rake.get_word_degrees",
    "راك_نلتك_راك_راك_جلب_كلمة_فريكوينسي_ديستريبوتيون": "rake_nltk.rake.Rake.get_word_frequency_distribution",
    "راك_نلتك_راك_راك_يكستراكت_كيوردس_فروم_سينتينسيس": "rake_nltk.rake.Rake.extract_keywords_from_sentences",
    "راك_نلتك_راك_راك_يكستراكت_كيوردس_فروم_نص": "rake_nltk.rake.Rake.extract_keywords_from_text",
    "راك_نلتك_راك_متري": "rake_nltk.rake.Metric",
}

RAKE_NLTK_CONSTS = {
}

IMPORT_MODULES = ['rake_nltk', 'rake_nltk.rake']
IMPORT_CHECK = r"(?<![\w.])(?:rake_nltk)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RAKE_NLTK_HELP = [
    "# rake_nltk - مكتبة rake_nltk للغة APL",
]

_RAKE_NLTK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rake_nltk_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RAKE_NLTK_CONSTS:
        return RAKE_NLTK_CONSTS[word]
    if word in RAKE_NLTK_FUNCS:
        return RAKE_NLTK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RAKE_NLTK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RAKE_NLTK_TOKEN.sub(_rake_nltk_replace, text)
