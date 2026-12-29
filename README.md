Last updated: 2026-12-10

# مكتبة htmldate للغة APL

مكتبة htmldate للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `htmldate`.

## التثبيت

```
عمار مكتبة تحميل htmldate
```

أو من داخل مشروعك:

```apl
استورد htmldate
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `htmldate`، فلازم تكون متسطبة:

```
pip install htmldate
```

## الكلمات اللي بتضيفها

**85 عنصراً عربياً** (الدوال: 60، الثوابت: 25).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `هتملدات_فاليداتورس_بلاوسيبل_سنة_صفّي` | `htmldate.validators.plausible_year_filter` | دالة |
| `هتملدات_فاليداتورس_تشيك_تاريخ_ينبوت` | `htmldate.validators.check_date_input` | دالة |
| `هتملدات_فاليداتورس_تشيك_يكستراكتيد_ريفيرينك` | `htmldate.validators.check_extracted_reference` | دالة |
| `هتملدات_فاليداتورس_جلب_أدنى_تاريخ` | `htmldate.validators.get_min_date` | دالة |
| `هتملدات_فاليداتورس_جلب_أقصى_تاريخ` | `htmldate.validators.get_max_date` | دالة |
| `هتملدات_فاليداتورس_حدّث_ريفيرينك` | `htmldate.validators.update_reference` | دالة |
| `هتملدات_فاليداتورس_ريسيت_فاليداتور_كاتشيس` | `htmldate.validators.reset_validator_caches` | دالة |
| `هتملدات_فاليداتورس_فاليدات_اند_كونفيرت` | `htmldate.validators.validate_and_convert` | دالة |
| `هتملدات_فاليداتورس_كوريكت_سنة` | `htmldate.validators.correct_year` | دالة |
| `هتملدات_فاليداتورس_كومبار_قيم` | `htmldate.validators.compare_values` | دالة |
| `هتملدات_فاليداتورس_كونفيرت_تاريخ` | `htmldate.validators.convert_date` | دالة |
| `هتملدات_فاليداتورس_هل_فاليد_تاريخ` | `htmldate.validators.is_valid_date` | دالة |
| `هتملدات_كلي_بارس_ارجس` | `htmldate.cli.parse_args` | دالة |
| `هتملدات_كلي_بروسيس_ارجس` | `htmldate.cli.process_args` | دالة |
| `هتملدات_كلي_كلي_يكسامين` | `htmldate.cli.cli_examine` | دالة |
| `هتملدات_كلي_مين` | `htmldate.cli.main` | دالة |
| `هتملدات_كور_تاريخ_كانديداتيس` | `htmldate.core.date_candidates` | دالة |
| `هتملدات_كور_جد_تاريخ` | `htmldate.core.find_date` | دالة |
| `هتملدات_كور_سيرتش_باتيرن` | `htmldate.core.search_pattern` | دالة |
| `هتملدات_كور_سيرتش_باج` | `htmldate.core.search_page` | دالة |
| `هتملدات_كور_سيرتش_نورماليزيد` | `htmldate.core.search_normalized` | دالة |
| `هتملدات_كور_سيرياليز` | `htmldate.core.serialize` | دالة |
| `هتملدات_كور_سيليكت_كانديدات` | `htmldate.core.select_candidate` | دالة |
| `هتملدات_كور_كومبار_ريفيرينك` | `htmldate.core.compare_reference` | دالة |
| `هتملدات_كور_لوجسترينج` | `htmldate.core.logstring` | دالة |
| `هتملدات_كور_نورماليز_تو_كومب` | `htmldate.core.normalize_two_comp` | دالة |
| `هتملدات_كور_نورماليز_طابق` | `htmldate.core.normalize_match` | دالة |
| `هتملدات_كور_هل_تاريخ_كانديدات` | `htmldate.core.is_date_candidate` | دالة |
| `هتملدات_كور_يكسامين_ابر_يليمينتس` | `htmldate.core.examine_abbr_elements` | دالة |
| `هتملدات_كور_يكسامين_نص` | `htmldate.core.examine_text` | دالة |
| `هتملدات_كور_يكسامين_هيدير` | `htmldate.core.examine_header` | دالة |
| `هتملدات_كور_يكسامين_وقت_يليمينتس` | `htmldate.core.examine_time_elements` | دالة |
| `هتملدات_كور_يكسامين_يليمينتس` | `htmldate.core.examine_elements` | دالة |
| `هتملدات_كور_يملك_بلاوسيبل_كانديداتيس` | `htmldate.core.has_plausible_candidates` | دالة |
| `هتملدات_ميتا_ريسيت_كاتشيس` | `htmldate.meta.reset_caches` | دالة |
| `هتملدات_وتيلس_احذف_يف_اتاتشيد` | `htmldate.utils.remove_if_attached` | دالة |
| `هتملدات_وتيلس_تريم_نص` | `htmldate.utils.trim_text` | دالة |
| `هتملدات_وتيلس_حمّل_هتمل` | `htmldate.utils.load_html` | دالة |
| `هتملدات_وتيلس_ديتيكت_ينكودينج` | `htmldate.utils.detect_encoding` | دالة |
| `هتملدات_وتيلس_ديكود_ملف` | `htmldate.utils.decode_file` | دالة |
| `هتملدات_وتيلس_ريبير_فاولتي_هتمل` | `htmldate.utils.repair_faulty_html` | دالة |
| `هتملدات_وتيلس_فرومسترينج_بايتات` | `htmldate.utils.fromstring_bytes` | دالة |
| `هتملدات_وتيلس_فيتش_ورل` | `htmldate.utils.fetch_url` | دالة |
| `هتملدات_وتيلس_كلين_هتمل` | `htmldate.utils.clean_html` | دالة |
| `هتملدات_وتيلس_هل_دوبياوس_هتمل` | `htmldate.utils.is_dubious_html` | دالة |
| `هتملدات_وتيلس_هل_ورونج_دوكومينت` | `htmldate.utils.is_wrong_document` | دالة |
| `هتملدات_وتيلس_يسوتف_8` | `htmldate.utils.isutf8` | دالة |
| `هتملدات_وتيلس_يكستراكتور` | `htmldate.utils.Extractor` | دالة |
| `هتملدات_يكستراكتورس_باتيرن_سيرتش` | `htmldate.extractors.pattern_search` | دالة |
| `هتملدات_يكستراكتورس_تجاهل_ونوانتيد` | `htmldate.extractors.discard_unwanted` | دالة |
| `هتملدات_يكستراكتورس_تري_تاريخ_يكسبر_وبتس` | `htmldate.extractors.try_date_expr_opts` | دالة |
| `هتملدات_يكستراكتورس_تري_سواب_قيم` | `htmldate.extractors.try_swap_values` | دالة |
| `هتملدات_يكستراكتورس_جسون_سيرتش` | `htmldate.extractors.json_search` | دالة |
| `هتملدات_يكستراكتورس_ريجيكس_بارس` | `htmldate.extractors.regex_parse` | دالة |
| `هتملدات_يكستراكتورس_كوستوم_بارس` | `htmldate.extractors.custom_parse` | دالة |
| `هتملدات_يكستراكتورس_يديوسينكراسيس_سيرتش` | `htmldate.extractors.idiosyncrasies_search` | دالة |
| `هتملدات_يكستراكتورس_يكستراكت_ورل_تاريخ` | `htmldate.extractors.extract_url_date` | دالة |
| `هتملدات_يكستراكتورس_يكستيرنال_تاريخ_بارسير` | `htmldate.extractors.external_date_parser` | دالة |
| `هتملدات_يكستراكتورس_يمج_سيرتش` | `htmldate.extractors.img_search` | دالة |
| `هتملدات_يكستراكتورس_يملك_تاريخ_كوي` | `htmldate.extractors.has_date_cue` | دالة |
| `هتملدات_سيتينجس_CACHE_SIZE` | `htmldate.settings.CACHE_SIZE` | ثابت |
| `هتملدات_سيتينجس_MAX_FILE_SIZE` | `htmldate.settings.MAX_FILE_SIZE` | ثابت |
| `هتملدات_سيتينجس_MAX_بوسيبل_كانديداتيس` | `htmldate.settings.MAX_POSSIBLE_CANDIDATES` | ثابت |
| `هتملدات_سيتينجس_MAX_سيجمينت_LEN` | `htmldate.settings.MAX_SEGMENT_LEN` | ثابت |
| `هتملدات_سيتينجس_MIN_سيجمينت_LEN` | `htmldate.settings.MIN_SEGMENT_LEN` | ثابت |
| `هتملدات_فاليداتورس_CACHE_SIZE` | `htmldate.validators.CACHE_SIZE` | ثابت |
| `هتملدات_فاليداتورس_ريفيرينك_فورمات` | `htmldate.validators.REFERENCE_FORMAT` | ثابت |
| `هتملدات_كور_DAY_RE` | `htmldate.core.DAY_RE` | ثابت |
| `هتملدات_كور_MAX_بوسيبل_كانديداتيس` | `htmldate.core.MAX_POSSIBLE_CANDIDATES` | ثابت |
| `هتملدات_كور_MAX_سيجمينت_LEN` | `htmldate.core.MAX_SEGMENT_LEN` | ثابت |
| `هتملدات_كور_MIN_سيجمينت_LEN` | `htmldate.core.MIN_SEGMENT_LEN` | ثابت |
| `هتملدات_كور_MONTH_RE` | `htmldate.core.MONTH_RE` | ثابت |
| `هتملدات_كور_TIME_TZ_RE` | `htmldate.core.TIME_TZ_RE` | ثابت |
| `هتملدات_كور_YEAR_RE` | `htmldate.core.YEAR_RE` | ثابت |
| `هتملدات_كور_ريفيرينك_فورمات` | `htmldate.core.REFERENCE_FORMAT` | ثابت |
| `هتملدات_وتيلس_MAX_FILE_SIZE` | `htmldate.utils.MAX_FILE_SIZE` | ثابت |
| `هتملدات_يكستراكتورس_CACHE_SIZE` | `htmldate.extractors.CACHE_SIZE` | ثابت |
| `هتملدات_يكستراكتورس_DAY_RE` | `htmldate.extractors.DAY_RE` | ثابت |
| `هتملدات_يكستراكتورس_FAST_بريبيند` | `htmldate.extractors.FAST_PREPEND` | ثابت |
| `هتملدات_يكستراكتورس_MAX_سيجمينت_LEN` | `htmldate.extractors.MAX_SEGMENT_LEN` | ثابت |
| `هتملدات_يكستراكتورس_MONTH_RE` | `htmldate.extractors.MONTH_RE` | ثابت |
| `هتملدات_يكستراكتورس_MONTH_WORD` | `htmldate.extractors.MONTH_WORD` | ثابت |
| `هتملدات_يكستراكتورس_TIME_TZ_RE` | `htmldate.extractors.TIME_TZ_RE` | ثابت |
| `هتملدات_يكستراكتورس_TYPE_تشيكينج` | `htmldate.extractors.TYPE_CHECKING` | ثابت |
| `هتملدات_يكستراكتورس_YEAR_RE` | `htmldate.extractors.YEAR_RE` | ثابت |
