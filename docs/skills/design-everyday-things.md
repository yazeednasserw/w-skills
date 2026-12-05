# تصميم الأشياء اليومية · Design of Everyday Things Framework

`design-everyday-things` · الحزمة: تصميم تجربة المستخدم، ابتكار المنتج · 5 بنود فحص · wondelai/skills v1.4.0 · MIT

> مبادئ دون نورمان: الإيحاءات (affordances)، والدلالات (signifiers)، والقيود، والتغذية الراجعة، والنموذج الذهني. يحكم هل يعرف المستخدم ما يمكنه فعله، وهل يرى نتيجة فعله فورًا.

## متى تستدعيه اللجنة

- **في اللجنة الافتراضية لـ:** تطبيق جوال أو شاشة، خدمة حكومية رقمية (مثل قوى)
- **في المسارات الموجهة:** [رفع التحويل](../journeys/conversion-optimization.md) (المرحلة 6)؛ [حسّن تطبيقًا](../journeys/improve-app.md) (المرحلة 3)؛ [حسّن موقعًا](../journeys/improve-website.md) (المرحلة 8)
- وتُستدعى دائمًا بالاسم: «مرّره على `design-everyday-things`».

**وصف المهارة كما في المصدر:**

> Apply foundational design principles: affordances, signifiers, constraints, feedback, and conceptual models. Use when the user mentions "why is this confusing", "affordance", "error prevention", "discoverability", "human-centered design", "mental model", "mapping", "seven stages of action", "users keep making mistakes", "this is unintuitive", or "people cant figure out how to use it". Also trigger when reducing product complexity or feature creep. Covers the gulfs of execution and evaluation. For usability scoring, see ux-heuristics. For iOS-specific patterns, see ios-hig-design.

## المبدأ الأساسي

**Good design is actually a lot harder to notice than poor design, in part because good designs fit our needs so well that the design is invisible.** When something fails, users blame themselves — but the fault is almost always in the design. Great design bridges the gap between what people want to do and what the product allows: it is discoverable (you can figure out what to do) and understandable (you can figure out what happened).

## كيف تحسب الدرجة

**Goal: 10/10.** Score 2 points per satisfied row of the Quick Diagnostic (5 rows = discoverability, evaluation, error recovery, mapping, constraints). Bands: **9-10** = users act without instructions, understand every outcome, and recover from any error; **5-6** = one gulf or error path is broken; **<=3** = users must consult a manual or routinely blame themselves. Report the current score and the diagnostic rows failing it.

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (5)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

Audit any design:

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل يعرف المستخدم ماذا يفعل؟ | Can users figure out what to do? | Poor discoverability | Add signifiers, improve affordances |
| 2 | هل يفهم المستخدم ما الذي حدث؟ | Do users understand what happened? | Gulf of evaluation too wide | Add feedback, show system state |
| 3 | هل يستطيع المستخدم التعافي من الأخطاء؟ | Can users recover from errors? | No error tolerance | Add undo, confirmation, clear messages |
| 4 | هل ترتيب أدوات التحكم يطابق ما تتحكم فيه؟ | Does the control layout match the output? | Poor mapping | Reorganize controls to match spatial layout |
| 5 | هل الخيارات المستحيلة أو غير المعنية مخفية؟ | Are impossible/irrelevant options hidden? | Missing constraints | Disable, hide, or remove invalid options |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/design-everyday-things/`](../../sources/w-skills/design-everyday-things/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/design-everyday-things.md`](../../product-agency-checker/references/skills/design-everyday-things.md). أقسامه:

- Core Principle
- Scoring
- The Two Gulfs
- Seven Fundamental Design Principles
- Human Error
- The Seven Stages of Action
- Human-Centered Design (HCD) Process
- Common Mistakes
- Quick Diagnostic
- Further Reading
- About the Author

المراجع التفصيلية المرفقة بالمهارة:

- [Affordances: Designing for Action](../../sources/w-skills/design-everyday-things/references/affordances.md)
- [Case Studies: Design Analysis Using Norman's Principles](../../sources/w-skills/design-everyday-things/references/case-studies.md)
- [Conceptual Models: How Users Think Products Work](../../sources/w-skills/design-everyday-things/references/conceptual-models.md)
- [Constraints: Limiting Actions to Prevent Errors](../../sources/w-skills/design-everyday-things/references/constraints.md)
- [Feedback: Communicating Results Back to the User](../../sources/w-skills/design-everyday-things/references/feedback.md)
- [Human Error: Designing for Mistakes](../../sources/w-skills/design-everyday-things/references/human-error.md)
- [Mappings: Connecting Controls to Outcomes](../../sources/w-skills/design-everyday-things/references/mappings.md)
- [The Seven Stages of Action](../../sources/w-skills/design-everyday-things/references/seven-stages.md)
- [Signifiers: Communicating Where and How to Act](../../sources/w-skills/design-everyday-things/references/signifiers.md)
- [The Two Gulfs: Execution and Evaluation](../../sources/w-skills/design-everyday-things/references/two-gulfs.md)

## مهارات قريبة

- [مبادئ قابلية الاستخدام](ux-heuristics.md) (`ux-heuristics`)
- [إرشادات أبل للواجهات](ios-hig-design.md) (`ios-hig-design`)

## عن المؤلف

**Don Norman, PhD** is co-founder of the Nielsen Norman Group, director of The Design Lab at UC San Diego, and a former VP of Advanced Technology at Apple, where he coined the term "user experience." *The Design of Everyday Things* (1988, revised 2013) is widely considered the most influential design book ever written and is required reading in design programs worldwide.

## المصدر

- الأصل: [wondelai/skills/design-everyday-things](https://github.com/wondelai/skills/tree/main/design-everyday-things) · الفورك: [yazeednasserw/w-skills/design-everyday-things](https://github.com/yazeednasserw/w-skills/tree/main/design-everyday-things)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
