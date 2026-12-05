# رفع التحويل · Conversion Optimization

`conversion-optimization` · الحزمة: المسارات الموجهة · 7 مراحل · wondelai/skills v1.0.0 · MIT

> من مسار يتسرب منه الزوار (هبوط، أو تسجيل، أو دفع، أو تهيئة) إلى قمع مقاس ومختبر.

## كيف يستعمله القائد

حين يطلب المستخدم أن «ينشئ» أو «يحسّن» أو «ينمّي» شيئًا من هذا النوع، يأخذ القائد ترتيب المراحل أدناه لاختيار اللجنة وترتيب التقرير: كل مرحلة خبير يُمرَّر عليه الموضوع ببنود فحصه، وسؤال المرحلة يصبح عنوان قسمه في التقرير.

**وصف المسار كما في المصدر:**

> Guided journey from a leaking conversion flow - landing page, signup, checkout, or in-app onboarding - to a measured, tested funnel. Orchestrates six skills phase by phase - lean-analytics, cro-methodology, storybrand-messaging, hundred-million-offers, influence-psychology, design-everyday-things - each phase carries its full method inline so it runs standalone, asking the user questions at every decision point and recording results in the project docs/ folder (FUNNEL.md, METRICS.md, EXPERIMENTS.md, CONVERSION-OPTIMIZATION-PLAN.md) so the journey resumes across sessions. Use when the user wants to raise conversion on a specific flow, fix checkout or signup abandonment, diagnose onboarding drop-off, or says 'people start but never finish'. With no site yet, use create-website; for a whole-site look, message, and speed audit, improve-website; if the flow converts but needs traffic, grow-website; for in-product engagement and retention, improve-app. For one framework in isolation, invoke that skill directly.

## المراحل

| المرحلة | الخبير | السؤال الذي تجيب عنه | الوثيقة التي تُنتجها |
|---|---|---|---|
| 1 | [التحليلات الرشيقة](../skills/lean-analytics.md) (`lean-analytics`) | Where does the flow actually leak, and what is the one metric? | Extends docs/METRICS.md — GATE |
| 2 | [منهجية رفع التحويل](../skills/cro-methodology.md) (`cro-methodology`) | Why do people drop at the leak — which objections and friction? | Creates docs/FUNNEL.md; extends docs/EXPERIMENTS.md — GATE |
| 3 | [رسالة StoryBrand](../skills/storybrand-messaging.md) (`storybrand-messaging`) | Does the leaking step promise the visitor's own desired outcome in five seconds? | Extends docs/POSITIONING.md + docs/FUNNEL.md + docs/EXPERIMENTS.md |
| 4 | [العرض الذي لا يُرفض](../skills/hundred-million-offers.md) (`hundred-million-offers`) | Is the offer at the conversion point worth acting on now? | Extends docs/OFFER.md + docs/EXPERIMENTS.md |
| 5 | [علم نفس التأثير](../skills/influence-psychology.md) (`influence-psychology`) | Is there honest proof at every point of doubt? | Extends docs/FUNNEL.md + docs/EXPERIMENTS.md |
| 6 | [تصميم الأشياء اليومية](../skills/design-everyday-things.md) (`design-everyday-things`) | Can a visitor who decided to act complete the flow without stumbling? | Extends docs/FUNNEL.md + docs/DESIGN.md + docs/EXPERIMENTS.md |
| 7 | [منهجية رفع التحويل](../skills/cro-methodology.md) (`cro-methodology`) | Will we know the fix worked — pre-committed metric, sample size, no peeking? | Extends docs/EXPERIMENTS.md + docs/METRICS.md |

## المبدأ الأساسي

**Find the leak with numbers, learn the reason from customers, fix message → offer → proof → friction
in that order, and prove every fix with a pre-committed test.** The order is causal: a number tells
you *where*, only research tells you *why*, motivation must be raised before friction-cutting pays,
and an untested fix is a guess that compounds. This skill sequences the phases, asks the decision
questions, and records every choice in `docs/`. The constituent skills carry the method — invoke them
rather than improvising their frameworks.

## محتوى المسار كاملًا

النص الكامل: [`sources/w-skills/conversion-optimization/`](../../sources/w-skills/conversion-optimization/SKILL.md)، وللقائد في ملف واحد: [`product-agency-checker/references/skills/conversion-optimization.md`](../../product-agency-checker/references/skills/conversion-optimization.md). أقسامه:

- Core Principle
- Journey Map
- Operating Rules
- Intake
- Phases
- Optional Phases
- Common Mistakes
- Completing the Journey

المراجع المرفقة:

- [conversion-optimization artifact templates](../../sources/w-skills/conversion-optimization/references/artifact-templates.md)
- [conversion-optimization phase methods](../../sources/w-skills/conversion-optimization/references/methods.md)

## المصدر

- الأصل: [wondelai/skills/conversion-optimization](https://github.com/wondelai/skills/tree/main/conversion-optimization) · الفورك: [yazeednasserw/w-skills/conversion-optimization](https://github.com/yazeednasserw/w-skills/tree/main/conversion-optimization)

[← فهرس الوثائق](../README.md)
