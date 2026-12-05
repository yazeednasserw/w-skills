# فرق المنتج الممكَّنة · Empowered Product Teams Framework

`inspired-product` · الحزمة: ابتكار المنتج · 7 بنود فحص · wondelai/skills v1.4.0 · MIT

> منهج مارتي كيغن: فرق تُعطى مشكلات لا ميزات، واكتشاف قبل التسليم، والمخاطر الأربع: القيمة، وقابلية الاستخدام، والجدوى التقنية، وجدوى الأعمال. يحكم على نموذج تشغيل فريق المنتج.

## متى تستدعيه اللجنة

- **في اللجنة الافتراضية لـ:** منتج قائم (منصة أو SaaS)
- **إضافة عند الحاجة في:** فكرة أو مشروع لم يُبنَ
- **في المسارات الموجهة:** [نمِّ تطبيقًا](../journeys/grow-app.md) (المرحلة 5)
- وتُستدعى دائمًا بالاسم: «مرّره على `inspired-product`».

**وصف المهارة كما في المصدر:**

> Build empowered product teams using discovery and delivery dual-track. Use when the user mentions "product discovery", "empowered teams", "feature factory", "opportunity assessment", "product vision", "product strategy", "what should we build", or "our roadmap is just a feature list". Also trigger when restructuring teams away from output-driven models, or deciding what to build next based on outcomes. Covers discovery techniques, team structure, opportunity assessment, vision/strategy, and continuous delivery. For customer interviews, see mom-test. For ongoing discovery systems, see continuous-discovery.

## المبدأ الأساسي

**Empowered product teams** = cross-functional groups given problems to solve (not features to build) who own discovery and delivery end-to-end.

Most product failures come not from bad engineering or design but from building things nobody wants. Feature teams receive roadmaps and execute; empowered teams receive objectives and discover solutions. The difference between a feature factory and an innovation engine is whether teams are missionaries (driven by vision and empathy) or mercenaries (driven by a handed-down backlog).

## كيف تحسب الدرجة

**Goal: 7/7.** Score product team structures, discovery practices, or delivery processes by the Quick Diagnostic below -- **1 point per satisfied row**, scored 0-7. Bands: **6-7** = empowered teams own outcomes and discovery runs continuously with engineers; **4-5** = discovery happens but inconsistently, or teams own output with partial outcome accountability; **<=3** = a feature factory: teams receive a roadmap of dated features and skip discovery. Always state the current score and the specific failed diagnostic rows to fix to reach 7/7.

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (7)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل يستطيع مدير المنتج ذكر أهم 3 مشكلات للعملاء من ملاحظة مباشرة؟ | Can your PM cite the top 3 customer problems from direct observation? | PM lacks customer knowledge | Weekly customer contact: interviews, support shadowing, testing |
| 2 | هل تختبرون الأفكار مع مستخدمين حقيقيين قبل البناء؟ | Do you test ideas with real users before building? | Skipping discovery | Prototype-test with 5 target users for every significant idea |
| 3 | هل المهندسون مشاركون في الاكتشاف لا في التسليم فقط؟ | Are engineers involved in discovery, not just delivery? | Underusing your best innovators | Invite engineers to interviews and prototype sessions |
| 4 | هل يملك الفريق النتائج (المقاييس) لا المخرجات (الميزات)؟ | Does the team own outcomes (metrics), not output (features)? | Feature factory | Replace feature roadmaps with outcome OKRs |
| 5 | هل يستطيع أعضاء الفريق شرح الرؤية والاستراتيجية؟ | Can team members explain the vision and strategy? | No context for autonomous decisions | Create and evangelize a vision doc and quarterly strategy |
| 6 | هل يأتي أصحاب المصلحة بمشكلات لا بحلول؟ | Do stakeholders bring problems, not solutions? | Leadership dictating features | Coach stakeholders on discovery; pre-sell with opportunity assessments |
| 7 | هل تُطلقون إضافات مُتحقق منها كل أسبوعين على الأقل؟ | Do you ship validated increments at least every two weeks? | Too slow to learn | Smaller increments; invest in CI/CD and feature flags |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/inspired-product/`](../../sources/w-skills/inspired-product/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/inspired-product.md`](../../product-agency-checker/references/skills/inspired-product.md). أقسامه:

- Core Principle
- Scoring
- Framework
- Common Mistakes
- Quick Diagnostic
- Further Reading
- About the Author

المراجع التفصيلية المرفقة بالمهارة:

- [Case Studies: Empowered Product Teams in Practice](../../sources/w-skills/inspired-product/references/case-studies.md)
- [Product Discovery Techniques](../../sources/w-skills/inspired-product/references/discovery-techniques.md)
- [Empowered Product Teams](../../sources/w-skills/inspired-product/references/empowered-teams.md)
- [Opportunity Assessment](../../sources/w-skills/inspired-product/references/opportunity-assessment.md)
- [Product Vision and Strategy](../../sources/w-skills/inspired-product/references/product-vision.md)
- [Stakeholder Management](../../sources/w-skills/inspired-product/references/stakeholder-management.md)

## مهارات قريبة

- [اختبار الأم](mom-test.md) (`mom-test`)
- [عادات الاكتشاف المستمر](continuous-discovery.md) (`continuous-discovery`)

## عن المؤلف

**Marty Cagan** is the founder of Silicon Valley Product Group (SVPG) and a former VP of Product at eBay, with senior product roles at HP, Netscape, and AOL. His book *Inspired* (2008; 2nd ed. 2017) became the definitive guide to modern product management, and *Empowered* (2020) extends the framework to product leadership. Through SVPG he coaches product teams from startups to Fortune 500 enterprises.

## المصدر

- الأصل: [wondelai/skills/inspired-product](https://github.com/wondelai/skills/tree/main/inspired-product) · الفورك: [yazeednasserw/w-skills/inspired-product](https://github.com/yazeednasserw/w-skills/tree/main/inspired-product)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
