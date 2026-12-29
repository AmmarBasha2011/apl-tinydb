Last updated: 2026-12-01

# مكتبة tinydb للغة APL

قاعدة بيانات وثائق صغيرة. كلمات عربية للغة APL تلف حزمة Python الحقيقية `tinydb`.

## التثبيت

```
عمار مكتبة تحميل tinydb
```

أو من داخل مشروعك:

```apl
استورد tinydb
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `tinydb`، فلازم تكون متسطبة:

```
pip install tinydb
```

## الكلمات اللي بتضيفها

**78 عنصراً عربياً** (الدوال: 76، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `تايني_دي_بي_تابل_تابل` | `tinydb.table.Table` | دالة |
| `تايني_دي_بي_تابل_تابل_أدرج` | `tinydb.table.Table.insert` | دالة |
| `تايني_دي_بي_تابل_تابل_أدرج_مولتيبل` | `tinydb.table.Table.insert_multiple` | دالة |
| `تايني_دي_بي_تابل_تابل_احذف` | `tinydb.table.Table.remove` | دالة |
| `تايني_دي_بي_تابل_تابل_امسح_ذاكرة_مؤقتة` | `tinydb.table.Table.clear_cache` | دالة |
| `تايني_دي_بي_تابل_تابل_ترونكات` | `tinydb.table.Table.truncate` | دالة |
| `تايني_دي_بي_تابل_تابل_جلب` | `tinydb.table.Table.get` | دالة |
| `تايني_دي_بي_تابل_تابل_حدّث` | `tinydb.table.Table.update` | دالة |
| `تايني_دي_بي_تابل_تابل_حدّث_مولتيبل` | `tinydb.table.Table.update_multiple` | دالة |
| `تايني_دي_بي_تابل_تابل_سيرتش` | `tinydb.table.Table.search` | دالة |
| `تايني_دي_بي_تابل_تابل_عدد` | `tinydb.table.Table.count` | دالة |
| `تايني_دي_بي_تابل_تابل_كل` | `tinydb.table.Table.all` | دالة |
| `تايني_دي_بي_تابل_تابل_وبسيرت` | `tinydb.table.Table.upsert` | دالة |
| `تايني_دي_بي_تابل_تابل_يحتوي` | `tinydb.table.Table.contains` | دالة |
| `تايني_دي_بي_تابل_دوكومينت` | `tinydb.table.Document` | دالة |
| `تايني_دي_بي_داتاباس_تيني_DB` | `tinydb.database.TinyDB` | دالة |
| `تايني_دي_بي_داتاباس_تيني_DB_أسقط_تابل` | `tinydb.database.TinyDB.drop_table` | دالة |
| `تايني_دي_بي_داتاباس_تيني_DB_أسقط_تابليس` | `tinydb.database.TinyDB.drop_tables` | دالة |
| `تايني_دي_بي_داتاباس_تيني_DB_أغلق` | `tinydb.database.TinyDB.close` | دالة |
| `تايني_دي_بي_داتاباس_تيني_DB_تابل` | `tinydb.database.TinyDB.table` | دالة |
| `تايني_دي_بي_داتاباس_تيني_DB_تابليس` | `tinydb.database.TinyDB.tables` | دالة |
| `تايني_دي_بي_ستوراجيس_JSON_ستوراج` | `tinydb.storages.JSONStorage` | دالة |
| `تايني_دي_بي_ستوراجيس_JSON_ستوراج_أغلق` | `tinydb.storages.JSONStorage.close` | دالة |
| `تايني_دي_بي_ستوراجيس_JSON_ستوراج_اقرأ` | `tinydb.storages.JSONStorage.read` | دالة |
| `تايني_دي_بي_ستوراجيس_JSON_ستوراج_اكتب` | `tinydb.storages.JSONStorage.write` | دالة |
| `تايني_دي_بي_ستوراجيس_تاوتش` | `tinydb.storages.touch` | دالة |
| `تايني_دي_بي_ستوراجيس_ستوراج` | `tinydb.storages.Storage` | دالة |
| `تايني_دي_بي_ستوراجيس_ستوراج_أغلق` | `tinydb.storages.Storage.close` | دالة |
| `تايني_دي_بي_ستوراجيس_ستوراج_اقرأ` | `tinydb.storages.Storage.read` | دالة |
| `تايني_دي_بي_ستوراجيس_ستوراج_اكتب` | `tinydb.storages.Storage.write` | دالة |
| `تايني_دي_بي_ستوراجيس_ميموري_ستوراج` | `tinydb.storages.MemoryStorage` | دالة |
| `تايني_دي_بي_ستوراجيس_ميموري_ستوراج_اقرأ` | `tinydb.storages.MemoryStorage.read` | دالة |
| `تايني_دي_بي_ستوراجيس_ميموري_ستوراج_اكتب` | `tinydb.storages.MemoryStorage.write` | دالة |
| `تايني_دي_بي_كويريس_كويري` | `tinydb.queries.Query` | دالة |
| `تايني_دي_بي_كويريس_كويري_أي` | `tinydb.queries.Query.any` | دالة |
| `تايني_دي_بي_كويريس_كويري_تيست` | `tinydb.queries.Query.test` | دالة |
| `تايني_دي_بي_كويريس_كويري_سيرتش` | `tinydb.queries.Query.search` | دالة |
| `تايني_دي_بي_كويريس_كويري_طبّق` | `tinydb.queries.Query.map` | دالة |
| `تايني_دي_بي_كويريس_كويري_فراجمينت` | `tinydb.queries.Query.fragment` | دالة |
| `تايني_دي_بي_كويريس_كويري_كل` | `tinydb.queries.Query.all` | دالة |
| `تايني_دي_بي_كويريس_كويري_ليك` | `tinydb.queries.QueryLike` | دالة |
| `تايني_دي_بي_كويريس_كويري_مطابقات` | `tinydb.queries.Query.matches` | دالة |
| `تايني_دي_بي_كويريس_كويري_نوب` | `tinydb.queries.Query.noop` | دالة |
| `تايني_دي_بي_كويريس_كويري_واحد_من` | `tinydb.queries.Query.one_of` | دالة |
| `تايني_دي_بي_كويريس_كويري_يكسيستس` | `tinydb.queries.Query.exists` | دالة |
| `تايني_دي_بي_كويريس_كويري_ينستانك` | `tinydb.queries.QueryInstance` | دالة |
| `تايني_دي_بي_كويريس_كويري_ينستانك_هل_كاتشيبل` | `tinydb.queries.QueryInstance.is_cacheable` | دالة |
| `تايني_دي_بي_كويريس_هل_تسلسل` | `tinydb.queries.is_sequence` | دالة |
| `تايني_دي_بي_كويريس_وهير` | `tinydb.queries.where` | دالة |
| `تايني_دي_بي_ميبي_بلوجين_بلوجين` | `tinydb.mypy_plugin.plugin` | دالة |
| `تايني_دي_بي_ميبي_بلوجين_تيني_DB_بلوجين` | `tinydb.mypy_plugin.TinyDBPlugin` | دالة |
| `تايني_دي_بي_ميبي_بلوجين_تيني_DB_بلوجين_جلب_ديناميك_كلاس_هوك` | `tinydb.mypy_plugin.TinyDBPlugin.get_dynamic_class_hook` | دالة |
| `تايني_دي_بي_ميدليواريس_كاتشينج_ميدليوار` | `tinydb.middlewares.CachingMiddleware` | دالة |
| `تايني_دي_بي_ميدليواريس_كاتشينج_ميدليوار_أغلق` | `tinydb.middlewares.CachingMiddleware.close` | دالة |
| `تايني_دي_بي_ميدليواريس_كاتشينج_ميدليوار_اقرأ` | `tinydb.middlewares.CachingMiddleware.read` | دالة |
| `تايني_دي_بي_ميدليواريس_كاتشينج_ميدليوار_اكتب` | `tinydb.middlewares.CachingMiddleware.write` | دالة |
| `تايني_دي_بي_ميدليواريس_كاتشينج_ميدليوار_فلوش` | `tinydb.middlewares.CachingMiddleware.flush` | دالة |
| `تايني_دي_بي_ميدليواريس_ميدليوار` | `tinydb.middlewares.Middleware` | دالة |
| `تايني_دي_بي_وبيراتيونس_أضف` | `tinydb.operations.add` | دالة |
| `تايني_دي_بي_وبيراتيونس_احذف` | `tinydb.operations.delete` | دالة |
| `تايني_دي_بي_وبيراتيونس_ديكريمينت` | `tinydb.operations.decrement` | دالة |
| `تايني_دي_بي_وبيراتيونس_سوبتراكت` | `tinydb.operations.subtract` | دالة |
| `تايني_دي_بي_وبيراتيونس_ضبط` | `tinydb.operations.set` | دالة |
| `تايني_دي_بي_وبيراتيونس_ينكريمينت` | `tinydb.operations.increment` | دالة |
| `تايني_دي_بي_وتيلس_LRU_ذاكرة_مؤقتة` | `tinydb.utils.LRUCache` | دالة |
| `تايني_دي_بي_وتيلس_LRU_ذاكرة_مؤقتة_امسح` | `tinydb.utils.LRUCache.clear` | دالة |
| `تايني_دي_بي_وتيلس_LRU_ذاكرة_مؤقتة_جلب` | `tinydb.utils.LRUCache.get` | دالة |
| `تايني_دي_بي_وتيلس_LRU_ذاكرة_مؤقتة_ضبط` | `tinydb.utils.LRUCache.set` | دالة |
| `تايني_دي_بي_وتيلس_فروزين_قاموس` | `tinydb.utils.FrozenDict` | دالة |
| `تايني_دي_بي_وتيلس_فروزين_قاموس_اسحب` | `tinydb.utils.FrozenDict.pop` | دالة |
| `تايني_دي_بي_وتيلس_فروزين_قاموس_اسحب_عنصراً` | `tinydb.utils.FrozenDict.popitem` | دالة |
| `تايني_دي_بي_وتيلس_فروزين_قاموس_امسح` | `tinydb.utils.FrozenDict.clear` | دالة |
| `تايني_دي_بي_وتيلس_فروزين_قاموس_حدّث` | `tinydb.utils.FrozenDict.update` | دالة |
| `تايني_دي_بي_وتيلس_فروزين_قاموس_ضبط_افتراضي` | `tinydb.utils.FrozenDict.setdefault` | دالة |
| `تايني_دي_بي_وتيلس_فريز` | `tinydb.utils.freeze` | دالة |
| `تايني_دي_بي_وتيلس_ويث_تيبيهينت` | `tinydb.utils.with_typehint` | دالة |
| `تايني_دي_بي_ميدليواريس_كاتشينج_ميدليوار_WRITE_CACHE_SIZE` | `tinydb.middlewares.CachingMiddleware.WRITE_CACHE_SIZE` | ثابت |
| `تايني_دي_بي_وتيلس_TYPE_تشيكينج` | `tinydb.utils.TYPE_CHECKING` | ثابت |
