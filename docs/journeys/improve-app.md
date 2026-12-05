# حسّن تطبيقًا · Improve an App

`improve-app` · الحزمة: المسارات الموجهة · 9 مراحل · wondelai/skills v2.0.2 · MIT

> من تطبيق يعمل لكنه خشن إلى منتج يناسب المهمة، ويسير بلا احتكاك، ويُقرأ بوضوح، ويقنع بصدق.

## كيف يستعمله القائد

حين يطلب المستخدم أن «ينشئ» أو «يحسّن» أو «ينمّي» شيئًا من هذا النوع، يأخذ القائد ترتيب المراحل أدناه لاختيار اللجنة وترتيب التقرير: كل مرحلة خبير يُمرَّر عليه الموضوع ببنود فحصه، وسؤال المرحلة يصبح عنوان قسمه في التقرير.

**وصف المسار كما في المصدر:**

> Guided journey from a shipped app that works but feels rough to a product that fits the job, flows without friction, reads clearly, and persuades honestly. Orchestrates nine skills phase by phase - jobs-to-be-done, ux-heuristics, design-everyday-things, refactoring-ui, microinteractions, made-to-stick, influence-psychology, high-perf-browser, steve-jobs-design-review - asking the user questions at every decision point and recording results in the project docs/ folder (CUSTOMER.md, DESIGN.md, POSITIONING.md, IMPROVE-APP-PLAN.md) so the journey resumes across sessions. Use when the user wants to fix a clunky product, cut UX friction, sharpen in-app copy, or says 'the app works but feels rough'. Not for code, tests, or hardening - use improve-code-quality (fresh prototype) or remove-technical-debt (aged); no app yet, create-app; needs growth loops, grow-app; marketing-site friction, improve-website; one leaking flow, conversion-optimization. For one framework in isolation, invoke that skill directly.

## المراحل

| المرحلة | الخبير | السؤال الذي تجيب عنه | الوثيقة التي تُنتجها |
|---|---|---|---|
| 1 | [المهمة المطلوب إنجازها](../skills/jobs-to-be-done.md) (`jobs-to-be-done`) | What job is the app hired for, and where does it underdeliver? | Extends docs/CUSTOMER.md — GATE |
| 2 | [مبادئ قابلية الاستخدام](../skills/ux-heuristics.md) (`ux-heuristics`) | Where does the interface make users stop and think? | Extends docs/DESIGN.md, docs/EXPERIMENTS.md |
| 3 | [تصميم الأشياء اليومية](../skills/design-everyday-things.md) (`design-everyday-things`) | Where do users act wrong because the design misled them? | Extends docs/DESIGN.md, docs/EXPERIMENTS.md |
| 4 | [إعادة هيكلة الواجهة](../skills/refactoring-ui.md) (`refactoring-ui`) | Does the app look as clear as it works? | Extends docs/DESIGN.md, docs/EXPERIMENTS.md |
| 5 | [التفاعلات الدقيقة](../skills/microinteractions.md) (`microinteractions`) | Does every action feel alive, or dead? | Extends docs/DESIGN.md, docs/EXPERIMENTS.md |
| 6 | [أفكار تلتصق](../skills/made-to-stick.md) (`made-to-stick`) | Do the in-app words land, or read as jargon? | Extends docs/POSITIONING.md, docs/EXPERIMENTS.md |
| 7 | [علم نفس التأثير](../skills/influence-psychology.md) (`influence-psychology`) | Do the paywall and upgrade moments persuade honestly? | Extends docs/POSITIONING.md, docs/EXPERIMENTS.md |
| 8 | [أداء الشبكة في المتصفح](../skills/high-perf-browser.md) (`high-perf-browser`) | Does the app feel fast where users touch it? | Extends docs/DESIGN.md, docs/EXPERIMENTS.md |
| 9 | [مراجعة ستيف جوبز](../skills/steve-jobs-design-review.md) (`steve-jobs-design-review`) | Is the whole experience insanely great, or just better? | Extends docs/PRODUCT.md, docs/DESIGN.md, docs/EXPERIMENTS.md |

## المبدأ الأساسي

**Fix what users feel, in evidence order: re-anchor on the job the app is hired for, remove friction before
polish, sharpen the words, persuade honestly, and end with a review brutal enough to cut.** A prettier
screen on a confusing flow loses users at the same rate — the order of the phases is the whole game.

This skill sequences the phases, asks the decision questions, and records what you decide. The nine
constituent skills carry the method — invoke them rather than improvising their frameworks.

## محتوى المسار كاملًا

النص الكامل: [`sources/w-skills/improve-app/`](../../sources/w-skills/improve-app/SKILL.md)، وللقائد في ملف واحد: [`product-agency-checker/references/skills/improve-app.md`](../../product-agency-checker/references/skills/improve-app.md). أقسامه:

- Core Principle
- Journey Map
- Operating Rules
- Intake
- Phases
- Optional Phases
- Common Mistakes
- Completing the Journey

المراجع المرفقة:

- [improve-app artifact templates](../../sources/w-skills/improve-app/references/artifact-templates.md)

## المصدر

- الأصل: [wondelai/skills/improve-app](https://github.com/wondelai/skills/tree/main/improve-app) · الفورك: [yazeednasserw/w-skills/improve-app](https://github.com/yazeednasserw/w-skills/tree/main/improve-app)

[← فهرس الوثائق](../README.md)
