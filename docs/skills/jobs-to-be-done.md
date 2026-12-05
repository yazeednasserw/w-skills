# المهمة المطلوب إنجازها · Jobs to Be Done Framework

`jobs-to-be-done` · الحزمة: استراتيجية المنتج · 7 بنود فحص · wondelai/skills v1.5.0 · MIT

> يكشف التقدم الذي يريده المستفيد حين «يوظّف» المنتج: المهمة الوظيفية والعاطفية والاجتماعية، وما يدفعه للانتقال وما يعيقه. يحكم هل المنتج مبني حول المهمة الحقيقية، لا حول قائمة الميزات أو الفئات الديموغرافية.

## متى تستدعيه اللجنة

- **في اللجنة الافتراضية لـ:** فكرة أو مشروع لم يُبنَ، منتج قائم (منصة أو SaaS)، خدمة حكومية رقمية (مثل قوى)
- **في المسارات الموجهة:** [أنشئ مشروعًا تجاريًا](../journeys/create-business.md) (المرحلة 1)؛ [حسّن تطبيقًا](../journeys/improve-app.md) (المرحلة 1)
- وتُستدعى دائمًا بالاسم: «مرّره على `jobs-to-be-done`».

**وصف المهارة كما في المصدر:**

> Discover what customers truly need by analyzing the "job" they hire your product to do. Use when the user mentions "customer discovery", "why customers churn", "what job does this solve", "competing against luck", "product-market fit", "switching behavior", "milkshake moment", or "functional vs emotional jobs". Also trigger when investigating why users choose competitors, designing features around real customer needs, or reframing a value proposition. Covers JTBD interviews, competition analysis, and jobs-oriented roadmaps. For product positioning, see obviously-awesome. For rapid validation, see design-sprint. For non-leading interview technique, see mom-test.

## المبدأ الأساسي

**Job to Be Done** = the progress a customer wants to make in specific circumstances.

Key elements of the definition:
- **Progress** (not goal, not solution) -- the customer wants to move from the current state to a better one
- **Circumstances** -- context determines the job, not customer attributes (demographics are useless)
- **Hiring/Firing** -- the customer actively chooses a product for the "job"

## كيف تحسب الدرجة

**Goal: 10/10.** Score 1 point per satisfied row in the Quick Diagnostic (7 rows) plus up to 3 points for depth: +1 if all three job dimensions are evidenced, +1 if the job statement avoids any product/solution name, +1 if competition includes non-consumption. Bands: **9-10** = job stated without the product, all four forces mapped, three dimensions evidenced, non-obvious competition and Little Hire tracked; **5-6** = job named but one or two diagnostic rows fail (usually missing forces or emotional/social dimensions); **<=3** = product-first framing, demographic segmentation, or Pull-only thinking. Always state the current score and the specific diagnostic rows to fix.

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (7)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل تستطيع صياغة المهمة في جملة دون ذكر منتجك؟ | Can you state the job in one sentence without mentioning your product? | Product-focused, not job-focused | Write: "When [circumstances], I want to [progress], so I can [outcome]" |
| 2 | هل رسمت القوى الأربع؟ | Have you mapped all four forces? | Over-investing in Pull, ignoring barriers | Design specific interventions for Anxiety and Habit |
| 3 | هل تعرف الأبعاد العاطفية والاجتماعية للمهمة؟ | Do you know the emotional and social dimensions? | May win functionally but lose on experience | Run discovery interviews on feelings and social context |
| 4 | هل حددت منافسين غير متوقعين؟ | Have you identified non-obvious competitors? | Competitive blind spots | List everything hireable for the job, including non-consumption |
| 5 | هل تتابع «التوظيف الصغير» (الاستعمال) منفصلًا عن «التوظيف الكبير» (الشراء)؟ | Are you tracking Little Hire separately from Big Hire? | Can't tell acquisition problems from retention problems | Separate purchase-conversion and repeated-usage metrics |
| 6 | هل يستطيع فريقك شرح كيف تخدم كل ميزة المهمة؟ | Can your team explain how each feature serves the job? | Building without strategic grounding | Require proposals to name the job dimension served |
| 7 | هل قابلت عملاء عن خطهم الزمني للشراء؟ | Have you interviewed customers about their purchase timeline? | Job understanding based on assumptions | Run 10+ interviews reconstructing first-thought-to-usage |

When the inline Quick Diagnostic above is not enough -- you are diagnosing a *symptom* (low signups, high churn, "used wrong") or need JTBD-specific metrics -- see [references/diagnostics.md](../../sources/w-skills/jobs-to-be-done/references/diagnostics.md): the "why aren't they buying" symptom table, churn-pattern tables, and traditional-vs-JTBD metric swaps.

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/jobs-to-be-done/`](../../sources/w-skills/jobs-to-be-done/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/jobs-to-be-done.md`](../../product-agency-checker/references/skills/jobs-to-be-done.md). أقسامه:

- Core Principle
- Scoring
- Three Dimensions of Every Job
- Framework
- Common Mistakes
- Quick Diagnostic
- Further Reading
- About the Author

المراجع التفصيلية المرفقة بالمهارة:

- [JTBD Case Studies](../../sources/w-skills/jobs-to-be-done/references/case-studies.md)
- [JTBD Competitive Strategy](../../sources/w-skills/jobs-to-be-done/references/competitive-strategy.md)
- [Product Diagnostics Through JTBD Lens](../../sources/w-skills/jobs-to-be-done/references/diagnostics.md)
- [JTBD Innovation Process](../../sources/w-skills/jobs-to-be-done/references/innovation-process.md)
- [Organizational Change for JTBD](../../sources/w-skills/jobs-to-be-done/references/organizational-change.md)

## مهارات قريبة

- [التموضع](obviously-awesome.md) (`obviously-awesome`)
- [سباق التصميم](design-sprint.md) (`design-sprint`)
- [اختبار الأم](mom-test.md) (`mom-test`)

## عن المؤلف

**Clayton M. Christensen** (1952-2020) was the Kim B. Clark Professor of Business Administration at Harvard Business School, best known for the theory of disruptive innovation introduced in *The Innovator's Dilemma* (1997). He developed Jobs to Be Done as a practical innovation methodology in *Competing Against Luck* (2016) and was repeatedly ranked the world's #1 management thinker by Thinkers50.

## المصدر

- الأصل: [wondelai/skills/jobs-to-be-done](https://github.com/wondelai/skills/tree/main/jobs-to-be-done) · الفورك: [yazeednasserw/w-skills/jobs-to-be-done](https://github.com/yazeednasserw/w-skills/tree/main/jobs-to-be-done)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
