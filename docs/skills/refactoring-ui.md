# إعادة هيكلة الواجهة · Refactoring UI Design System

`refactoring-ui` · الحزمة: تصميم تجربة المستخدم · 8 بنود فحص · wondelai/skills v1.5.1 · MIT

> إصلاحات بصرية محددة لا ذوقية: التسلسل البصري، والمسافات، والألوان، والعمق، والحدود، والصور (آدم واثان وستيف شوغر).

## متى تستدعيه اللجنة

- **في اللجنة الافتراضية لـ:** موقع أو صفحة هبوط، تطبيق جوال أو شاشة، خدمة حكومية رقمية (مثل قوى)
- **في المسارات الموجهة:** [أنشئ موقعًا](../journeys/create-website.md) (المرحلة 6)؛ [حسّن تطبيقًا](../journeys/improve-app.md) (المرحلة 4)؛ [حسّن موقعًا](../journeys/improve-website.md) (المرحلة 3)
- وتُستدعى دائمًا بالاسم: «مرّره على `refactoring-ui`».

**وصف المهارة كما في المصدر:**

> Audit and fix visual hierarchy, spacing, color, and depth in web UIs. Use when the user mentions "my UI looks off" (or amateur/unprofessional), "fix the design", "Tailwind styling", "color palette", "visual hierarchy", "design system", "spacing scale", or "component styling". Also trigger when building consistent design tokens, creating dark mode themes, improving data-visualization clarity, or polishing UI details before launch. Covers grayscale-first workflow, constrained design scales, shadows, and component styling. For typeface selection, see web-typography. For usability audits, see ux-heuristics.

## المبدأ الأساسي

**Design in grayscale first. Add color last.** This forces proper hierarchy through spacing, contrast, and typography before relying on color as a crutch.

**The foundation:** Great UI isn't about talent — it's about systems. Constrained scales for spacing, type, color, and shadows produce consistently professional results. Start with too much white space and remove; leave details (icons, shadows, micro-interactions) until layout and hierarchy work.

## كيف تحسب الدرجة

**Goal: 10/10.** Score by counting satisfied rows in the [Quick Diagnostic](#بنود-الفحص-السريع-8) (8 yes/no checks): `score = round(satisfied / 8 × 10)`. Bands follow directly: **10** = all 8 pass (hierarchy reads blurred and in grayscale, every value on a scale); **9** = exactly 1 gap (usually weak hierarchy or thin white space); **6-8** = 2-3 gaps; **<=5** = 4+ gaps (arbitrary spacing, color doing the work hierarchy should, or failing contrast). Always state the current score and the specific diagnostic rows to fix to reach 10/10.

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (8)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

Audit any UI design:

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل يظهر التسلسل البصري حين تضيّق عينيك (اختبار التمويه)؟ | Does hierarchy read when squinting (blur test)? | Elements competing | Increase primary/secondary contrast |
| 2 | هل يعمل التصميم بالأبيض والأسود؟ | Does it work in grayscale? | Color is a crutch | Strengthen size/weight/spacing hierarchy |
| 3 | هل المساحة البيضاء كافية؟ | Is there enough white space? | Probably not — most designs are too dense | Increase spacing, especially between groups |
| 4 | هل التسميات أخفّ بصريًا من القيم؟ | Are labels de-emphasized vs. values? | Labels competing with data | Smaller, lighter, or uppercase-small labels |
| 5 | هل تتبع المسافات مقياسًا ثابتًا؟ | Does spacing follow a consistent scale? | Arbitrary spacing = visual noise | Use 4/8/16/24/32/48/64 only |
| 6 | هل عرض النص محدود؟ | Is text width constrained? | Long lines fatigue readers | Apply `max-w-prose` (~65ch) |
| 7 | هل تباين الألوان كافٍ؟ | Do colors have sufficient contrast? | Accessibility failure | WCAG-check; use gray-700+ on white |
| 8 | هل الظلال مناسبة لمستوى الارتفاع؟ | Are shadows appropriate for elevation? | Elements float at wrong level | Match shadow scale to element purpose |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/refactoring-ui/`](../../sources/w-skills/refactoring-ui/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/refactoring-ui.md`](../../product-agency-checker/references/skills/refactoring-ui.md). أقسامه:

- Core Principle
- Scoring
- The Refactoring UI Framework
- Common Mistakes
- Quick Diagnostic
- Further Reading
- About the Authors

المراجع التفصيلية المرفقة بالمهارة:

- [Accessibility Deep Dive](../../sources/w-skills/refactoring-ui/references/accessibility-depth.md)
- [Advanced Design Patterns](../../sources/w-skills/refactoring-ui/references/advanced-patterns.md)
- [Animation & Microinteractions](../../sources/w-skills/refactoring-ui/references/animation-microinteractions.md)
- [Data Visualization Design](../../sources/w-skills/refactoring-ui/references/data-visualization.md)
- [Theming & Dark Mode Design](../../sources/w-skills/refactoring-ui/references/theming-dark-mode.md)

## مهارات قريبة

- [الطباعة على الويب](web-typography.md) (`web-typography`)
- [مبادئ قابلية الاستخدام](ux-heuristics.md) (`ux-heuristics`)

## المصدر

- الأصل: [wondelai/skills/refactoring-ui](https://github.com/wondelai/skills/tree/main/refactoring-ui) · الفورك: [yazeednasserw/w-skills/refactoring-ui](https://github.com/yazeednasserw/w-skills/tree/main/refactoring-ui)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
