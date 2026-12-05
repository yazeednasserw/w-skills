# Refactoring UI Design System (`refactoring-ui`)
الحزمة: تصميم تجربة المستخدم · wondelai/skills v1.5.1 · MIT

**متى تُستخدم:** Audit and fix visual hierarchy, spacing, color, and depth in web UIs. Use when the user mentions "my UI looks off" (or amateur/unprofessional), "fix the design", "Tailwind styling", "color palette", "visual hierarchy", "design system", "spacing scale", or "component styling". Also trigger when building consistent design tokens, creating dark mode themes, improving data-visualization clarity, or polishing UI details before launch. Covers grayscale-first workflow, constrained design scales, shadows, and component styling. For typeface selection, see web-typography. For usability audits, see ux-heuristics.

**المبدأ الأساسي:** **Design in grayscale first. Add color last.** This forces proper hierarchy through spacing, contrast, and typography before relying on color as a crutch.

## Scoring
**Goal: 10/10.** Score by counting satisfied rows in the [Quick Diagnostic](#quick-diagnostic) (8 yes/no checks): `score = round(satisfied / 8 × 10)`. Bands follow directly: **10** = all 8 pass (hierarchy reads blurred and in grayscale, every value on a scale); **9** = exactly 1 gap (usually weak hierarchy or thin white space); **6-8** = 2-3 gaps; **<=5** = 4+ gaps (arbitrary spacing, color doing the work hierarchy should, or failing contrast). Always state the current score and the specific diagnostic rows to fix to reach 10/10.

## Quick Diagnostic (8 بنود)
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
