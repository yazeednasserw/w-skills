# حسّن جودة الكود · Improve Code Quality

`improve-code-quality` · الحزمة: المسارات الموجهة · 9 مراحل · wondelai/skills v1.0.2 · MIT

> من نموذج أولي يعمل بلا اختبارات إلى منتج جاهز للإنتاج: اختبارات، وبنية نظيفة، وحدود لمنطق العمل، وصمود عند التوسع.

## كيف يستعمله القائد

حين يطلب المستخدم أن «ينشئ» أو «يحسّن» أو «ينمّي» شيئًا من هذا النوع، يأخذ القائد ترتيب المراحل أدناه لاختيار اللجنة وترتيب التقرير: كل مرحلة خبير يُمرَّر عليه الموضوع ببنود فحصه، وسؤال المرحلة يصبح عنوان قسمه في التقرير.

**وصف المسار كما في المصدر:**

> Guided journey from a working-but-untested vibe-coded prototype to a production-ready product with tests, clean structure, a business-rules boundary, and resilience at scale. Orchestrates nine skills phase by phase - working-with-legacy-code, clean-code, refactoring-patterns, software-design-philosophy, clean-architecture, pragmatic-programmer, release-it, system-design, ddia-systems - asking the user questions at every decision point and recording results in the project docs/ folder (TESTING.md, TECH-DEBT.md, IMPROVE-CODE-QUALITY-PLAN.md) so the journey resumes across sessions. Use when the user wants to harden an AI-generated prototype, add tests before refactoring, make code safe to change, or says 'this works on my machine but I am scared to touch it'. For an aged codebase, remove-technical-debt; for greenfield structure, design-code-architecture; for a product and UX pass, improve-app; to optimize speed and structure, architecture-optimization. For one framework in isolation, invoke that skill directly.

## المراحل

| المرحلة | الخبير | السؤال الذي تجيب عنه | الوثيقة التي تُنتجها |
|---|---|---|---|
| 1 | [العمل مع الكود الموروث](../skills/working-with-legacy-code.md) (`working-with-legacy-code`) | Can I change this code without breaking it unknowingly? | Creates docs/TESTING.md + docs/TECH-DEBT.md — GATE |
| 2 | [الكود النظيف](../skills/clean-code.md) (`clean-code`) | Is this readable to the next person (and agent)? | Extends docs/TECH-DEBT.md |
| 3 | [أنماط إعادة الهيكلة](../skills/refactoring-patterns.md) (`refactoring-patterns`) | Can I reshape structure without changing behavior? | Extends docs/TECH-DEBT.md |
| 4 | [فلسفة تصميم البرمجيات](../skills/software-design-philosophy.md) (`software-design-philosophy`) | Is complexity hidden behind deep modules? | Extends docs/TECH-DEBT.md |
| 5 | [المعمارية النظيفة](../skills/clean-architecture.md) (`clean-architecture`) | Do business rules depend on the framework, or vice versa? | Extends docs/ARCHITECTURE.md |
| 6 | [المبرمج العملي](../skills/pragmatic-programmer.md) (`pragmatic-programmer`) | What habits keep it clean after we stop? | Extends docs/TECH-DEBT.md |
| 7 | [الجاهزية للإنتاج](../skills/release-it.md) (`release-it`) | Will it survive a hostile production? | Creates docs/RELIABILITY.md |
| 8 | [تصميم الأنظمة](../skills/system-design.md) (`system-design`) | Is it sized for the load we actually have? | Extends docs/ARCHITECTURE.md + docs/RELIABILITY.md |
| 9 | [التطبيقات كثيفة البيانات](../skills/ddia-systems.md) (`ddia-systems`) | Is the data layer correct and durable under concurrency? | Extends docs/ARCHITECTURE.md |

## المبدأ الأساسي

**A week-old untested prototype is already legacy code: flip tactical to strategic — safety net
first, then readability, structure, and production hardening in order.** This skill sequences the
phases, asks the decision questions, and records every choice in `docs/`. The constituent skills
carry the method — invoke them rather than improvising their frameworks. Skipping ahead (refactoring
before tests, scaling before sizing) is the exact failure mode this ordering exists to prevent.

## محتوى المسار كاملًا

النص الكامل: [`sources/w-skills/improve-code-quality/`](../../sources/w-skills/improve-code-quality/SKILL.md)، وللقائد في ملف واحد: [`product-agency-checker/references/skills/improve-code-quality.md`](../../product-agency-checker/references/skills/improve-code-quality.md). أقسامه:

- Core Principle
- Journey Map
- Operating Rules
- Intake
- Phases
- Optional Phases
- Common Mistakes
- Completing the Journey

المراجع المرفقة:

- [Artifact Templates — improve-code-quality](../../sources/w-skills/improve-code-quality/references/artifact-templates.md)

## المصدر

- الأصل: [wondelai/skills/improve-code-quality](https://github.com/wondelai/skills/tree/main/improve-code-quality) · الفورك: [yazeednasserw/w-skills/improve-code-quality](https://github.com/yazeednasserw/w-skills/tree/main/improve-code-quality)

[← فهرس الوثائق](../README.md)
