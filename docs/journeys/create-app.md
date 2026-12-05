# أنشئ تطبيقًا · Create an App

`create-app` · الحزمة: المسارات الموجهة · 10 مراحل · wondelai/skills v1.0.1 · MIT

> من فكرة تطبيق إلى نسخة أولى مختبرة بمعمارية نظيفة وإيقاع تسليم مستدام.

## كيف يستعمله القائد

حين يطلب المستخدم أن «ينشئ» أو «يحسّن» أو «ينمّي» شيئًا من هذا النوع، يأخذ القائد ترتيب المراحل أدناه لاختيار اللجنة وترتيب التقرير: كل مرحلة خبير يُمرَّر عليه الموضوع ببنود فحصه، وسؤال المرحلة يصبح عنوان قسمه في التقرير.

**وصف المسار كما في المصدر:**

> Guided journey from a raw app idea to a validated, cleanly architected first version that ships on a sustainable cadence. Orchestrates ten skills phase by phase - lean-startup, design-sprint, clean-architecture, domain-driven-design, clean-code, pragmatic-programmer, system-design, ios-hig-design, 37signals-way, software-design-philosophy - asking the user questions at every decision point and recording results in the project docs/ folder (PRODUCT.md, ARCHITECTURE.md, EXPERIMENTS.md, CREATE-APP-PLAN.md) so the journey resumes across sessions. Use when the user wants to build a new app, validate an idea before writing code, architect an MVP that will not need a rewrite, or says 'help me build my app the right way'. App already exists: use improve-app or grow-app. Business idea not yet validated: run create-business first. Marketing site only: use create-website. Architecture-only question: design-code-architecture. For one framework in isolation, invoke that skill directly.

## المراحل

| المرحلة | الخبير | السؤال الذي تجيب عنه | الوثيقة التي تُنتجها |
|---|---|---|---|
| 1 | [الشركة الناشئة الرشيقة](../skills/lean-startup.md) (`lean-startup`) | Is the riskiest assumption true, and what is the MVP? | Creates docs/PRODUCT.md + docs/EXPERIMENTS.md |
| 2 | [سباق التصميم](../skills/design-sprint.md) (`design-sprint`) | What should the core flow be? | Creates docs/DESIGN.md, extends docs/EXPERIMENTS.md — awaiting-evidence |
| 3 | [المعمارية النظيفة](../skills/clean-architecture.md) (`clean-architecture`) | What boundaries keep options open? | Creates docs/ARCHITECTURE.md |
| 4 | [التصميم المبني على المجال](../skills/domain-driven-design.md) (`domain-driven-design`) | What does the code mean? | Extends docs/ARCHITECTURE.md |
| 5 | [الكود النظيف](../skills/clean-code.md) (`clean-code`) | Is each function readable and tested? | Creates docs/TESTING.md |
| 6 | [المبرمج العملي](../skills/pragmatic-programmer.md) (`pragmatic-programmer`) | Which habits keep it healthy? | Extends docs/TESTING.md + docs/TECH-DEBT.md |
| 7 | [تصميم الأنظمة](../skills/system-design.md) (`system-design`) | How big must it really be? | Extends docs/ARCHITECTURE.md |
| 8 | [إرشادات أبل للواجهات](../skills/ios-hig-design.md) (`ios-hig-design`) | Does it feel native on iOS? | Extends docs/DESIGN.md — iOS only |
| 9 | [طريقة 37signals](../skills/37signals-way.md) (`37signals-way`) | What ships, and what is cut? | Extends docs/PRODUCT.md + docs/STRATEGY.md |
| 10 | [فلسفة تصميم البرمجيات](../skills/software-design-philosophy.md) (`software-design-philosophy`) | Where is complexity hiding? | Extends docs/TECH-DEBT.md + docs/ARCHITECTURE.md |

## المبدأ الأساسي

**Validate fast while keeping options open: make the expensive-to-reverse decisions early and defer everything cheap.** Spend scarce early effort on the few things that compound — the riskiest assumption, the dependency boundaries, the domain language — and aggressively avoid waste everywhere else.

This skill sequences the phases, asks the questions, and records the decisions; the constituent skills carry the method. Invoke them rather than improvising their frameworks.

## محتوى المسار كاملًا

النص الكامل: [`sources/w-skills/create-app/`](../../sources/w-skills/create-app/SKILL.md)، وللقائد في ملف واحد: [`product-agency-checker/references/skills/create-app.md`](../../product-agency-checker/references/skills/create-app.md). أقسامه:

- Core Principle
- Journey Map
- Operating Rules
- Intake
- Phases
- Optional Phases
- Common Mistakes
- Completing the Journey

المراجع المرفقة:

- [create-app artifact templates](../../sources/w-skills/create-app/references/artifact-templates.md)

## المصدر

- الأصل: [wondelai/skills/create-app](https://github.com/wondelai/skills/tree/main/create-app) · الفورك: [yazeednasserw/w-skills/create-app](https://github.com/yazeednasserw/w-skills/tree/main/create-app)

[← فهرس الوثائق](../README.md)
