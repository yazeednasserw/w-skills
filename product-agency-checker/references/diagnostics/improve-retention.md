# Behavior Design Framework (`improve-retention`)
الحزمة: تصميم تجربة المستخدم · wondelai/skills v1.4.0 · MIT

**متى تُستخدم:** Diagnose and fix retention problems using behavior design (B=MAP). Use when the user mentions "users sign up but dont stick around", "activation rate", "onboarding friction", "retention metrics", "why users dont complete", "churn analysis", or "aha moment". Also trigger when analyzing cohort retention curves, designing activation milestones, reducing time-to-value for new users, or investigating why users quit after their first session. Covers the Ability Chain, prompt design, and tiny behaviors that compound. For habit loops and variable rewards, see hooked-ux. For intrinsic motivation, see drive-motivation.

**المبدأ الأساسي:** **The Fogg Behavior Model** = B=MAP. Behavior happens when Motivation, Ability, and a Prompt converge at the same moment.

## Scoring
**Goal: 10/10.** The six Quick Diagnostic rows are the single source of score-movers. Rate each pass/fail, then start at 10 and subtract per failing row: low motivation or below the Action Line (rows 1-2) cost **-2** each; prompts, celebration, bottleneck, and scaling (rows 3-6) cost **-1.5** each. A design that passes all six scores 10; one that fails every row scores 0. Map to bands: **9-10** = behavior reliably crosses the Action Line at low motivation, prompts are event/anchor-tied, key actions are celebrated; **5-6** = depends on a motivation spike or optimizes a non-bottleneck factor; **<=3** = core action below the Action Line, prompts are spam, no habit wiring. Always state the score and name the specific failing rows.

## Quick Diagnostic (6 بنود)
| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل يستطيع المستخدم الجديد أداء الفعل الأساسي في أقل من 60 ثانية؟ | Can a new user do the core action in under 60 seconds? | Ability too low | Friction audit; shrink to Starter Step |
| 2 | هل يعمل المنتج حين يكون الدافع منخفضًا؟ | Does the product work when motivation is low? | Design depends on spikes | Redesign core behaviors for minimal motivation |
| 3 | هل المحفزات مرتبطة بأحداث حقيقية أو مراسٍ في يوم المستخدم؟ | Are prompts tied to real events or anchors? | Prompts feel like spam | Switch to event-based or anchor-based prompts |
| 4 | هل توجد تغذية راجعة فورية بعد الأفعال الرئيسية؟ | Is there immediate feedback after key actions? | No celebration = no habit wiring | Add success states, progress, social feedback |
| 5 | هل وجدت أضعف حلقة في سلسلة القدرة؟ | Have you found the weakest Ability Chain link? | Optimizing the wrong thing | Rate each of the six factors 1-5 for the core behavior |
| 6 | هل يتدرج المستخدمون طبيعيًا من سلوكيات صغيرة جدًا؟ | Do users scale naturally from tiny behaviors? | Forcing complexity too early | Starter Steps; let behaviors grow organically |
