# تحسين المعمارية · Architecture Optimization

`architecture-optimization` · الحزمة: المسارات الموجهة · 8 مراحل · wondelai/skills v1.0.0 · MIT

> من كود يعمل لكنه بطيء ومتشابك إلى كود سريع بحدود واضحة وقابل للقراءة، بقياس قبل كل تغيير.

## كيف يستعمله القائد

حين يطلب المستخدم أن «ينشئ» أو «يحسّن» أو «ينمّي» شيئًا من هذا النوع، يأخذ القائد ترتيب المراحل أدناه لاختيار اللجنة وترتيب التقرير: كل مرحلة خبير يُمرَّر عليه الموضوع ببنود فحصه، وسؤال المرحلة يصبح عنوان قسمه في التقرير.

**وصف المسار كما في المصدر:**

> Guided journey from a working codebase grown slow and tangled to one measurably fast, cleanly bounded, and readable. Orchestrates eight skills phase by phase - working-with-legacy-code, clean-architecture, software-design-philosophy, refactoring-patterns, system-design, ddia-systems, release-it, pragmatic-programmer - every phase carries its method inline so it runs standalone, asking the user questions at every decision point and recording results in the project docs/ folder (PERFORMANCE.md, ARCHITECTURE.md, ARCHITECTURE-OPTIMIZATION-PLAN.md) so the journey resumes across sessions. Use when the user wants to make an app faster, untangle drifted boundaries, fix slow endpoints and queries, or says 'it works but it is slow and getting worse'. For an untested prototype, improve-code-quality; for an aged codebase you fear to touch, remove-technical-debt; for greenfield structure, design-code-architecture; for marketing-site page speed, improve-website. For one framework in isolation, invoke that skill directly.

## المراحل

| المرحلة | الخبير | السؤال الذي تجيب عنه | الوثيقة التي تُنتجها |
|---|---|---|---|
| 1 | [العمل مع الكود الموروث](../skills/working-with-legacy-code.md) (`working-with-legacy-code`) | Is behavior pinned and performance measured, so every change is provable? | Creates docs/PERFORMANCE.md + docs/TECH-DEBT.md; extends docs/TESTING.md — GATE |
| 2 | [المعمارية النظيفة](../skills/clean-architecture.md) (`clean-architecture`) | Do dependencies still point inward, or has the boundary drifted as the code grew? | Extends docs/ARCHITECTURE.md |
| 3 | [فلسفة تصميم البرمجيات](../skills/software-design-philosophy.md) (`software-design-philosophy`) | Are modules deep, or has the structure itself become the complexity? | Extends docs/TECH-DEBT.md |
| 4 | [أنماط إعادة الهيكلة](../skills/refactoring-patterns.md) (`refactoring-patterns`) | Can we reshape the hot paths in named, behavior-preserving steps? | Extends docs/TECH-DEBT.md + docs/TESTING.md |
| 5 | [تصميم الأنظمة](../skills/system-design.md) (`system-design`) | What does the measured load say the bottleneck is, and what is the cheapest fix? | Extends docs/PERFORMANCE.md + docs/ARCHITECTURE.md |
| 6 | [التطبيقات كثيفة البيانات](../skills/ddia-systems.md) (`ddia-systems`) | Is the data layer the bottleneck — queries, indexes, isolation, derived data? | Extends docs/ARCHITECTURE.md + docs/PERFORMANCE.md |
| 7 | [الجاهزية للإنتاج](../skills/release-it.md) (`release-it`) | Does it stay fast and stable when a dependency is slow or down? | Creates-or-extends docs/RELIABILITY.md |
| 8 | [المبرمج العملي](../skills/pragmatic-programmer.md) (`pragmatic-programmer`) | What budgets and habits keep it fast and clean after we stop? | Extends docs/PERFORMANCE.md + docs/TECH-DEBT.md + docs/TESTING.md |

## المبدأ الأساسي

**Measure before optimizing, pin before restructuring — the profiler and the safety net decide, not
intuition.** Premature optimization is the root of much evil not because optimization is bad, but
because unmeasured optimization targets the wrong 97% of the code; and a restructure without pinned
behavior is a gamble, not an improvement. This skill sequences the phases, asks the decision
questions, and records every choice in `docs/`. The constituent skills carry the method — invoke them
rather than improvising their frameworks.

## محتوى المسار كاملًا

النص الكامل: [`sources/w-skills/architecture-optimization/`](../../sources/w-skills/architecture-optimization/SKILL.md)، وللقائد في ملف واحد: [`product-agency-checker/references/skills/architecture-optimization.md`](../../product-agency-checker/references/skills/architecture-optimization.md). أقسامه:

- Core Principle
- Journey Map
- Operating Rules
- Intake
- Phases
- Optional Phases
- Common Mistakes
- Completing the Journey

المراجع المرفقة:

- [architecture-optimization artifact templates](../../sources/w-skills/architecture-optimization/references/artifact-templates.md)
- [architecture-optimization phase methods](../../sources/w-skills/architecture-optimization/references/methods.md)

## المصدر

- الأصل: [wondelai/skills/architecture-optimization](https://github.com/wondelai/skills/tree/main/architecture-optimization) · الفورك: [yazeednasserw/w-skills/architecture-optimization](https://github.com/yazeednasserw/w-skills/tree/main/architecture-optimization)

[← فهرس الوثائق](../README.md)
