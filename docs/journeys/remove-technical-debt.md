# أزل الدين التقني · Remove Technical Debt

`remove-technical-debt` · الحزمة: المسارات الموجهة · 8 مراحل · wondelai/skills v1.0.2 · MIT

> من قاعدة كود قديمة يخشى الجميع لمسها إلى كود آمن للتغيير، مقروء، محدود، وصامد، بسداد الدين في مكانه دون إعادة كتابة.

## كيف يستعمله القائد

حين يطلب المستخدم أن «ينشئ» أو «يحسّن» أو «ينمّي» شيئًا من هذا النوع، يأخذ القائد ترتيب المراحل أدناه لاختيار اللجنة وترتيب التقرير: كل مرحلة خبير يُمرَّر عليه الموضوع ببنود فحصه، وسؤال المرحلة يصبح عنوان قسمه في التقرير.

**وصف المسار كما في المصدر:**

> Guided journey from a large aged codebase everyone fears to touch to one that is safe to change, legible, bounded, and resilient - paid down in place without a rewrite. Orchestrates eight skills phase by phase - working-with-legacy-code, refactoring-patterns, clean-code, software-design-philosophy, clean-architecture, pragmatic-programmer, release-it, domain-driven-design - asking the user questions at every decision point and recording results in the project docs/ folder (TESTING.md, TECH-DEBT.md, REMOVE-TECHNICAL-DEBT-PLAN.md) so the journey resumes across sessions. Use when the user wants to tame a legacy codebase, pay down technical debt safely, avoid a big-bang rewrite, or says 'we are afraid to touch this code'. For a fresh vibe-coded prototype, improve-code-quality; for greenfield structure, design-code-architecture; for a product-and-UX pass, improve-app; to optimize a working codebase for speed, architecture-optimization. For one framework in isolation, invoke that skill directly.

## المراحل

| المرحلة | الخبير | السؤال الذي تجيب عنه | الوثيقة التي تُنتجها |
|---|---|---|---|
| 1 | [العمل مع الكود الموروث](../skills/working-with-legacy-code.md) (`working-with-legacy-code`) | Can I change this code without breaking it unknowingly, and where do I start? | Creates docs/TESTING.md + docs/TECH-DEBT.md — GATE |
| 2 | [أنماط إعادة الهيكلة](../skills/refactoring-patterns.md) (`refactoring-patterns`) | Can I reshape structure without changing behavior? | Extends docs/TECH-DEBT.md |
| 3 | [الكود النظيف](../skills/clean-code.md) (`clean-code`) | Is what I touch legible to the next reader and agent? | Extends docs/TECH-DEBT.md |
| 4 | [فلسفة تصميم البرمجيات](../skills/software-design-philosophy.md) (`software-design-philosophy`) | Is complexity hidden behind deep modules? | Extends docs/TECH-DEBT.md |
| 5 | [المعمارية النظيفة](../skills/clean-architecture.md) (`clean-architecture`) | Do business rules depend on the framework, or vice versa? | Extends docs/ARCHITECTURE.md |
| 6 | [المبرمج العملي](../skills/pragmatic-programmer.md) (`pragmatic-programmer`) | What habits stop debt from re-accumulating? | Extends docs/TECH-DEBT.md |
| 7 | [الجاهزية للإنتاج](../skills/release-it.md) (`release-it`) | Will it survive a hostile production? | Extends docs/RELIABILITY.md |
| 8 | [التصميم المبني على المجال](../skills/domain-driven-design.md) (`domain-driven-design`) | How do I carve the monolith into bounded contexts? | Extends docs/ARCHITECTURE.md |

## المبدأ الأساسي

**Feedback over fear: cover and modify, never edit and pray — pay debt down in place on the paths you actually walk, and never stop shipping.** This skill sequences the phases, asks the decision questions, and records every choice in `docs/`. The constituent skills carry the method — invoke them rather than improvising their frameworks. You do not pay down a mountain of debt by rebuilding the mountain; you pay it down one safe, tested step at a time along the paths you already change. Skipping ahead — cleaning before the safety net, splitting services before the boundaries are real — is the exact failure mode this ordering exists to prevent.

## محتوى المسار كاملًا

النص الكامل: [`sources/w-skills/remove-technical-debt/`](../../sources/w-skills/remove-technical-debt/SKILL.md)، وللقائد في ملف واحد: [`product-agency-checker/references/skills/remove-technical-debt.md`](../../product-agency-checker/references/skills/remove-technical-debt.md). أقسامه:

- Core Principle
- Journey Map
- Operating Rules
- Intake
- Phases
- Optional Phases
- Common Mistakes
- Completing the Journey

المراجع المرفقة:

- [Artifact Templates — remove-technical-debt](../../sources/w-skills/remove-technical-debt/references/artifact-templates.md)

## المصدر

- الأصل: [wondelai/skills/remove-technical-debt](https://github.com/wondelai/skills/tree/main/remove-technical-debt) · الفورك: [yazeednasserw/w-skills/remove-technical-debt](https://github.com/yazeednasserw/w-skills/tree/main/remove-technical-debt)

[← فهرس الوثائق](../README.md)
