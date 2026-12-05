# تجربة المستخدم الرشيقة · Lean UX Framework

`lean-ux` · الحزمة: تصميم تجربة المستخدم · 8 بنود فحص · wondelai/skills v1.4.0 · MIT

> فرضيات بدل المتطلبات، ومخرجات خفيفة بدل الوثائق الثقيلة، وتجارب سريعة وعمل تشاركي (جيف غوثلف). يحكم على طريقة عمل فريق التصميم أكثر من الواجهة نفسها.

## متى تستدعيه اللجنة

- **في اللجنة الافتراضية لـ:** فريق أو عملية تصميم
- **إضافة عند الحاجة في:** خدمة حكومية رقمية (مثل قوى)
- **في المسارات الموجهة:** [نمِّ تطبيقًا](../journeys/grow-app.md) (المرحلة 4)
- وتُستدعى دائمًا بالاسم: «مرّره على `lean-ux`».

**وصف المهارة كما في المصدر:**

> Apply lean thinking to UX: hypothesis-driven design, collaborative sketching, and rapid experiments instead of heavy deliverables. Use when the user mentions "Lean UX", "design hypothesis", "outcome over output", "design studio method", "assumption mapping", "lightweight research", "too much design documentation", or "get the team designing together". Also trigger when reducing design-documentation overhead, getting cross-functional teams to co-design, or running fast usability experiments. Covers hypothesis statements, MVPs for UX, and cross-functional collaboration. For Build-Measure-Learn, see lean-startup. For usability audits, see ux-heuristics.

## المبدأ الأساسي

**Outcomes over outputs.** The value of a design is measured not by the fidelity of the deliverable but by the change in user behavior it produces.

**The foundation:** Traditional UX waterfalls requirements into wireframes, mockups, specs, and code—losing context and hiding untested assumptions at every handoff. Lean UX compresses the distance between idea and evidence: declare assumptions, form hypotheses, run the smallest possible experiment, and let real user behavior settle the argument. Shared understanding replaces documentation; learning velocity replaces pixel perfection.

## كيف تحسب الدرجة

**Goal: 10/10.** Score a UX process, design plan, or team workflow by the eight-row Quick Diagnostic below: award ~1.25 points per row answered "yes" (8 yeses = 10). Bands:

- **9-10** — assumptions declared, hypotheses with pre-committed success criteria, lowest-fidelity experiments, whole-team design, weekly research, outcome (not output) metrics, dual-track agile, and a recently invalidated hypothesis on the books.
- **5-6** — hypotheses exist but criteria are vague or fidelity is over-invested; design and research still partly siloed.
- **<=3** — heavy deliverables, untested assumptions, output-counting, no experiment log.

Always state the current score, the diagnostic rows that failed, and the specific fix for each.

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (8)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

Audit any UX process or design plan:

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل الافتراضات معلنة صراحة؟ | Are assumptions explicitly declared? | Hidden assumptions drive decisions | Run an assumption mapping workshop |
| 2 | هل توجد فرضية قابلة للاختبار؟ | Is there a testable hypothesis? | Building on opinion | Write hypothesis in standard format before designing |
| 3 | هل التجربة بأدنى دقة تجيب عن السؤال؟ | Is the experiment the lowest fidelity that answers the question? | Over-investing before learning | Downgrade to paper prototype or smoke test |
| 4 | هل يشارك الفريق كله في التصميم؟ | Does the whole team participate in design? | Handoff waste and misalignment | Schedule a Design Studio session |
| 5 | هل يجري البحث في كل دورة عمل (sprint)؟ | Is research happening every sprint? | Feedback loop too slow | Establish a weekly testing cadence |
| 6 | هل تتابعون النتائج لا المخرجات فقط؟ | Are you tracking outcomes, not just outputs? | Shipping without learning | Define behavior-change metrics per feature |
| 7 | هل يندمج عمل التصميم في دورة Agile بسلاسة؟ | Does UX work feed into Agile smoothly? | Design bottleneck or sprint-zero trap | Implement dual-track agile with staggered sprints |
| 8 | هل تستطيع الإشارة إلى فرضية نُفيت مؤخرًا؟ | Can you point to a recently invalidated hypothesis? | Not learning; confirmation bias | Review the experiment log and celebrate a pivot |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/lean-ux/`](../../sources/w-skills/lean-ux/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/lean-ux.md`](../../product-agency-checker/references/skills/lean-ux.md). أقسامه:

- Core Principle
- Scoring
- Framework
- Common Mistakes
- Quick Diagnostic
- Further Reading
- About the Authors

المراجع التفصيلية المرفقة بالمهارة:

- [Agile Integration for Lean UX](../../sources/w-skills/lean-ux/references/agile-integration.md)
- [Case Studies: Lean UX in Practice](../../sources/w-skills/lean-ux/references/case-studies.md)
- [Collaborative Design in Lean UX](../../sources/w-skills/lean-ux/references/collaborative-design.md)
- [Experiment Patterns for Lean UX](../../sources/w-skills/lean-ux/references/experiment-patterns.md)
- [Hypothesis Canvas](../../sources/w-skills/lean-ux/references/hypothesis-canvas.md)
- [Outcome Metrics for Lean UX](../../sources/w-skills/lean-ux/references/outcome-metrics.md)

## مهارات قريبة

- [الشركة الناشئة الرشيقة](lean-startup.md) (`lean-startup`)
- [مبادئ قابلية الاستخدام](ux-heuristics.md) (`ux-heuristics`)

## المصدر

- الأصل: [wondelai/skills/lean-ux](https://github.com/wondelai/skills/tree/main/lean-ux) · الفورك: [yazeednasserw/w-skills/lean-ux](https://github.com/yazeednasserw/w-skills/tree/main/lean-ux)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
