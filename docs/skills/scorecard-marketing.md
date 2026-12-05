# تسويق بطاقات التقييم · Scorecard Marketing Skill

`scorecard-marketing` · الحزمة: التسويق ورفع التحويل · 6 بنود فحص · wondelai/skills v1.5.0 · MIT

> اختبار تفاعلي يقيّم الزائر ويعطيه نتيجة شخصية، فيجمع عملاء محتملين مؤهلين. يحكم على فكرة الاختبار وأسئلته ونتائجه والمتابعة بعده.

## متى تستدعيه اللجنة

- **إضافة عند الحاجة في:** موقع أو صفحة هبوط، تسويق أو مبيعات
- **في المسارات الموجهة:** [أنشئ موقعًا](../journeys/create-website.md) (المرحلة 9)
- وتُستدعى دائمًا بالاسم: «مرّره على `scorecard-marketing`».

**وصف المهارة كما في المصدر:**

> Build quiz and assessment funnels that generate qualified leads at 30-50% conversion. Use when the user mentions "quiz funnel", "scorecard", "lead magnet", "score-based segmentation", or "lead qualification". Also trigger when designing self-assessment tools, building calculators or graders for marketing, or creating personalized result pages that drive conversions. Covers concept hooks, question design, dynamic results by tier, and automated follow-up sequences. For landing page conversion, see cro-methodology. For full marketing plans, see one-page-marketing.

## المبدأ الأساسي

**Everything is downstream from lead generation.** People buy to resolve psychological tension between their current reality and desired reality — a scorecard awakens dormant desires by asking revealing questions.

**The foundation:** Active searchers are harder to sell to (already decided, set budget); people with dormant desires buy from whoever helped them uncover the need. Interactive assessments create psychological engagement static content cannot — which is why they convert several times better than a PDF download (see [Conversion Benchmarks](../../sources/w-skills/scorecard-marketing/SKILL.md#conversion-benchmarks)).

## كيف تحسب الدرجة

**Goal: 10/10.** Score a funnel against the six [Quick Diagnostic](#بنود-الفحص-السريع-6) rows: `score = round(satisfied_rows / 6 × 10)`. Read the bands as: **9-10** = all six pass (dormant-desire hook, email captured first, scored categories, unique per-tier content and CTA, tier-segmented follow-up); **5-7** = the funnel exists but generic results or late email capture cost it 2-3 rows; **≤3** = no concept hook or no scoring. Always give the current score and the specific rows to close to reach 10/10.

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (6)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل يستهدف الخطاف رغبة كامنة؟ | Does the hook target a dormant desire? | Landing page underperforms | Rewrite using one of the 5 hook types (see Landing Page section) |
| 2 | هل يُطلب البريد قبل الأسئلة؟ | Is email captured before questions? | Losing all abandon leads | Move lead capture before the questionnaire |
| 3 | هل الأسئلة مجمعة في فئات مُقيَّمة؟ | Are questions grouped into scored categories? | Results feel arbitrary | Create 2-7 categories with point values |
| 4 | هل لكل مستوى نتيجة محتوى ديناميكي خاص به؟ | Does each tier have unique dynamic content? | Generic results, no tension | Write personalized insights and CTAs per tier |
| 5 | هل لكل مستوى دعوة محددة للفعل؟ | Is there a specific CTA per tier? | Prospects leave without converting | Map each tier to a next step (event, call, consultation) |
| 6 | هل رسائل المتابعة مقسمة بحسب النتيجة؟ | Are follow-up emails segmented by score? | Nurture feels irrelevant | Separate sequences per tier with tailored content |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/scorecard-marketing/`](../../sources/w-skills/scorecard-marketing/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/scorecard-marketing.md`](../../product-agency-checker/references/skills/scorecard-marketing.md). أقسامه:

- Core Principle
- Scoring
- The 4-Step Scorecard System
- Scorecard Naming Strategy
- Conversion Benchmarks
- Psychology Behind Why This Works
- Implementation Checklist
- Common Mistakes
- Quick Diagnostic
- Further Reading
- About the Author

المراجع التفصيلية المرفقة بالمهارة:

- [Scorecard Analytics & Optimization](../../sources/w-skills/scorecard-marketing/references/analytics-optimization.md)
- [Industry Examples & Question Templates](../../sources/w-skills/scorecard-marketing/references/industry-examples.md)
- [Buyer Psychology & Tension Creation](../../sources/w-skills/scorecard-marketing/references/psychology.md)
- [Scorecard Technical Implementation](../../sources/w-skills/scorecard-marketing/references/technical-implementation.md)

## مهارات قريبة

- [منهجية رفع التحويل](cro-methodology.md) (`cro-methodology`)
- [خطة التسويق في صفحة](one-page-marketing.md) (`one-page-marketing`)

## عن المؤلف

**Daniel Priestley** is a serial entrepreneur, founder of the accelerator Dent Global, and co-founder of ScoreApp, the platform built around the scorecard methodology that has generated millions of leads. He is the author of *Key Person of Influence*, *Oversubscribed*, and *Scorecard Marketing*.

## المصدر

- الأصل: [wondelai/skills/scorecard-marketing](https://github.com/wondelai/skills/tree/main/scorecard-marketing) · الفورك: [yazeednasserw/w-skills/scorecard-marketing](https://github.com/yazeednasserw/w-skills/tree/main/scorecard-marketing)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
