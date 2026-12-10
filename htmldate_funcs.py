"""مولّد تلقائياً — مكتبة htmldate لـ APL.

مكتبة htmldate للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية htmldate، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

HTMLDATE_FUNCS = {
    "هتملدات_فاليداتورس_بلاوسيبل_سنة_صفّي": "htmldate.validators.plausible_year_filter",
    "هتملدات_فاليداتورس_تشيك_تاريخ_ينبوت": "htmldate.validators.check_date_input",
    "هتملدات_فاليداتورس_تشيك_يكستراكتيد_ريفيرينك": "htmldate.validators.check_extracted_reference",
    "هتملدات_فاليداتورس_جلب_أدنى_تاريخ": "htmldate.validators.get_min_date",
    "هتملدات_فاليداتورس_جلب_أقصى_تاريخ": "htmldate.validators.get_max_date",
    "هتملدات_فاليداتورس_حدّث_ريفيرينك": "htmldate.validators.update_reference",
    "هتملدات_فاليداتورس_ريسيت_فاليداتور_كاتشيس": "htmldate.validators.reset_validator_caches",
    "هتملدات_فاليداتورس_فاليدات_اند_كونفيرت": "htmldate.validators.validate_and_convert",
    "هتملدات_فاليداتورس_كوريكت_سنة": "htmldate.validators.correct_year",
    "هتملدات_فاليداتورس_كومبار_قيم": "htmldate.validators.compare_values",
    "هتملدات_فاليداتورس_كونفيرت_تاريخ": "htmldate.validators.convert_date",
    "هتملدات_فاليداتورس_هل_فاليد_تاريخ": "htmldate.validators.is_valid_date",
    "هتملدات_كلي_بارس_ارجس": "htmldate.cli.parse_args",
    "هتملدات_كلي_بروسيس_ارجس": "htmldate.cli.process_args",
    "هتملدات_كلي_كلي_يكسامين": "htmldate.cli.cli_examine",
    "هتملدات_كلي_مين": "htmldate.cli.main",
    "هتملدات_كور_تاريخ_كانديداتيس": "htmldate.core.date_candidates",
    "هتملدات_كور_جد_تاريخ": "htmldate.core.find_date",
    "هتملدات_كور_سيرتش_باتيرن": "htmldate.core.search_pattern",
    "هتملدات_كور_سيرتش_باج": "htmldate.core.search_page",
    "هتملدات_كور_سيرتش_نورماليزيد": "htmldate.core.search_normalized",
    "هتملدات_كور_سيرياليز": "htmldate.core.serialize",
    "هتملدات_كور_سيليكت_كانديدات": "htmldate.core.select_candidate",
    "هتملدات_كور_كومبار_ريفيرينك": "htmldate.core.compare_reference",
    "هتملدات_كور_لوجسترينج": "htmldate.core.logstring",
    "هتملدات_كور_نورماليز_تو_كومب": "htmldate.core.normalize_two_comp",
    "هتملدات_كور_نورماليز_طابق": "htmldate.core.normalize_match",
    "هتملدات_كور_هل_تاريخ_كانديدات": "htmldate.core.is_date_candidate",
    "هتملدات_كور_يكسامين_ابر_يليمينتس": "htmldate.core.examine_abbr_elements",
    "هتملدات_كور_يكسامين_نص": "htmldate.core.examine_text",
    "هتملدات_كور_يكسامين_هيدير": "htmldate.core.examine_header",
    "هتملدات_كور_يكسامين_وقت_يليمينتس": "htmldate.core.examine_time_elements",
    "هتملدات_كور_يكسامين_يليمينتس": "htmldate.core.examine_elements",
    "هتملدات_كور_يملك_بلاوسيبل_كانديداتيس": "htmldate.core.has_plausible_candidates",
    "هتملدات_ميتا_ريسيت_كاتشيس": "htmldate.meta.reset_caches",
    "هتملدات_وتيلس_احذف_يف_اتاتشيد": "htmldate.utils.remove_if_attached",
    "هتملدات_وتيلس_تريم_نص": "htmldate.utils.trim_text",
    "هتملدات_وتيلس_حمّل_هتمل": "htmldate.utils.load_html",
    "هتملدات_وتيلس_ديتيكت_ينكودينج": "htmldate.utils.detect_encoding",
    "هتملدات_وتيلس_ديكود_ملف": "htmldate.utils.decode_file",
    "هتملدات_وتيلس_ريبير_فاولتي_هتمل": "htmldate.utils.repair_faulty_html",
    "هتملدات_وتيلس_فرومسترينج_بايتات": "htmldate.utils.fromstring_bytes",
    "هتملدات_وتيلس_فيتش_ورل": "htmldate.utils.fetch_url",
    "هتملدات_وتيلس_كلين_هتمل": "htmldate.utils.clean_html",
    "هتملدات_وتيلس_هل_دوبياوس_هتمل": "htmldate.utils.is_dubious_html",
    "هتملدات_وتيلس_هل_ورونج_دوكومينت": "htmldate.utils.is_wrong_document",
    "هتملدات_وتيلس_يسوتف_8": "htmldate.utils.isutf8",
    "هتملدات_وتيلس_يكستراكتور": "htmldate.utils.Extractor",
    "هتملدات_يكستراكتورس_باتيرن_سيرتش": "htmldate.extractors.pattern_search",
    "هتملدات_يكستراكتورس_تجاهل_ونوانتيد": "htmldate.extractors.discard_unwanted",
    "هتملدات_يكستراكتورس_تري_تاريخ_يكسبر_وبتس": "htmldate.extractors.try_date_expr_opts",
    "هتملدات_يكستراكتورس_تري_سواب_قيم": "htmldate.extractors.try_swap_values",
    "هتملدات_يكستراكتورس_جسون_سيرتش": "htmldate.extractors.json_search",
    "هتملدات_يكستراكتورس_ريجيكس_بارس": "htmldate.extractors.regex_parse",
    "هتملدات_يكستراكتورس_كوستوم_بارس": "htmldate.extractors.custom_parse",
    "هتملدات_يكستراكتورس_يديوسينكراسيس_سيرتش": "htmldate.extractors.idiosyncrasies_search",
    "هتملدات_يكستراكتورس_يكستراكت_ورل_تاريخ": "htmldate.extractors.extract_url_date",
    "هتملدات_يكستراكتورس_يكستيرنال_تاريخ_بارسير": "htmldate.extractors.external_date_parser",
    "هتملدات_يكستراكتورس_يمج_سيرتش": "htmldate.extractors.img_search",
    "هتملدات_يكستراكتورس_يملك_تاريخ_كوي": "htmldate.extractors.has_date_cue",
}

HTMLDATE_CONSTS = {
    "هتملدات_سيتينجس_CACHE_SIZE": "htmldate.settings.CACHE_SIZE",
    "هتملدات_سيتينجس_MAX_FILE_SIZE": "htmldate.settings.MAX_FILE_SIZE",
    "هتملدات_سيتينجس_MAX_بوسيبل_كانديداتيس": "htmldate.settings.MAX_POSSIBLE_CANDIDATES",
    "هتملدات_سيتينجس_MAX_سيجمينت_LEN": "htmldate.settings.MAX_SEGMENT_LEN",
    "هتملدات_سيتينجس_MIN_سيجمينت_LEN": "htmldate.settings.MIN_SEGMENT_LEN",
    "هتملدات_فاليداتورس_CACHE_SIZE": "htmldate.validators.CACHE_SIZE",
    "هتملدات_فاليداتورس_ريفيرينك_فورمات": "htmldate.validators.REFERENCE_FORMAT",
    "هتملدات_كور_DAY_RE": "htmldate.core.DAY_RE",
    "هتملدات_كور_MAX_بوسيبل_كانديداتيس": "htmldate.core.MAX_POSSIBLE_CANDIDATES",
    "هتملدات_كور_MAX_سيجمينت_LEN": "htmldate.core.MAX_SEGMENT_LEN",
    "هتملدات_كور_MIN_سيجمينت_LEN": "htmldate.core.MIN_SEGMENT_LEN",
    "هتملدات_كور_MONTH_RE": "htmldate.core.MONTH_RE",
    "هتملدات_كور_TIME_TZ_RE": "htmldate.core.TIME_TZ_RE",
    "هتملدات_كور_YEAR_RE": "htmldate.core.YEAR_RE",
    "هتملدات_كور_ريفيرينك_فورمات": "htmldate.core.REFERENCE_FORMAT",
    "هتملدات_وتيلس_MAX_FILE_SIZE": "htmldate.utils.MAX_FILE_SIZE",
    "هتملدات_يكستراكتورس_CACHE_SIZE": "htmldate.extractors.CACHE_SIZE",
    "هتملدات_يكستراكتورس_DAY_RE": "htmldate.extractors.DAY_RE",
    "هتملدات_يكستراكتورس_FAST_بريبيند": "htmldate.extractors.FAST_PREPEND",
    "هتملدات_يكستراكتورس_MAX_سيجمينت_LEN": "htmldate.extractors.MAX_SEGMENT_LEN",
    "هتملدات_يكستراكتورس_MONTH_RE": "htmldate.extractors.MONTH_RE",
    "هتملدات_يكستراكتورس_MONTH_WORD": "htmldate.extractors.MONTH_WORD",
    "هتملدات_يكستراكتورس_TIME_TZ_RE": "htmldate.extractors.TIME_TZ_RE",
    "هتملدات_يكستراكتورس_TYPE_تشيكينج": "htmldate.extractors.TYPE_CHECKING",
    "هتملدات_يكستراكتورس_YEAR_RE": "htmldate.extractors.YEAR_RE",
}

IMPORT_MODULES = ['htmldate', 'htmldate.cli', 'htmldate.core', 'htmldate.extractors', 'htmldate.meta', 'htmldate.settings', 'htmldate.utils', 'htmldate.validators']
IMPORT_CHECK = r"(?<![\w.])(?:htmldate)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

HTMLDATE_HELP = [
    "# htmldate - مكتبة htmldate للغة APL",
]

_HTMLDATE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _htmldate_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in HTMLDATE_CONSTS:
        return HTMLDATE_CONSTS[word]
    if word in HTMLDATE_FUNCS:
        return HTMLDATE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def HTMLDATE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _HTMLDATE_TOKEN.sub(_htmldate_replace, text)
