# تصميم الأنظمة · System Design Framework

`system-design` · الحزمة: معمارية الأنظمة · 8 بنود فحص · wondelai/skills v1.4.1 · MIT

> التقدير، والتوسع، والتخزين المؤقت، والطوابير، واختيار قواعد البيانات، والمفاضلات. يحكم على حجم النظام المطلوب فعلًا.

## متى تستدعيه اللجنة

- **إضافة عند الحاجة في:** كود أو معمارية
- **في المسارات الموجهة:** [تحسين المعمارية](../journeys/architecture-optimization.md) (المرحلة 5)؛ [أنشئ تطبيقًا](../journeys/create-app.md) (المرحلة 7)؛ [صمّم معمارية الكود](../journeys/design-code-architecture.md) (المرحلة 3)؛ [حسّن جودة الكود](../journeys/improve-code-quality.md) (المرحلة 8)
- وتُستدعى دائمًا بالاسم: «مرّره على `system-design`».

**وصف المهارة كما في المصدر:**

> Design scalable distributed systems using structured approaches for load balancing, caching, database scaling, and message queues. Use when the user mentions "system design", "scale this", "high availability", "rate limiter", "design a URL shortener", "design Twitter", "design Uber", "design a news feed", "system design interview", "capacity planning", or "distributed architecture". Also trigger when estimating infrastructure requirements, choosing between microservices and monoliths, or designing for millions of concurrent users. Covers common system designs (TinyURL, feeds, chat) and back-of-the-envelope estimation. For data fundamentals, see ddia-systems. For resilience, see release-it.

## المبدأ الأساسي

**Start with requirements, not solutions.** Jumping to architecture before understanding constraints produces over- or under-engineered systems. Scalable systems are assembled from well-understood building blocks (load balancers, caches, queues, databases, CDNs) — the skill lies in choosing the right blocks, sizing them with estimates, and owning the tradeoffs each choice introduces.

## كيف تحسب الدرجة

**Goal: 10/10.** Score a design by how many of the eight Quick Diagnostic rows it satisfies — `score = round(passed / 8 × 10)`: 9-10 = all/nearly all rows pass — explicit requirements, real estimates, redundancy, a stated DB-scaling and caching strategy, async via queues, monitoring, and a deployment plan, with tradeoffs named; 5-6 = the design works but skips estimation, redundancy, or operations; <=3 = architecture proposed before requirements or estimates exist. Always state the current score, name the failing diagnostic rows, and give the specific fix for each.

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (8)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل المتطلبات الوظيفية وغير الوظيفية مسرودة؟ | Are functional and non-functional requirements listed? | Design rests on assumptions | Write down features, DAU, QPS, storage, latency and availability SLAs |
| 2 | هل يوجد تقدير للطلبات في الثانية وللتخزين؟ | Is there a QPS and storage estimate? | Capacity is a guess | DAU x actions / 86400 for QPS; records x size x retention for storage |
| 3 | هل لكل مكوّن بديل احتياطي؟ | Is every component redundant? | Single points of failure | Add replicas, failover, or multi-AZ per component |
| 4 | هل استراتيجية توسيع قاعدة البيانات محددة؟ | Is the database scaling strategy defined? | You hit a wall under growth | Vertical first, then read replicas, then sharding with a clear shard key |
| 5 | هل يوجد تخزين مؤقت للمسارات كثيفة القراءة؟ | Is there a cache for read-heavy paths? | Database takes unnecessary load | Redis/Memcached cache-aside with defined TTL |
| 6 | هل تستخدم المسارات غير المتزامنة طوابير؟ | Are async paths using queues? | Tight coupling, cascading failures | Decouple with Kafka/SQS for jobs, notifications, analytics |
| 7 | هل توجد خطة مراقبة وتنبيه؟ | Is there a monitoring and alerting plan? | Blind to production failures | Define metrics, log aggregation, tracing, alert thresholds |
| 8 | هل استراتيجية النشر محددة؟ | Is the deployment strategy defined? | Risky all-at-once releases | Rolling, blue-green, or canary with automated rollback |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/system-design/`](../../sources/w-skills/system-design/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/system-design.md`](../../product-agency-checker/references/skills/system-design.md). أقسامه:

- Core Principle
- Scoring
- The System Design Framework
- Common Mistakes
- Quick Diagnostic
- Further Reading
- About the Author

المراجع التفصيلية المرفقة بالمهارة:

- [Building Blocks of Scalable Systems](../../sources/w-skills/system-design/references/building-blocks.md)
- [Common System Designs](../../sources/w-skills/system-design/references/common-designs.md)
- [Database Design and Scaling](../../sources/w-skills/system-design/references/database-scaling.md)
- [Back-of-the-Envelope Estimation](../../sources/w-skills/system-design/references/estimation-numbers.md)
- [The Four-Step System Design Process](../../sources/w-skills/system-design/references/four-step-process.md)
- [Reliability and Operations](../../sources/w-skills/system-design/references/reliability-operations.md)

## مهارات قريبة

- [التطبيقات كثيفة البيانات](ddia-systems.md) (`ddia-systems`)
- [الجاهزية للإنتاج](release-it.md) (`release-it`)

## عن المؤلف

**Alex Xu** is a software engineer who previously worked at Twitter, Apple, and Oracle, and the creator of ByteByteGo. His two-volume *System Design Interview* series, with over 500,000 copies sold, turned system design into a learnable, repeatable skill through structured thinking, estimation, and clear communication.

## المصدر

- الأصل: [wondelai/skills/system-design](https://github.com/wondelai/skills/tree/main/system-design) · الفورك: [yazeednasserw/w-skills/system-design](https://github.com/yazeednasserw/w-skills/tree/main/system-design)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
