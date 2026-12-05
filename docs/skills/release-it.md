# الجاهزية للإنتاج · Release It! Framework

`release-it` · الحزمة: معمارية الأنظمة · 8 بنود فحص · wondelai/skills v1.4.0 · MIT

> أنماط الاستقرار عند مايكل نايغارد: المهلات، وقواطع الدائرة، والحواجز، والجاهزية للتشغيل. يحكم هل يصمد النظام حين يتعطل ما يعتمد عليه.

## متى تستدعيه اللجنة

- **في اللجنة الافتراضية لـ:** كود أو معمارية
- **في المسارات الموجهة:** [تحسين المعمارية](../journeys/architecture-optimization.md) (المرحلة 7)؛ [صمّم معمارية الكود](../journeys/design-code-architecture.md) (المرحلة 6)؛ [حسّن جودة الكود](../journeys/improve-code-quality.md) (المرحلة 7)؛ [أزل الدين التقني](../journeys/remove-technical-debt.md) (المرحلة 7)
- وتُستدعى دائمًا بالاسم: «مرّره على `release-it`».

**وصف المهارة كما في المصدر:**

> Build production-ready systems with stability patterns: circuit breakers, bulkheads, timeouts, and retry logic. Use when the user mentions "production outage", "circuit breaker", "deployment pipeline", "chaos engineering", "retry storm", "health checks", "my service keeps crashing", "prevent cascading failures", or "make it resilient". Also trigger when designing resilient microservices, planning zero-downtime deployments, or capacity-planning for peak load. Covers stability patterns, capacity planning, deploy/release decoupling, and observability. For data systems, see ddia-systems. For system architecture, see system-design.

## المبدأ الأساسي

**Every system will eventually be pushed beyond its design limits.** The question is not whether failures happen, but whether your system degrades gracefully or collapses catastrophically. Production-ready software is not just correct — it is resilient, observable, and operates through partial failures without human intervention.

## كيف تحسب الدرجة

**Goal: 8/8.** Score a production system by the Quick Diagnostic: **1 point per row answered "yes"** across the 8 checks (timeouts, circuit breakers, bulkheads, zero-downtime deploy, deep health checks, correlated telemetry, load-tested past peak, failure injection). Bands: **7-8** = every integration point is bounded, isolated, observable, and deploy/release are decoupled; **4-5** = some patterns present but ≥3 diagnostic rows fail (e.g. unbounded retries, shared pools, shallow health checks); **≤2** = relies on the happy path with no breakers, no capacity model, no failure testing. Always state the current score, the failing rows, and the specific fix for each.

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (8)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

Audit any production system:

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل لكل اتصال خارجي مهلة؟ | Does every outbound call have a timeout? | Calls hang, blocking threads | Add connect and read timeouts everywhere |
| 2 | هل توجد قواطع دائرة على الاعتماديات الحرجة؟ | Are circuit breakers on critical dependencies? | One failure takes down the system | Add breakers with tuned thresholds |
| 3 | هل مجمّعات الاتصال معزولة لكل اعتمادية؟ | Are pools isolated per dependency? | Failures cross-contaminate | Implement bulkheads with dedicated pools |
| 4 | هل تستطيع النشر دون توقف الخدمة؟ | Can you deploy without downtime? | Deployments cause outages | Rolling, blue-green, or canary deployment |
| 5 | هل تتحقق فحوص الصحة من الاعتماديات؟ | Do health checks verify dependencies? | Dead instances receive traffic | Deep health checks testing DB, cache, queue |
| 6 | هل السجلات والمقاييس والتتبعات مترابطة؟ | Are logs, metrics, and traces correlated? | Debugging means manual log searches | Distributed tracing with correlated IDs |
| 7 | هل اختبرت الحمل بما يتجاوز الذروة المتوقعة؟ | Have you load-tested beyond expected peak? | Unknown failure mode under real load | Test to 2-3x peak; document the breaking point |
| 8 | هل تتدرب على حقن الأعطال؟ | Do you practice failure injection? | Resilience is theoretical | Start chaos engineering with low-risk experiments |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/release-it/`](../../sources/w-skills/release-it/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/release-it.md`](../../product-agency-checker/references/skills/release-it.md). أقسامه:

- Core Principle
- Scoring
- The Release It! Framework
- Common Mistakes
- Quick Diagnostic
- Further Reading
- About the Author

المراجع التفصيلية المرفقة بالمهارة:

- [Stability Anti-Patterns](../../sources/w-skills/release-it/references/anti-patterns.md)
- [Capacity Planning](../../sources/w-skills/release-it/references/capacity-planning.md)
- [Chaos Engineering](../../sources/w-skills/release-it/references/chaos-engineering.md)
- [Deployment Strategies](../../sources/w-skills/release-it/references/deployment-strategies.md)
- [Observability](../../sources/w-skills/release-it/references/observability.md)
- [Stability Patterns](../../sources/w-skills/release-it/references/stability-patterns.md)

## مهارات قريبة

- [التطبيقات كثيفة البيانات](ddia-systems.md) (`ddia-systems`)
- [تصميم الأنظمة](system-design.md) (`system-design`)

## عن المؤلف

**Michael T. Nygard** is a software architect with 30+ years building and operating large-scale production systems handling millions of transactions per day. *Release It!* (2007; 2nd edition 2018) became a foundational text of the DevOps and site reliability engineering movements, arguing that architects must stay responsible for systems long after the code is written.

## المصدر

- الأصل: [wondelai/skills/release-it](https://github.com/wondelai/skills/tree/main/release-it) · الفورك: [yazeednasserw/w-skills/release-it](https://github.com/yazeednasserw/w-skills/tree/main/release-it)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
