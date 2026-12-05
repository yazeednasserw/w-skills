# The Pragmatic Programmer Framework (`pragmatic-programmer`)
الحزمة: حرفية الكود · wondelai/skills v1.4.0 · MIT

**متى تُستخدم:** Apply meta-principles of software craftsmanship: DRY, orthogonality, tracer bullets, and design by contract. Use when the user mentions "best practices", "pragmatic approach", "broken windows", "tracer bullet", "software craftsmanship", "avoid technical debt", "code ownership", or "how do I become a better developer". Also trigger when evaluating build-vs-buy decisions, designing estimation approaches, or choosing between reversible and irreversible architectural decisions. Covers estimation, domain languages, and reversibility. For code-level quality, see clean-code. For refactoring techniques, see refactoring-patterns.

**المبدأ الأساسي:** **Care about your craft.** Software development demands continuous learning, disciplined practice, and personal responsibility -- pragmatic programmers think beyond the immediate problem to context, trade-offs, and long-term consequences. Great software comes from great habits: avoid duplication ruthlessly, keep components orthogonal, and treat every line of code as a living asset that must earn its place. The goal is not perfection -- it is systems that are easy to change, easy to understand, and easy to trust.

## Scoring
**Goal: 10/10.** Score against the seven Quick Diagnostic rows: award ~1.4 points per row answered "yes" (7 yes = 10). Then band the result:
- **9-10**: every principle holds -- DRY knowledge, orthogonal layers, a working tracer slice, contracts at boundaries, no broken windows, reversible vendor/DB choices, ranged estimates.
- **5-6**: 1-2 violations that cost real change-effort (e.g. business logic coupled to the DB, single-point estimates).
- **<=3**: pervasive duplication, global state, or accumulated broken windows -- entropy is winning.

Always state the score, name the failing diagnostic rows, and give the specific fix from the Action column to reach 10/10.

## Quick Diagnostic (7 بنود)
| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل أستطيع تغيير قاعدة البيانات دون لمس منطق العمل؟ | Can I change the database without touching business logic? | Orthogonality violation | Introduce repository/adapter pattern |
| 2 | هل لدي شريحة تعمل من الطرف إلى الطرف؟ | Do I have an end-to-end slice working? | Missing tracer bullet | Build one vertical slice before expanding |
| 3 | هل كل قاعدة عمل معرّفة في مكان واحد فقط؟ | Is every business rule defined in exactly one place? | DRY violation | Identify the authoritative source; remove duplicates |
| 4 | هل سيصف مطور جديد هذا الكود بأنه «نظيف»؟ | Would a new developer call this codebase "clean"? | Broken windows present | Schedule a dedicated cleanup sprint |
| 5 | هل تتضمن تقديراتي نطاقات ومستويات ثقة؟ | Do my estimates include ranges and confidence levels? | Estimation problem | Switch to PERT or range-based estimates |
| 6 | هل أستطيع التراجع عن هذا النشر في أقل من 5 دقائق؟ | Can I roll back this deployment in under 5 minutes? | Reversibility gap | Add feature flags and blue-green deploys |
| 7 | هل أتعلم شيئًا جديدًا كل أسبوع؟ | Am I learning something new every week? | Knowledge portfolio stagnant | Schedule weekly learning time and track it |
