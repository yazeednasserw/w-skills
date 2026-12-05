# صمّم معمارية الكود · Design Code Architecture

`design-code-architecture` · الحزمة: المسارات الموجهة · 8 مراحل · wondelai/skills v1.0.2 · MIT

> من فكرة تطبيق إلى معمارية مقصودة: الحدود، ونموذج المجال، وقرارات البيانات، والصمود. يتخذ القرارات المكلفة فقط ويؤجل الباقي.

## كيف يستعمله القائد

حين يطلب المستخدم أن «ينشئ» أو «يحسّن» أو «ينمّي» شيئًا من هذا النوع، يأخذ القائد ترتيب المراحل أدناه لاختيار اللجنة وترتيب التقرير: كل مرحلة خبير يُمرَّر عليه الموضوع ببنود فحصه، وسؤال المرحلة يصبح عنوان قسمه في التقرير.

**وصف المسار كما في المصدر:**

> Guided journey from an app idea to a deliberate architecture: boundaries, domain model, data decisions, and resilience, making only the expensive-to-reverse decisions and deferring the rest. Orchestrates eight skills phase by phase - clean-architecture, domain-driven-design, system-design, ddia-systems, software-design-philosophy, release-it, pragmatic-programmer, 37signals-way - asking the user questions at every decision point and recording results in the project docs/ folder (ARCHITECTURE.md, DESIGN-CODE-ARCHITECTURE-PLAN.md) so the journey resumes across sessions. Use when the user wants to design a new app's architecture, choose boundaries and a domain model, decide monolith versus microservices, or says 'how should I structure this app'. If a codebase already exists, use remove-technical-debt (aged), improve-code-quality (fresh prototype), or architecture-optimization (slow but working); if unvalidated, run create-business or create-app first. For one framework in isolation, invoke that skill directly.

## المراحل

| المرحلة | الخبير | السؤال الذي تجيب عنه | الوثيقة التي تُنتجها |
|---|---|---|---|
| 1 | [المعمارية النظيفة](../skills/clean-architecture.md) (`clean-architecture`) | Do source-code dependencies point inward — is the core testable with no DB, web, or framework? | Creates docs/ARCHITECTURE.md |
| 2 | [التصميم المبني على المجال](../skills/domain-driven-design.md) (`domain-driven-design`) | Where does the business actually split, and what does each term mean? | Extends docs/ARCHITECTURE.md |
| 3 | [تصميم الأنظمة](../skills/system-design.md) (`system-design`) | How little system does our real load actually need? | Extends docs/ARCHITECTURE.md |
| 4 | [التطبيقات كثيفة البيانات](../skills/ddia-systems.md) (`ddia-systems`) | Which data model, storage engine, and consistency does each workload need? | Extends docs/ARCHITECTURE.md |
| 5 | [فلسفة تصميم البرمجيات](../skills/software-design-philosophy.md) (`software-design-philosophy`) | Is complexity hidden behind deep modules, or is this classitis? | Extends docs/TECH-DEBT.md |
| 6 | [الجاهزية للإنتاج](../skills/release-it.md) (`release-it`) | Will it degrade gracefully when a dependency is slow or down? | Creates docs/RELIABILITY.md |
| 7 | [المبرمج العملي](../skills/pragmatic-programmer.md) (`pragmatic-programmer`) | What thin slice proves the boundaries, and what habits keep them reversible? | Extends docs/TESTING.md + docs/TECH-DEBT.md |
| 8 | [طريقة 37signals](../skills/37signals-way.md) (`37signals-way`) | What is essential for v1, and what speculative abstraction do we cut? | Extends docs/ARCHITECTURE.md + docs/TECH-DEBT.md |

## المبدأ الأساسي

**Architecture is the set of decisions that are expensive to reverse: make exactly those deliberately, and defer everything cheap.** This skill sequences the phases, asks the decision questions, and records every choice in `docs/`. The constituent skills carry the method — invoke them rather than improvising their frameworks. The whole strategy is to convert expensive decisions into cheap ones by putting a boundary in front of them, so the irreducibly expensive set stays small enough to get right with care.

## محتوى المسار كاملًا

النص الكامل: [`sources/w-skills/design-code-architecture/`](../../sources/w-skills/design-code-architecture/SKILL.md)، وللقائد في ملف واحد: [`product-agency-checker/references/skills/design-code-architecture.md`](../../product-agency-checker/references/skills/design-code-architecture.md). أقسامه:

- Core Principle
- Journey Map
- Operating Rules
- Intake
- Phases
- Optional Phases
- Common Mistakes
- Completing the Journey

المراجع المرفقة:

- [Artifact Templates — design-code-architecture](../../sources/w-skills/design-code-architecture/references/artifact-templates.md)

## المصدر

- الأصل: [wondelai/skills/design-code-architecture](https://github.com/wondelai/skills/tree/main/design-code-architecture) · الفورك: [yazeednasserw/w-skills/design-code-architecture](https://github.com/yazeednasserw/w-skills/tree/main/design-code-architecture)

[← فهرس الوثائق](../README.md)
