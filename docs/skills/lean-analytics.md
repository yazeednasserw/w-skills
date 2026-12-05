# التحليلات الرشيقة · Lean Analytics

`lean-analytics` · الحزمة: استراتيجية المنتج · 8 بنود فحص · wondelai/skills v1.2.0 · MIT

> يختار المقياس الأهم في كل مرحلة (One Metric That Matters) بحسب نموذج المنتج، ويفرق بين المقاييس التي تقود قرارًا ومقاييس الغرور. يحكم هل للفريق خط أساس وأهداف رقمية يتصرف بناءً عليها.

## متى تستدعيه اللجنة

- **في اللجنة الافتراضية لـ:** منتج قائم (منصة أو SaaS)
- **في المسارات الموجهة:** [رفع التحويل](../journeys/conversion-optimization.md) (المرحلة 1)؛ [نمِّ تطبيقًا](../journeys/grow-app.md) (المرحلة 6)؛ [نمِّ مشروعًا تجاريًا](../journeys/grow-business.md) (المرحلة 8)؛ [حسّن مشروعًا تجاريًا](../journeys/improve-business.md) (المرحلة 6)
- وتُستدعى دائمًا بالاسم: «مرّره على `lean-analytics`».

**وصف المهارة كما في المصدر:**

> Choose and audit startup metrics using Croll and Yoskovitz's "Lean Analytics". Use when the user mentions "what metrics should we track", "KPIs", "north star metric", "One Metric That Matters (OMTM)", "vanity metrics", "analytics dashboard", "DAU/MAU", "churn benchmark", or "measure product-market fit". Also trigger when choosing metrics for a startup or feature, auditing a dashboard for vanity metrics, setting metric targets and baselines, or instrumenting a product by business model and stage. Covers good-vs-vanity metrics, the One Metric That Matters, metrics by business model, the five startup stages, and benchmarks. For the build-measure-learn loop, see lean-startup. For fixing activation and retention, see improve-retention.

## المبدأ الأساسي

**Focus on the one metric that matters right now — everything else is noise that feels like progress.** Startups die from lack of focus more often than lack of data. The discipline is knowing your business model, knowing your stage, and tracking the single number that tells you whether the riskiest part of the business is working. A metric earns attention only if it changes what you do next.

## كيف تحسب الدرجة

**Goal: 10/10.** Rate metric choices, dashboards, and instrumentation plans 0-10 against these principles. Report the current score and the specific changes needed to reach 10/10.

- **9-10:** One OMTM matched to model and stage, paired counter-metric, a line in the sand with a pre-committed miss response, cohorted and segmented data
- **7-8:** Mostly actionable ratios and a plausible OMTM, but no explicit target, weak cohorting, or too many "key" metrics
- **5-6:** Actionable and vanity metrics mixed; dashboard exists but rarely changes a decision; model and stage never named
- **3-4:** Vanity metrics dominate — totals, cumulative charts, blended averages; metrics copied from other companies
- **0-2:** No instrumentation, or numbers chosen to impress investors rather than drive decisions

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (8)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل تستطيع تسمية مقياسك الأهم (OMTM) الآن؟ | Can you name your OMTM right now? | Focus is diffused across a dashboard | Pick one metric from current model × stage |
| 2 | هل سيغير هذا المقياس ما تفعله بعد ذلك؟ | Would this metric change what you do next? | You're reporting, not deciding | Drop it, or define the decision it gates |
| 3 | هل هو نسبة أو معدل، لا مجموع؟ | Is it a ratio or rate, not a total? | Vanity risk — totals only go up | Rewrite as a conversion, retention, or per-user rate |
| 4 | هل تعرف نمط نموذج عملك؟ | Do you know your business model archetype? | Wrong metric tree installed | Name one of the six models; adopt its metrics |
| 5 | هل تعرف مرحلتك (من التعاطف إلى التوسع)؟ | Do you know your stage (Empathy → Scale)? | Probably optimizing a later stage too early | Find the first unpassed gate; that's your stage |
| 6 | هل يوجد هدف بتاريخ وخطة عند عدم تحقيقه؟ | Is there a target with a date and a miss plan? | Goalposts will move after results | Draw the line in the sand in writing |
| 7 | هل البيانات مقسمة إلى أفواج وشرائح؟ | Is the data cohorted and segmented? | Averages are hiding the truth | Build cohort tables; split by channel and segment |
| 8 | هل يحرس مقياس مضاد المقياس الأهم؟ | Is a counter-metric guarding the OMTM? | The OMTM will be gamed | Pair it, e.g. signup growth × 30-day retention |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/lean-analytics/`](../../sources/w-skills/lean-analytics/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/lean-analytics.md`](../../product-agency-checker/references/skills/lean-analytics.md). أقسامه:

- Core Principle
- Scoring
- Framework
- Common Mistakes
- Quick Diagnostic
- Further Reading
- About the Authors

المراجع التفصيلية المرفقة بالمهارة:

- [Metrics by Business Model](../../sources/w-skills/lean-analytics/references/business-model-metrics.md)
- [Case Studies: Lean Analytics in Practice](../../sources/w-skills/lean-analytics/references/case-studies.md)
- [The Five Stages of Lean Analytics](../../sources/w-skills/lean-analytics/references/five-stages.md)
- [Good Metrics vs Vanity Metrics](../../sources/w-skills/lean-analytics/references/good-metrics.md)
- [The One Metric That Matters](../../sources/w-skills/lean-analytics/references/omtm.md)

## مهارات قريبة

- [الشركة الناشئة الرشيقة](lean-startup.md) (`lean-startup`)
- [تصميم السلوك والاحتفاظ](improve-retention.md) (`improve-retention`)

## المصدر

- الأصل: [wondelai/skills/lean-analytics](https://github.com/wondelai/skills/tree/main/lean-analytics) · الفورك: [yazeednasserw/w-skills/lean-analytics](https://github.com/yazeednasserw/w-skills/tree/main/lean-analytics)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
