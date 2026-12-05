# تصميم السلوك والاحتفاظ · Behavior Design Framework

`improve-retention` · الحزمة: تصميم تجربة المستخدم · 6 بنود فحص · wondelai/skills v1.4.0 · MIT

> يشخص ضعف الاحتفاظ بمعادلة بي جي فوغ: السلوك = الدافع × القدرة × المحفز (B=MAP)، ثم يقلل الجهد ويضبط توقيت المحفزات ويبني عادات صغيرة.

## متى تستدعيه اللجنة

- **في اللجنة الافتراضية لـ:** منتج قائم (منصة أو SaaS)
- **إضافة عند الحاجة في:** تطبيق جوال أو شاشة
- **في المسارات الموجهة:** [نمِّ تطبيقًا](../journeys/grow-app.md) (المرحلة 2)
- وتُستدعى دائمًا بالاسم: «مرّره على `improve-retention`».

**وصف المهارة كما في المصدر:**

> Diagnose and fix retention problems using behavior design (B=MAP). Use when the user mentions "users sign up but dont stick around", "activation rate", "onboarding friction", "retention metrics", "why users dont complete", "churn analysis", or "aha moment". Also trigger when analyzing cohort retention curves, designing activation milestones, reducing time-to-value for new users, or investigating why users quit after their first session. Covers the Ability Chain, prompt design, and tiny behaviors that compound. For habit loops and variable rewards, see hooked-ux. For intrinsic motivation, see drive-motivation.

## المبدأ الأساسي

**The Fogg Behavior Model** = B=MAP. Behavior happens when Motivation, Ability, and a Prompt converge at the same moment.

```
            HIGH ┃
                 ┃   ★ Behavior happens
                 ┃  (above the Action Line)
                 ┃
  Motivation     ┃━━━━━━━━━━━━━━━━━━━━━━━ ← Action Line
                 ┃
                 ┃   ✗ Behavior fails
                 ┃  (below the Action Line)
            LOW  ┃
                 ┗━━━━━━━━━━━━━━━━━━━━━━━━━
                 HARD                    EASY
                        Ability
```

**The Action Line:** When motivation and ability are sufficient, a prompt causes the behavior; below the line, no prompt works. High motivation compensates for low ability and vice versa. The reliable strategy is making behaviors easier (move right), not pumping up motivation (move up).

See: [references/behavior-model.md](../../sources/w-skills/improve-retention/references/behavior-model.md) when you need the curve mechanics behind this model — the full Action Line math, behavior types (dot/span/path), and a step-by-step failure diagnostic for a behavior that isn't happening.

## كيف تحسب الدرجة

**Goal: 10/10.** The six Quick Diagnostic rows are the single source of score-movers. Rate each pass/fail, then start at 10 and subtract per failing row: low motivation or below the Action Line (rows 1-2) cost **-2** each; prompts, celebration, bottleneck, and scaling (rows 3-6) cost **-1.5** each. A design that passes all six scores 10; one that fails every row scores 0. Map to bands: **9-10** = behavior reliably crosses the Action Line at low motivation, prompts are event/anchor-tied, key actions are celebrated; **5-6** = depends on a motivation spike or optimizes a non-bottleneck factor; **<=3** = core action below the Action Line, prompts are spam, no habit wiring. Always state the score and name the specific failing rows.

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (6)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل يستطيع المستخدم الجديد أداء الفعل الأساسي في أقل من 60 ثانية؟ | Can a new user do the core action in under 60 seconds? | Ability too low | Friction audit; shrink to Starter Step |
| 2 | هل يعمل المنتج حين يكون الدافع منخفضًا؟ | Does the product work when motivation is low? | Design depends on spikes | Redesign core behaviors for minimal motivation |
| 3 | هل المحفزات مرتبطة بأحداث حقيقية أو مراسٍ في يوم المستخدم؟ | Are prompts tied to real events or anchors? | Prompts feel like spam | Switch to event-based or anchor-based prompts |
| 4 | هل توجد تغذية راجعة فورية بعد الأفعال الرئيسية؟ | Is there immediate feedback after key actions? | No celebration = no habit wiring | Add success states, progress, social feedback |
| 5 | هل وجدت أضعف حلقة في سلسلة القدرة؟ | Have you found the weakest Ability Chain link? | Optimizing the wrong thing | Rate each of the six factors 1-5 for the core behavior |
| 6 | هل يتدرج المستخدمون طبيعيًا من سلوكيات صغيرة جدًا؟ | Do users scale naturally from tiny behaviors? | Forcing complexity too early | Starter Steps; let behaviors grow organically |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/improve-retention/`](../../sources/w-skills/improve-retention/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/improve-retention.md`](../../product-agency-checker/references/skills/improve-retention.md). أقسامه:

- Core Principle
- Scoring
- The Three Elements
- Tiny Habits Method
- Behavior Design Process
- The Action Line
- Common Mistakes
- Quick Diagnostic
- Further Reading
- About the Author

المراجع التفصيلية المرفقة بالمهارة:

- [The Ability Chain](../../sources/w-skills/improve-retention/references/ability-chain.md)
- [The Fogg Behavior Model (B=MAP)](../../sources/w-skills/improve-retention/references/behavior-model.md)
- [Case Studies: Products Through Fogg's Lens](../../sources/w-skills/improve-retention/references/case-studies.md)
- [Motivation Waves](../../sources/w-skills/improve-retention/references/motivation-waves.md)
- [Product Applications of B=MAP](../../sources/w-skills/improve-retention/references/product-applications.md)
- [Prompt Design](../../sources/w-skills/improve-retention/references/prompt-design.md)
- [Tiny Habits Method](../../sources/w-skills/improve-retention/references/tiny-habits.md)

## مهارات قريبة

- [نموذج الخطّاف](hooked-ux.md) (`hooked-ux`)
- [الدافع](drive-motivation.md) (`drive-motivation`)

## عن المؤلف

**BJ Fogg, PhD** founded the Behavior Design Lab at Stanford University, where he has researched behavior change since 1998. He created the Fogg Behavior Model (B=MAP), coined the term "behavior design", and trained thousands of innovators — including Instagram co-founder Mike Krieger. *Tiny Habits* distills two decades of that research: lasting change comes from behaviors that are tiny, anchored, and celebrated.

## المصدر

- الأصل: [wondelai/skills/improve-retention](https://github.com/wondelai/skills/tree/main/improve-retention) · الفورك: [yazeednasserw/w-skills/improve-retention](https://github.com/yazeednasserw/w-skills/tree/main/improve-retention)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
