# التطبيقات كثيفة البيانات · Designing Data-Intensive Applications Framework

`ddia-systems` · الحزمة: معمارية الأنظمة · 7 بنود فحص · wondelai/skills v1.4.0 · MIT

> منهج مارتن كليبمان: التخزين، والنسخ المتماثل، والتقسيم، والمعاملات، والاتساق، والمعالجة الدفعية والمتدفقة. يحكم على طبقة البيانات.

## متى تستدعيه اللجنة

- **إضافة عند الحاجة في:** كود أو معمارية
- **في المسارات الموجهة:** [تحسين المعمارية](../journeys/architecture-optimization.md) (المرحلة 6)؛ [صمّم معمارية الكود](../journeys/design-code-architecture.md) (المرحلة 4)؛ [حسّن جودة الكود](../journeys/improve-code-quality.md) (المرحلة 9)
- وتُستدعى دائمًا بالاسم: «مرّره على `ddia-systems`».

**وصف المهارة كما في المصدر:**

> Design data systems by understanding storage engines, replication, partitioning, transactions, and consistency models. Use when the user mentions "database choice", "which database should I use", "SQL or NoSQL", "replication lag", "partitioning strategy", "consistency vs availability", "stream processing", "ACID transactions", "eventual consistency", "my queries are slow at scale", or "data is inconsistent across replicas". Also trigger when choosing a datastore, designing data pipelines, or debugging distributed-system consistency issues. Covers data models, batch/stream processing, and distributed consensus. For system design, see system-design. For resilience, see release-it.

## المبدأ الأساسي

**Data outlives code.** Applications are rewritten and frameworks come and go, but data persists for decades -- prioritize the long-term correctness, durability, and evolvability of the data layer. Most applications are data-intensive, not compute-intensive: the hard problems are data volume, complexity, and rate of change, and explicit consistency/availability/latency trade-offs separate robust systems from fragile ones.

## كيف تحسب الدرجة

**Goal: 10/10.** Score a data architecture by the seven Quick Diagnostic rows below: award ~1.4 points per row answered "yes" with evidence (deliberate, documented trade-off), 0 where the answer is "no" or unknown.

- **9-10:** every domain choice -- data model, storage engine, replication, partitioning, isolation, derived-data, fault handling -- is deliberate, documented, and matched to actual read/write/consistency requirements; failover tested.
- **5-6:** core choices made but two or three diagnostic rows fail -- e.g. default isolation level unknown, hot-key risk unhandled, or failover untested.
- **<=3:** choices driven by familiarity, not requirements; ignored failure modes (replication lag, write skew, hot partitions) and accidental complexity dominate.

Report the current score, which diagnostic rows failed, and the improvements needed to reach 10/10.

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (7)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل تستطيع شرح لماذا اخترت قاعدة البيانات هذه دون غيرها؟ | Can you explain why you chose this database over alternatives? | Choice was familiarity, not requirements | Evaluate data model fit, read/write ratio, consistency needs, scaling path |
| 2 | هل تعرف مستوى العزل الافتراضي لقاعدة بياناتك؟ | Do you know your database's default isolation level? | Latent concurrency bugs | Check docs; test for write skew and phantom reads |
| 3 | هل استراتيجية النسخ المتماثل مختارة صراحة؟ | Is your replication strategy explicitly chosen? | Implicit consistency/durability assumptions | Document sync vs async, failover behavior, lag tolerance |
| 4 | هل يتحمل نظامك مفتاح تقسيم ساخنًا؟ | Can your system handle a hot partition key? | One popular entity can down the cluster | Add key-splitting or load shedding for hot keys |
| 5 | هل تفصل مصدر الحقيقة عن البيانات المشتقة؟ | Do you separate system of record from derived data? | Every change requires migrating everything | Introduce CDC or event sourcing to decouple |
| 6 | هل المهلات وإعادة المحاولة مضبوطة لا متروكة على الافتراضي؟ | Are timeouts and retries tuned, not defaulted? | Cascading failures or needless delays | Measure p99; set timeouts above p99, below cascade threshold |
| 7 | هل اختبرت التحويل عند العطل في ظروف الإنتاج؟ | Have you tested failover in production conditions? | Recovery plan is theoretical | Run chaos experiments: kill leaders, partition networks, fill disks |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/ddia-systems/`](../../sources/w-skills/ddia-systems/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/ddia-systems.md`](../../product-agency-checker/references/skills/ddia-systems.md). أقسامه:

- Core Principle
- Scoring
- The DDIA Framework
- Common Mistakes
- Quick Diagnostic
- Further Reading
- About the Author

المراجع التفصيلية المرفقة بالمهارة:

- [Batch and Stream Processing](../../sources/w-skills/ddia-systems/references/batch-stream.md)
- [Data Models and Query Languages](../../sources/w-skills/ddia-systems/references/data-models.md)
- [Reliability and Fault Tolerance](../../sources/w-skills/ddia-systems/references/fault-tolerance.md)
- [Partitioning](../../sources/w-skills/ddia-systems/references/partitioning.md)
- [Replication](../../sources/w-skills/ddia-systems/references/replication.md)
- [Storage Engines](../../sources/w-skills/ddia-systems/references/storage-engines.md)
- [Transactions and Consistency](../../sources/w-skills/ddia-systems/references/transactions.md)

## مهارات قريبة

- [تصميم الأنظمة](system-design.md) (`system-design`)
- [الجاهزية للإنتاج](release-it.md) (`release-it`)

## عن المؤلف

**Martin Kleppmann** is a distributed-systems researcher at the University of Cambridge and a former engineer at LinkedIn and Rapportive, known for his work on CRDTs and local-first software. His book *Designing Data-Intensive Applications* (2017) is the definitive reference for engineers building data systems, praised for making distributed-systems concepts accessible and practical.

## المصدر

- الأصل: [wondelai/skills/ddia-systems](https://github.com/wondelai/skills/tree/main/ddia-systems) · الفورك: [yazeednasserw/w-skills/ddia-systems](https://github.com/yazeednasserw/w-skills/tree/main/ddia-systems)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
