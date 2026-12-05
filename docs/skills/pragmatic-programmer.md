# المبرمج العملي · The Pragmatic Programmer Framework

`pragmatic-programmer` · الحزمة: حرفية الكود · 7 بنود فحص · wondelai/skills v1.4.0 · MIT

> لا تكرر نفسك (DRY)، والتعامد، والرصاصات الكاشفة، والتصميم بالعقود، والأتمتة. يحكم على العادات الهندسية للفريق.

## متى تستدعيه اللجنة

- **في اللجنة الافتراضية لـ:** كود أو معمارية
- **في المسارات الموجهة:** [تحسين المعمارية](../journeys/architecture-optimization.md) (المرحلة 8)؛ [أنشئ تطبيقًا](../journeys/create-app.md) (المرحلة 6)؛ [صمّم معمارية الكود](../journeys/design-code-architecture.md) (المرحلة 7)؛ [حسّن جودة الكود](../journeys/improve-code-quality.md) (المرحلة 6)؛ [أزل الدين التقني](../journeys/remove-technical-debt.md) (المرحلة 6)
- وتُستدعى دائمًا بالاسم: «مرّره على `pragmatic-programmer`».

**وصف المهارة كما في المصدر:**

> Apply meta-principles of software craftsmanship: DRY, orthogonality, tracer bullets, and design by contract. Use when the user mentions "best practices", "pragmatic approach", "broken windows", "tracer bullet", "software craftsmanship", "avoid technical debt", "code ownership", or "how do I become a better developer". Also trigger when evaluating build-vs-buy decisions, designing estimation approaches, or choosing between reversible and irreversible architectural decisions. Covers estimation, domain languages, and reversibility. For code-level quality, see clean-code. For refactoring techniques, see refactoring-patterns.

## المبدأ الأساسي

**Care about your craft.** Software development demands continuous learning, disciplined practice, and personal responsibility -- pragmatic programmers think beyond the immediate problem to context, trade-offs, and long-term consequences. Great software comes from great habits: avoid duplication ruthlessly, keep components orthogonal, and treat every line of code as a living asset that must earn its place. The goal is not perfection -- it is systems that are easy to change, easy to understand, and easy to trust.

## كيف تحسب الدرجة

**Goal: 10/10.** Score against the seven Quick Diagnostic rows: award ~1.4 points per row answered "yes" (7 yes = 10). Then band the result:
- **9-10**: every principle holds -- DRY knowledge, orthogonal layers, a working tracer slice, contracts at boundaries, no broken windows, reversible vendor/DB choices, ranged estimates.
- **5-6**: 1-2 violations that cost real change-effort (e.g. business logic coupled to the DB, single-point estimates).
- **<=3**: pervasive duplication, global state, or accumulated broken windows -- entropy is winning.

Always state the score, name the failing diagnostic rows, and give the specific fix from the Action column to reach 10/10.

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (7)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل أستطيع تغيير قاعدة البيانات دون لمس منطق العمل؟ | Can I change the database without touching business logic? | Orthogonality violation | Introduce repository/adapter pattern |
| 2 | هل لدي شريحة تعمل من الطرف إلى الطرف؟ | Do I have an end-to-end slice working? | Missing tracer bullet | Build one vertical slice before expanding |
| 3 | هل كل قاعدة عمل معرّفة في مكان واحد فقط؟ | Is every business rule defined in exactly one place? | DRY violation | Identify the authoritative source; remove duplicates |
| 4 | هل سيصف مطور جديد هذا الكود بأنه «نظيف»؟ | Would a new developer call this codebase "clean"? | Broken windows present | Schedule a dedicated cleanup sprint |
| 5 | هل تتضمن تقديراتي نطاقات ومستويات ثقة؟ | Do my estimates include ranges and confidence levels? | Estimation problem | Switch to PERT or range-based estimates |
| 6 | هل أستطيع التراجع عن هذا النشر في أقل من 5 دقائق؟ | Can I roll back this deployment in under 5 minutes? | Reversibility gap | Add feature flags and blue-green deploys |
| 7 | هل أتعلم شيئًا جديدًا كل أسبوع؟ | Am I learning something new every week? | Knowledge portfolio stagnant | Schedule weekly learning time and track it |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/pragmatic-programmer/`](../../sources/w-skills/pragmatic-programmer/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/pragmatic-programmer.md`](../../product-agency-checker/references/skills/pragmatic-programmer.md). أقسامه:

- Core Principle
- Scoring
- The Seven Meta-Principles
- Common Mistakes
- Quick Diagnostic
- Further Reading
- About the Authors

المراجع التفصيلية المرفقة بالمهارة:

- [The Broken Window Theory in Software](../../sources/w-skills/pragmatic-programmer/references/broken-windows.md)
- [Design by Contract and Assertive Programming](../../sources/w-skills/pragmatic-programmer/references/contracts-assertions.md)
- [DRY and Orthogonality](../../sources/w-skills/pragmatic-programmer/references/dry-orthogonality.md)
- [Estimation and Knowledge Portfolio](../../sources/w-skills/pragmatic-programmer/references/estimation-portfolio.md)
- [Reversibility and Flexible Architecture](../../sources/w-skills/pragmatic-programmer/references/reversibility.md)
- [Tracer Bullets and Prototypes](../../sources/w-skills/pragmatic-programmer/references/tracer-bullets.md)

## مهارات قريبة

- [الكود النظيف](clean-code.md) (`clean-code`)
- [أنماط إعادة الهيكلة](refactoring-patterns.md) (`refactoring-patterns`)

## المصدر

- الأصل: [wondelai/skills/pragmatic-programmer](https://github.com/wondelai/skills/tree/main/pragmatic-programmer) · الفورك: [yazeednasserw/w-skills/pragmatic-programmer](https://github.com/yazeednasserw/w-skills/tree/main/pragmatic-programmer)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
