# مراجعة ستيف جوبز · Steve Jobs Design Review

`steve-jobs-design-review` · الحزمة: تصميم تجربة المستخدم · 7 بنود فحص · wondelai/skills v1.2.0 · MIT

> بساطة صارمة وتركيز وجودة من أول التجربة لآخرها. يسأل: ماذا نحذف؟ هل كل أجزاء التجربة بالمستوى نفسه؟ هل قال المنتج «لا» بما يكفي؟

## متى تستدعيه اللجنة

- **في اللجنة الافتراضية لـ:** موقع أو صفحة هبوط، تطبيق جوال أو شاشة، خدمة حكومية رقمية (مثل قوى)
- **في المسارات الموجهة:** [أنشئ موقعًا](../journeys/create-website.md) (المرحلة 10)؛ [حسّن تطبيقًا](../journeys/improve-app.md) (المرحلة 9)
- وتُستدعى دائمًا بالاسم: «مرّره على `steve-jobs-design-review`».

**وصف المهارة كما في المصدر:**

> Review designs, products, and features with Steve Jobs' standards: ruthless simplicity, focus, and end-to-end excellence. Use when the user mentions "Steve Jobs review", "design review", "product review", "what would Steve do", "insanely great", "this feels too complicated", "too many features", "product taste", "saying no", or "is this good enough to ship". Also trigger when critiquing a UI, feature, or roadmap for focus and simplicity, cutting scope to the essential, or pressure-testing the whole experience from first run to daily use. Covers the simplicity audit, the no list, design-is-how-it-works, end-to-end ownership, demo culture, and a Jobs-style review protocol with binary verdicts. For visual design fundamentals, see refactoring-ui. For usability audits, see ux-heuristics. For detail polish, see microinteractions.

## المبدأ الأساسي

**"You've got to start with the customer experience and work backwards to the technology."** Review every product from what a customer sees, feels, and accomplishes — never from the feature list, the org chart, or the technology that happened to be available. And remember the standard: "Design is not just what it looks like and feels like. Design is how it works."

## كيف تحسب الدرجة

**Goal: 10/10.** Count how many of the 7 Quick Diagnostic rows the product passes, then map to 0-10: 7/7 = 10, 6/7 = 9, 5/7 = 7, 4/7 = 6, 3/7 = 4, ≤2/7 ≤ 3. Bands: **9-10** = insanely great, ships; **5-8** = real cuts and fixes required; **≤4** = not done, back to demos. There is no "pretty good"; state the score, the exact rows that failed, and the specific cuts or fixes required to reach 10/10.

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (7)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل تستطيع صياغة الشيء الواحد الذي يجب أن يفعله المنتج في جملة؟ | Can you state the One Thing this product must do in one sentence? | No focus — everything is the priority | Write it; cut what doesn't serve it |
| 2 | هل يصل المستخدم الجديد إلى القيمة الأساسية في 3 خطوات أو أقل؟ | Does a new user reach core value in ≤3 steps? | Complexity is unconquered | Map steps-to-value; remove, don't reorder |
| 3 | هل جرّب المراجِع المنتج من الصفر كأنه عميل؟ | Did the reviewer experience it cold, as a customer? | You reviewed the team's story, not the product | Use it before the meeting, no walkthrough |
| 4 | هل يوجد عرض يعمل على الجهاز الحقيقي؟ | Is there a working demo on the real device? | You're approving an imagined product | Reschedule until there's a demo |
| 5 | هل حُذف شيء في هذه الدورة؟ | Was anything removed this cycle? | Roadmap is accreting, not focusing | Add a cut list to every review |
| 6 | هل حالات الخطأ والفراغ والحالات الحدّية بجودة الشاشة الرئيسية؟ | Do error, empty, and edge states match hero-screen quality? | Back of the fence is plywood | Audit and fix unseen surfaces |
| 7 | هل سيستخدمه الفريق يوميًا بفخر ويوقّع عليه؟ | Would the team proudly use it daily and sign it? | The bar is "acceptable", not "insanely great" | Hold the binary verdict until pride is real |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/steve-jobs-design-review/`](../../sources/w-skills/steve-jobs-design-review/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/steve-jobs-design-review.md`](../../product-agency-checker/references/skills/steve-jobs-design-review.md). أقسامه:

- Core Principle
- Scoring
- Framework
- Common Mistakes
- Quick Diagnostic
- About the Author
- Further Reading

المراجع التفصيلية المرفقة بالمهارة:

- [Case Studies: Jobs-Style Reviews in Action](../../sources/w-skills/steve-jobs-design-review/references/case-studies.md)
- [Demo Culture: Creative Selection and the Demo-Driven Review](../../sources/w-skills/steve-jobs-design-review/references/demo-culture.md)
- [Own the Whole Experience: The End-to-End Audit](../../sources/w-skills/steve-jobs-design-review/references/end-to-end-experience.md)
- [The Jobs-Style Review Protocol](../../sources/w-skills/steve-jobs-design-review/references/review-protocol.md)
- [Simplicity and Focus: The Subtraction Disciplines](../../sources/w-skills/steve-jobs-design-review/references/simplicity-and-focus.md)

## مهارات قريبة

- [إعادة هيكلة الواجهة](refactoring-ui.md) (`refactoring-ui`)
- [مبادئ قابلية الاستخدام](ux-heuristics.md) (`ux-heuristics`)

## عن المؤلف

Steve Jobs (1955-2011) co-founded Apple and led it to create the Mac, iPod, iPhone, and iPad, building the most valuable company in the world on design-led product development. This skill distills his documented review practices and standards from Walter Isaacson's authorized biography, Ken Segall's *Insanely Simple*, and Ken Kocienda's *Creative Selection*.

## المصدر

- الأصل: [wondelai/skills/steve-jobs-design-review](https://github.com/wondelai/skills/tree/main/steve-jobs-design-review) · الفورك: [yazeednasserw/w-skills/steve-jobs-design-review](https://github.com/yazeednasserw/w-skills/tree/main/steve-jobs-design-review)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
