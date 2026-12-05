"""مولّد تلقائياً — مكتبة mapclassify لـ APL.

مكتبة mapclassify للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mapclassify، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MAPCLASSIFY_FUNCS = {
    "مابكلاسيفي_بولينج_بوليد": "mapclassify.pooling.Pooled",
    "مابكلاسيفي_داتاسيتس_كاليمب_بيانات_حمّل": "mapclassify.datasets.calemp.data.load",
    "مابكلاسيفي_قيمة_حسب_الفا_ترونكات_كولورماب": "mapclassify.value_by_alpha.truncate_colormap",
    "مابكلاسيفي_قيمة_حسب_الفا_شيفت_كولورماب": "mapclassify.value_by_alpha.shift_colormap",
    "مابكلاسيفي_قيمة_حسب_الفا_فبا_تشوروبليث": "mapclassify.value_by_alpha.vba_choropleth",
    "مابكلاسيفي_كلاسيفيرس_K_كلاسيفيرس": "mapclassify.classifiers.KClassifiers",
    "مابكلاسيفي_كلاسيفيرس_أقصى_P": "mapclassify.classifiers.MaxP",
    "مابكلاسيفي_كلاسيفيرس_بريتي_بريكس": "mapclassify.classifiers.PrettyBreaks",
    "مابكلاسيفي_كلاسيفيرس_بوكس_بلوت": "mapclassify.classifiers.BoxPlot",
    "مابكلاسيفي_كلاسيفيرس_بوكس_بلوت_حدّث": "mapclassify.classifiers.BoxPlot.update",
    "مابكلاسيفي_كلاسيفيرس_بيرسينتيليس": "mapclassify.classifiers.Percentiles",
    "مابكلاسيفي_كلاسيفيرس_بيرسينتيليس_حدّث": "mapclassify.classifiers.Percentiles.update",
    "مابكلاسيفي_كلاسيفيرس_بين": "mapclassify.classifiers.bin",
    "مابكلاسيفي_كلاسيفيرس_بين_1_د": "mapclassify.classifiers.bin1d",
    "مابكلاسيفي_كلاسيفيرس_بين_C": "mapclassify.classifiers.binC",
    "مابكلاسيفي_كلاسيفيرس_جادف": "mapclassify.classifiers.gadf",
    "مابكلاسيفي_كلاسيفيرس_جينكس_كاسبال": "mapclassify.classifiers.JenksCaspall",
    "مابكلاسيفي_كلاسيفيرس_جينكس_كاسبال_سامبليد": "mapclassify.classifiers.JenksCaspallSampled",
    "مابكلاسيفي_كلاسيفيرس_جينكس_كاسبال_سامبليد_حدّث": "mapclassify.classifiers.JenksCaspallSampled.update",
    "مابكلاسيفي_كلاسيفيرس_جينكس_كاسبال_فورسيد": "mapclassify.classifiers.JenksCaspallForced",
    "مابكلاسيفي_كلاسيفيرس_حمّل_يكسامبل": "mapclassify.classifiers.load_example",
    "مابكلاسيفي_كلاسيفيرس_رأس_ذيل_بريكس": "mapclassify.classifiers.HeadTailBreaks",
    "مابكلاسيفي_كلاسيفيرس_رأس_ذيل_بريكس_2": "mapclassify.classifiers.head_tail_breaks",
    "مابكلاسيفي_كلاسيفيرس_ستد_متوسط": "mapclassify.classifiers.StdMean",
    "مابكلاسيفي_كلاسيفيرس_ستد_متوسط_حدّث": "mapclassify.classifiers.StdMean.update",
    "مابكلاسيفي_كلاسيفيرس_طبيعي_بريكس": "mapclassify.classifiers.NaturalBreaks",
    "مابكلاسيفي_كلاسيفيرس_طبيعي_بريكس_2": "mapclassify.classifiers.natural_breaks",
    "مابكلاسيفي_كلاسيفيرس_طبيعي_بريكس_حدّث": "mapclassify.classifiers.NaturalBreaks.update",
    "مابكلاسيفي_كلاسيفيرس_طبّق_كلاسيفير": "mapclassify.classifiers.MapClassifier",
    "مابكلاسيفي_كلاسيفيرس_طبّق_كلاسيفير_بلوت": "mapclassify.classifiers.MapClassifier.plot",
    "مابكلاسيفي_كلاسيفيرس_طبّق_كلاسيفير_بلوت_ليجيندجرام": "mapclassify.classifiers.MapClassifier.plot_legendgram",
    "مابكلاسيفي_كلاسيفيرس_طبّق_كلاسيفير_بلوت_هيستوجرام": "mapclassify.classifiers.MapClassifier.plot_histogram",
    "مابكلاسيفي_كلاسيفيرس_طبّق_كلاسيفير_تابل": "mapclassify.classifiers.MapClassifier.table",
    "مابكلاسيفي_كلاسيفيرس_طبّق_كلاسيفير_جد_بين": "mapclassify.classifiers.MapClassifier.find_bin",
    "مابكلاسيفي_كلاسيفيرس_طبّق_كلاسيفير_جلب_ادكم": "mapclassify.classifiers.MapClassifier.get_adcm",
    "مابكلاسيفي_كلاسيفيرس_طبّق_كلاسيفير_جلب_تس": "mapclassify.classifiers.MapClassifier.get_tss",
    "مابكلاسيفي_كلاسيفيرس_طبّق_كلاسيفير_جلب_جادف": "mapclassify.classifiers.MapClassifier.get_gadf",
    "مابكلاسيفي_كلاسيفيرس_طبّق_كلاسيفير_جلب_فمت": "mapclassify.classifiers.MapClassifier.get_fmt",
    "مابكلاسيفي_كلاسيفيرس_طبّق_كلاسيفير_جلب_ليجيند_كلاسيس": "mapclassify.classifiers.MapClassifier.get_legend_classes",
    "مابكلاسيفي_كلاسيفيرس_طبّق_كلاسيفير_حدّث": "mapclassify.classifiers.MapClassifier.update",
    "مابكلاسيفي_كلاسيفيرس_طبّق_كلاسيفير_ضبط_فمت": "mapclassify.classifiers.MapClassifier.set_fmt",
    "مابكلاسيفي_كلاسيفيرس_طبّق_كلاسيفير_ماك": "mapclassify.classifiers.MapClassifier.make",
    "مابكلاسيفي_كلاسيفيرس_فيشير_جينكس": "mapclassify.classifiers.FisherJenks",
    "مابكلاسيفي_كلاسيفيرس_فيشير_جينكس_سامبليد": "mapclassify.classifiers.FisherJenksSampled",
    "مابكلاسيفي_كلاسيفيرس_فيشير_جينكس_سامبليد_حدّث": "mapclassify.classifiers.FisherJenksSampled.update",
    "مابكلاسيفي_كلاسيفيرس_كوانتيل": "mapclassify.classifiers.quantile",
    "مابكلاسيفي_كلاسيفيرس_كوانتيليس": "mapclassify.classifiers.Quantiles",
    "مابكلاسيفي_كلاسيفيرس_ماكسيموم_بريكس": "mapclassify.classifiers.MaximumBreaks",
    "مابكلاسيفي_كلاسيفيرس_ماكسيموم_بريكس_حدّث": "mapclassify.classifiers.MaximumBreaks.update",
    "مابكلاسيفي_كلاسيفيرس_وسير_ديفينيد": "mapclassify.classifiers.UserDefined",
    "مابكلاسيفي_كلاسيفيرس_وسير_ديفينيد_بلوت": "mapclassify.classifiers.UserDefined.plot",
    "مابكلاسيفي_كلاسيفيرس_وسير_ديفينيد_حدّث": "mapclassify.classifiers.UserDefined.update",
    "مابكلاسيفي_كلاسيفيرس_يكوال_ينتيرفال": "mapclassify.classifiers.EqualInterval",
    "مابكلاسيفي_وتيل_جلب_كولور_اري": "mapclassify.util.get_color_array",
}

MAPCLASSIFY_CONSTS = {
    "مابكلاسيفي_قيمة_حسب_الفا_MPL_افيلابل": "mapclassify.value_by_alpha.MPL_AVAILABLE",
    "مابكلاسيفي_كلاسيفيرس_FMT": "mapclassify.classifiers.FMT",
    "مابكلاسيفي_كلاسيفيرس_HAS_NUMBA": "mapclassify.classifiers.HAS_NUMBA",
    "مابكلاسيفي_كلاسيفيرس_K": "mapclassify.classifiers.K",
    "مابكلاسيفي_كلاسيفيرس_سيدرانج": "mapclassify.classifiers.SEEDRANGE",
}

IMPORT_MODULES = ['mapclassify', 'mapclassify.classifiers', 'mapclassify.datasets.calemp.data', 'mapclassify.greedy', 'mapclassify.pooling', 'mapclassify.util', 'mapclassify.value_by_alpha']
IMPORT_CHECK = r"(?<![\w.])(?:mapclassify)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MAPCLASSIFY_HELP = [
    "# mapclassify - مكتبة mapclassify للغة APL",
]

_MAPCLASSIFY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mapclassify_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MAPCLASSIFY_CONSTS:
        return MAPCLASSIFY_CONSTS[word]
    if word in MAPCLASSIFY_FUNCS:
        return MAPCLASSIFY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MAPCLASSIFY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MAPCLASSIFY_TOKEN.sub(_mapclassify_replace, text)
