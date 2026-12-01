"""مولّد تلقائياً — مكتبة tinydb لـ APL.

قاعدة بيانات وثائق صغيرة.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tinydb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TINYDB_FUNCS = {
    "تايني_دي_بي_تابل_تابل": "tinydb.table.Table",
    "تايني_دي_بي_تابل_تابل_أدرج": "tinydb.table.Table.insert",
    "تايني_دي_بي_تابل_تابل_أدرج_مولتيبل": "tinydb.table.Table.insert_multiple",
    "تايني_دي_بي_تابل_تابل_احذف": "tinydb.table.Table.remove",
    "تايني_دي_بي_تابل_تابل_امسح_ذاكرة_مؤقتة": "tinydb.table.Table.clear_cache",
    "تايني_دي_بي_تابل_تابل_ترونكات": "tinydb.table.Table.truncate",
    "تايني_دي_بي_تابل_تابل_جلب": "tinydb.table.Table.get",
    "تايني_دي_بي_تابل_تابل_حدّث": "tinydb.table.Table.update",
    "تايني_دي_بي_تابل_تابل_حدّث_مولتيبل": "tinydb.table.Table.update_multiple",
    "تايني_دي_بي_تابل_تابل_سيرتش": "tinydb.table.Table.search",
    "تايني_دي_بي_تابل_تابل_عدد": "tinydb.table.Table.count",
    "تايني_دي_بي_تابل_تابل_كل": "tinydb.table.Table.all",
    "تايني_دي_بي_تابل_تابل_وبسيرت": "tinydb.table.Table.upsert",
    "تايني_دي_بي_تابل_تابل_يحتوي": "tinydb.table.Table.contains",
    "تايني_دي_بي_تابل_دوكومينت": "tinydb.table.Document",
    "تايني_دي_بي_داتاباس_تيني_DB": "tinydb.database.TinyDB",
    "تايني_دي_بي_داتاباس_تيني_DB_أسقط_تابل": "tinydb.database.TinyDB.drop_table",
    "تايني_دي_بي_داتاباس_تيني_DB_أسقط_تابليس": "tinydb.database.TinyDB.drop_tables",
    "تايني_دي_بي_داتاباس_تيني_DB_أغلق": "tinydb.database.TinyDB.close",
    "تايني_دي_بي_داتاباس_تيني_DB_تابل": "tinydb.database.TinyDB.table",
    "تايني_دي_بي_داتاباس_تيني_DB_تابليس": "tinydb.database.TinyDB.tables",
    "تايني_دي_بي_ستوراجيس_JSON_ستوراج": "tinydb.storages.JSONStorage",
    "تايني_دي_بي_ستوراجيس_JSON_ستوراج_أغلق": "tinydb.storages.JSONStorage.close",
    "تايني_دي_بي_ستوراجيس_JSON_ستوراج_اقرأ": "tinydb.storages.JSONStorage.read",
    "تايني_دي_بي_ستوراجيس_JSON_ستوراج_اكتب": "tinydb.storages.JSONStorage.write",
    "تايني_دي_بي_ستوراجيس_تاوتش": "tinydb.storages.touch",
    "تايني_دي_بي_ستوراجيس_ستوراج": "tinydb.storages.Storage",
    "تايني_دي_بي_ستوراجيس_ستوراج_أغلق": "tinydb.storages.Storage.close",
    "تايني_دي_بي_ستوراجيس_ستوراج_اقرأ": "tinydb.storages.Storage.read",
    "تايني_دي_بي_ستوراجيس_ستوراج_اكتب": "tinydb.storages.Storage.write",
    "تايني_دي_بي_ستوراجيس_ميموري_ستوراج": "tinydb.storages.MemoryStorage",
    "تايني_دي_بي_ستوراجيس_ميموري_ستوراج_اقرأ": "tinydb.storages.MemoryStorage.read",
    "تايني_دي_بي_ستوراجيس_ميموري_ستوراج_اكتب": "tinydb.storages.MemoryStorage.write",
    "تايني_دي_بي_كويريس_كويري": "tinydb.queries.Query",
    "تايني_دي_بي_كويريس_كويري_أي": "tinydb.queries.Query.any",
    "تايني_دي_بي_كويريس_كويري_تيست": "tinydb.queries.Query.test",
    "تايني_دي_بي_كويريس_كويري_سيرتش": "tinydb.queries.Query.search",
    "تايني_دي_بي_كويريس_كويري_طبّق": "tinydb.queries.Query.map",
    "تايني_دي_بي_كويريس_كويري_فراجمينت": "tinydb.queries.Query.fragment",
    "تايني_دي_بي_كويريس_كويري_كل": "tinydb.queries.Query.all",
    "تايني_دي_بي_كويريس_كويري_ليك": "tinydb.queries.QueryLike",
    "تايني_دي_بي_كويريس_كويري_مطابقات": "tinydb.queries.Query.matches",
    "تايني_دي_بي_كويريس_كويري_نوب": "tinydb.queries.Query.noop",
    "تايني_دي_بي_كويريس_كويري_واحد_من": "tinydb.queries.Query.one_of",
    "تايني_دي_بي_كويريس_كويري_يكسيستس": "tinydb.queries.Query.exists",
    "تايني_دي_بي_كويريس_كويري_ينستانك": "tinydb.queries.QueryInstance",
    "تايني_دي_بي_كويريس_كويري_ينستانك_هل_كاتشيبل": "tinydb.queries.QueryInstance.is_cacheable",
    "تايني_دي_بي_كويريس_هل_تسلسل": "tinydb.queries.is_sequence",
    "تايني_دي_بي_كويريس_وهير": "tinydb.queries.where",
    "تايني_دي_بي_ميبي_بلوجين_بلوجين": "tinydb.mypy_plugin.plugin",
    "تايني_دي_بي_ميبي_بلوجين_تيني_DB_بلوجين": "tinydb.mypy_plugin.TinyDBPlugin",
    "تايني_دي_بي_ميبي_بلوجين_تيني_DB_بلوجين_جلب_ديناميك_كلاس_هوك": "tinydb.mypy_plugin.TinyDBPlugin.get_dynamic_class_hook",
    "تايني_دي_بي_ميدليواريس_كاتشينج_ميدليوار": "tinydb.middlewares.CachingMiddleware",
    "تايني_دي_بي_ميدليواريس_كاتشينج_ميدليوار_أغلق": "tinydb.middlewares.CachingMiddleware.close",
    "تايني_دي_بي_ميدليواريس_كاتشينج_ميدليوار_اقرأ": "tinydb.middlewares.CachingMiddleware.read",
    "تايني_دي_بي_ميدليواريس_كاتشينج_ميدليوار_اكتب": "tinydb.middlewares.CachingMiddleware.write",
    "تايني_دي_بي_ميدليواريس_كاتشينج_ميدليوار_فلوش": "tinydb.middlewares.CachingMiddleware.flush",
    "تايني_دي_بي_ميدليواريس_ميدليوار": "tinydb.middlewares.Middleware",
    "تايني_دي_بي_وبيراتيونس_أضف": "tinydb.operations.add",
    "تايني_دي_بي_وبيراتيونس_احذف": "tinydb.operations.delete",
    "تايني_دي_بي_وبيراتيونس_ديكريمينت": "tinydb.operations.decrement",
    "تايني_دي_بي_وبيراتيونس_سوبتراكت": "tinydb.operations.subtract",
    "تايني_دي_بي_وبيراتيونس_ضبط": "tinydb.operations.set",
    "تايني_دي_بي_وبيراتيونس_ينكريمينت": "tinydb.operations.increment",
    "تايني_دي_بي_وتيلس_LRU_ذاكرة_مؤقتة": "tinydb.utils.LRUCache",
    "تايني_دي_بي_وتيلس_LRU_ذاكرة_مؤقتة_امسح": "tinydb.utils.LRUCache.clear",
    "تايني_دي_بي_وتيلس_LRU_ذاكرة_مؤقتة_جلب": "tinydb.utils.LRUCache.get",
    "تايني_دي_بي_وتيلس_LRU_ذاكرة_مؤقتة_ضبط": "tinydb.utils.LRUCache.set",
    "تايني_دي_بي_وتيلس_فروزين_قاموس": "tinydb.utils.FrozenDict",
    "تايني_دي_بي_وتيلس_فروزين_قاموس_اسحب": "tinydb.utils.FrozenDict.pop",
    "تايني_دي_بي_وتيلس_فروزين_قاموس_اسحب_عنصراً": "tinydb.utils.FrozenDict.popitem",
    "تايني_دي_بي_وتيلس_فروزين_قاموس_امسح": "tinydb.utils.FrozenDict.clear",
    "تايني_دي_بي_وتيلس_فروزين_قاموس_حدّث": "tinydb.utils.FrozenDict.update",
    "تايني_دي_بي_وتيلس_فروزين_قاموس_ضبط_افتراضي": "tinydb.utils.FrozenDict.setdefault",
    "تايني_دي_بي_وتيلس_فريز": "tinydb.utils.freeze",
    "تايني_دي_بي_وتيلس_ويث_تيبيهينت": "tinydb.utils.with_typehint",
}

TINYDB_CONSTS = {
    "تايني_دي_بي_ميدليواريس_كاتشينج_ميدليوار_WRITE_CACHE_SIZE": "tinydb.middlewares.CachingMiddleware.WRITE_CACHE_SIZE",
    "تايني_دي_بي_وتيلس_TYPE_تشيكينج": "tinydb.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['tinydb', 'tinydb.database', 'tinydb.middlewares', 'tinydb.mypy_plugin', 'tinydb.operations', 'tinydb.queries', 'tinydb.storages', 'tinydb.table', 'tinydb.utils']
IMPORT_CHECK = r"(?<![\w.])(?:tinydb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TINYDB_HELP = [
    "# tinydb - قاعدة بيانات وثائق صغيرة",
]

_TINYDB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tinydb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TINYDB_CONSTS:
        return TINYDB_CONSTS[word]
    if word in TINYDB_FUNCS:
        return TINYDB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TINYDB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TINYDB_TOKEN.sub(_tinydb_replace, text)
