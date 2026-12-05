# Designing Data-Intensive Applications Framework (`ddia-systems`)
الحزمة: معمارية الأنظمة · wondelai/skills v1.4.0 · MIT

**متى تُستخدم:** Design data systems by understanding storage engines, replication, partitioning, transactions, and consistency models. Use when the user mentions "database choice", "which database should I use", "SQL or NoSQL", "replication lag", "partitioning strategy", "consistency vs availability", "stream processing", "ACID transactions", "eventual consistency", "my queries are slow at scale", or "data is inconsistent across replicas". Also trigger when choosing a datastore, designing data pipelines, or debugging distributed-system consistency issues. Covers data models, batch/stream processing, and distributed consensus. For system design, see system-design. For resilience, see release-it.

**المبدأ الأساسي:** **Data outlives code.** Applications are rewritten and frameworks come and go, but data persists for decades -- prioritize the long-term correctness, durability, and evolvability of the data layer. Most applications are data-intensive, not compute-intensive: the hard problems are data volume, complexity, and rate of change, and explicit consistency/availability/latency trade-offs separate robust systems from fragile ones.

## Scoring
**Goal: 10/10.** Score a data architecture by the seven Quick Diagnostic rows below: award ~1.4 points per row answered "yes" with evidence (deliberate, documented trade-off), 0 where the answer is "no" or unknown.

- **9-10:** every domain choice -- data model, storage engine, replication, partitioning, isolation, derived-data, fault handling -- is deliberate, documented, and matched to actual read/write/consistency requirements; failover tested.
- **5-6:** core choices made but two or three diagnostic rows fail -- e.g. default isolation level unknown, hot-key risk unhandled, or failover untested.
- **<=3:** choices driven by familiarity, not requirements; ignored failure modes (replication lag, write skew, hot partitions) and accidental complexity dominate.

Report the current score, which diagnostic rows failed, and the improvements needed to reach 10/10.

## Quick Diagnostic (7 بنود)
| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل تستطيع شرح لماذا اخترت قاعدة البيانات هذه دون غيرها؟ | Can you explain why you chose this database over alternatives? | Choice was familiarity, not requirements | Evaluate data model fit, read/write ratio, consistency needs, scaling path |
| 2 | هل تعرف مستوى العزل الافتراضي لقاعدة بياناتك؟ | Do you know your database's default isolation level? | Latent concurrency bugs | Check docs; test for write skew and phantom reads |
| 3 | هل استراتيجية النسخ المتماثل مختارة صراحة؟ | Is your replication strategy explicitly chosen? | Implicit consistency/durability assumptions | Document sync vs async, failover behavior, lag tolerance |
| 4 | هل يتحمل نظامك مفتاح تقسيم ساخنًا؟ | Can your system handle a hot partition key? | One popular entity can down the cluster | Add key-splitting or load shedding for hot keys |
| 5 | هل تفصل مصدر الحقيقة عن البيانات المشتقة؟ | Do you separate system of record from derived data? | Every change requires migrating everything | Introduce CDC or event sourcing to decouple |
| 6 | هل المهلات وإعادة المحاولة مضبوطة لا متروكة على الافتراضي؟ | Are timeouts and retries tuned, not defaulted? | Cascading failures or needless delays | Measure p99; set timeouts above p99, below cascade threshold |
| 7 | هل اختبرت التحويل عند العطل في ظروف الإنتاج؟ | Have you tested failover in production conditions? | Recovery plan is theoretical | Run chaos experiments: kill leaders, partition networks, fill disks |
