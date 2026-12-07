"""مولّد تلقائياً — مكتبة pytest_alembic لـ APL.

مكتبة pytest_alembic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_alembic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_ALEMBIC_FUNCS = {
    "بيتيست_اليمبيك_إعداد_إعداد": "pytest_alembic.config.Config",
    "بيتيست_اليمبيك_إعداد_إعداد_فروم_راو_إعداد": "pytest_alembic.config.Config.from_raw_config",
    "بيتيست_اليمبيك_إعداد_إعداد_ماك_اليمبيك_إعداد": "pytest_alembic.config.Config.make_alembic_config",
    "بيتيست_اليمبيك_إعداد_دوبليكات_اليمبيك_إعداد": "pytest_alembic.config.duplicate_alembic_config",
    "بيتيست_اليمبيك_بلوجين_بلوجين_بارس_تيست_ناميس": "pytest_alembic.plugin.plugin.parse_test_names",
    "بيتيست_اليمبيك_بلوجين_بلوجين_بيتيست_اليمبيك_بلوجين": "pytest_alembic.plugin.plugin.PytestAlembicPlugin",
    "بيتيست_اليمبيك_بلوجين_بلوجين_بيتيست_اليمبيك_بلوجين_بيتيست_كوليكت_ملف": "pytest_alembic.plugin.plugin.PytestAlembicPlugin.pytest_collect_file",
    "بيتيست_اليمبيك_بلوجين_بلوجين_بيتيست_اليمبيك_بلوجين_بيتيست_يتيمكوليكتيد": "pytest_alembic.plugin.plugin.PytestAlembicPlugin.pytest_itemcollected",
    "بيتيست_اليمبيك_بلوجين_بلوجين_بيتيست_اليمبيك_بلوجين_شاولد_ريجيستير": "pytest_alembic.plugin.plugin.PytestAlembicPlugin.should_register",
    "بيتيست_اليمبيك_بلوجين_بلوجين_بيتيست_اليمبيك_تيست": "pytest_alembic.plugin.plugin.PytestAlembicTest",
    "بيتيست_اليمبيك_بلوجين_بلوجين_بيتيست_اليمبيك_عنصر": "pytest_alembic.plugin.plugin.PytestAlembicItem",
    "بيتيست_اليمبيك_بلوجين_بلوجين_بيتيست_اليمبيك_عنصر_ريبورتينفو": "pytest_alembic.plugin.plugin.PytestAlembicItem.reportinfo",
    "بيتيست_اليمبيك_بلوجين_بلوجين_تيست_كوليكتور": "pytest_alembic.plugin.plugin.TestCollector",
    "بيتيست_اليمبيك_بلوجين_بلوجين_تيست_كوليكتور_كوليكت": "pytest_alembic.plugin.plugin.TestCollector.collect",
    "بيتيست_اليمبيك_بلوجين_بلوجين_خيار_ريسولفير": "pytest_alembic.plugin.plugin.OptionResolver",
    "بيتيست_اليمبيك_بلوجين_بلوجين_خيار_ريسولفير_استثناء": "pytest_alembic.plugin.plugin.OptionResolver.exclude",
    "بيتيست_اليمبيك_بلوجين_بلوجين_خيار_ريسولفير_تضمين": "pytest_alembic.plugin.plugin.OptionResolver.include",
    "بيتيست_اليمبيك_بلوجين_بلوجين_خيار_ريسولفير_تضمين_يكسبيريمينتال": "pytest_alembic.plugin.plugin.OptionResolver.include_experimental",
    "بيتيست_اليمبيك_بلوجين_بلوجين_خيار_ريسولفير_تيستس": "pytest_alembic.plugin.plugin.OptionResolver.tests",
    "بيتيست_اليمبيك_بلوجين_بلوجين_خيار_ريسولفير_كوليكت_تيست_ديفينيتيونس": "pytest_alembic.plugin.plugin.OptionResolver.collect_test_definitions",
    "بيتيست_اليمبيك_بلوجين_بلوجين_خيار_ريسولفير_مرتب_تيستس": "pytest_alembic.plugin.plugin.OptionResolver.sorted_tests",
    "بيتيست_اليمبيك_بلوجين_خطأ_اليمبيك_تيست_فيلور": "pytest_alembic.plugin.error.AlembicTestFailure",
    "بيتيست_اليمبيك_بلوجين_خطأ_اليمبيك_تيست_فيلور_فورمات_كونتيكست": "pytest_alembic.plugin.error.AlembicTestFailure.format_context",
    "بيتيست_اليمبيك_بلوجين_فيكستوريس_إنشاء_اليمبيك_فيكستور": "pytest_alembic.plugin.fixtures.create_alembic_fixture",
    "بيتيست_اليمبيك_بلوجين_هوكس_بيتيست_ادوبتيون": "pytest_alembic.plugin.hooks.pytest_addoption",
    "بيتيست_اليمبيك_بلوجين_هوكس_بيتيست_سيسيونستارت": "pytest_alembic.plugin.hooks.pytest_sessionstart",
    "بيتيست_اليمبيك_بلوجين_هوكس_بيتيست_كونفيجور": "pytest_alembic.plugin.hooks.pytest_configure",
    "بيتيست_اليمبيك_ريفيسيون_بيانات_ريفيسيون_بيانات": "pytest_alembic.revision_data.RevisionData",
    "بيتيست_اليمبيك_ريفيسيون_بيانات_ريفيسيون_بيانات_جلب": "pytest_alembic.revision_data.RevisionData.get",
    "بيتيست_اليمبيك_ريفيسيون_بيانات_ريفيسيون_بيانات_جلب_عند": "pytest_alembic.revision_data.RevisionData.get_at",
    "بيتيست_اليمبيك_ريفيسيون_بيانات_ريفيسيون_بيانات_جلب_قبل": "pytest_alembic.revision_data.RevisionData.get_before",
    "بيتيست_اليمبيك_ريفيسيون_بيانات_ريفيسيون_بيانات_فروم_إعداد": "pytest_alembic.revision_data.RevisionData.from_config",
    "بيتيست_اليمبيك_ريفيسيون_بيانات_ريفيسيون_سبيك": "pytest_alembic.revision_data.RevisionSpec",
    "بيتيست_اليمبيك_ريفيسيون_بيانات_ريفيسيون_سبيك_بارس": "pytest_alembic.revision_data.RevisionSpec.parse",
    "بيتيست_اليمبيك_ريفيسيون_بيانات_ريفيسيون_سبيك_جلب": "pytest_alembic.revision_data.RevisionSpec.get",
    "بيتيست_اليمبيك_هيستوري_اليمبيك_هيستوري": "pytest_alembic.history.AlembicHistory",
    "بيتيست_اليمبيك_هيستوري_اليمبيك_هيستوري_التالي_ريفيسيون": "pytest_alembic.history.AlembicHistory.next_revision",
    "بيتيست_اليمبيك_هيستوري_اليمبيك_هيستوري_بارس": "pytest_alembic.history.AlembicHistory.parse",
    "بيتيست_اليمبيك_هيستوري_اليمبيك_هيستوري_بريفياوس_ريفيسيون": "pytest_alembic.history.AlembicHistory.previous_revision",
    "بيتيست_اليمبيك_هيستوري_اليمبيك_هيستوري_ريفيسيون_مدى": "pytest_alembic.history.AlembicHistory.revision_range",
    "بيتيست_اليمبيك_هيستوري_اليمبيك_هيستوري_ريفيسيون_نافذة": "pytest_alembic.history.AlembicHistory.revision_window",
    "بيتيست_اليمبيك_هيستوري_اليمبيك_هيستوري_فاليدات_ريفيسيون": "pytest_alembic.history.AlembicHistory.validate_revision",
    "بيتيست_اليمبيك_يكسيكوتور_كوماند_يكسيكوتور": "pytest_alembic.executor.CommandExecutor",
    "بيتيست_اليمبيك_يكسيكوتور_كوماند_يكسيكوتور_دونجراد": "pytest_alembic.executor.CommandExecutor.downgrade",
    "بيتيست_اليمبيك_يكسيكوتور_كوماند_يكسيكوتور_ستامب": "pytest_alembic.executor.CommandExecutor.stamp",
    "بيتيست_اليمبيك_يكسيكوتور_كوماند_يكسيكوتور_شغّل_كوماند": "pytest_alembic.executor.CommandExecutor.run_command",
    "بيتيست_اليمبيك_يكسيكوتور_كوماند_يكسيكوتور_فروم_إعداد": "pytest_alembic.executor.CommandExecutor.from_config",
    "بيتيست_اليمبيك_يكسيكوتور_كوماند_يكسيكوتور_كونفيجور": "pytest_alembic.executor.CommandExecutor.configure",
    "بيتيست_اليمبيك_يكسيكوتور_كوماند_يكسيكوتور_هيدس": "pytest_alembic.executor.CommandExecutor.heads",
    "بيتيست_اليمبيك_يكسيكوتور_كوماند_يكسيكوتور_وبجراد": "pytest_alembic.executor.CommandExecutor.upgrade",
    "بيتيست_اليمبيك_يكسيكوتور_كوماند_يكسيكوتور_يكسيكوت_فن": "pytest_alembic.executor.CommandExecutor.execute_fn",
    "بيتيست_اليمبيك_يكسيكوتور_كونيكتيون_يكسيكوتور": "pytest_alembic.executor.ConnectionExecutor",
    "بيتيست_اليمبيك_يكسيكوتور_كونيكتيون_يكسيكوتور_تابل": "pytest_alembic.executor.ConnectionExecutor.table",
    "بيتيست_اليمبيك_يكسيكوتور_كونيكتيون_يكسيكوتور_تابل_أدرج": "pytest_alembic.executor.ConnectionExecutor.table_insert",
    "بيتيست_اليمبيك_يكسيكوتور_كونيكتيون_يكسيكوتور_شغّل_تاسك": "pytest_alembic.executor.ConnectionExecutor.run_task",
    "بيتيست_اليمبيك_يكسيكوتور_كونيكتيون_يكسيكوتور_ميتاداتا": "pytest_alembic.executor.ConnectionExecutor.metadata",
}

PYTEST_ALEMBIC_CONSTS = {
    "بيتيست_اليمبيك_إعداد_TYPE_تشيكينج": "pytest_alembic.config.TYPE_CHECKING",
    "بيتيست_اليمبيك_ريفيسيون_بيانات_TYPE_تشيكينج": "pytest_alembic.revision_data.TYPE_CHECKING",
    "بيتيست_اليمبيك_يكسيكوتور_TYPE_تشيكينج": "pytest_alembic.executor.TYPE_CHECKING",
}

IMPORT_MODULES = ['pytest_alembic', 'pytest_alembic.config', 'pytest_alembic.executor', 'pytest_alembic.history', 'pytest_alembic.plugin.error', 'pytest_alembic.plugin.fixtures', 'pytest_alembic.plugin.hooks', 'pytest_alembic.plugin.plugin', 'pytest_alembic.revision_data', 'pytest_alembic.runner']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_alembic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_ALEMBIC_HELP = [
    "# pytest_alembic - مكتبة pytest_alembic للغة APL",
]

_PYTEST_ALEMBIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_alembic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_ALEMBIC_CONSTS:
        return PYTEST_ALEMBIC_CONSTS[word]
    if word in PYTEST_ALEMBIC_FUNCS:
        return PYTEST_ALEMBIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_ALEMBIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_ALEMBIC_TOKEN.sub(_pytest_alembic_replace, text)
