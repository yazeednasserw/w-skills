# نموذج الخطّاف · Hook Model Framework

`hooked-ux` · الحزمة: تصميم تجربة المستخدم · 4 بنود فحص · wondelai/skills v1.5.1 · MIT

> حلقة العادة عند نير إيال: محفز، ثم فعل، ثم مكافأة متغيرة، ثم استثمار. يحكم هل في المنتج حلقة تعيد المستخدم بقيمة حقيقية لا بالتلاعب.

## متى تستدعيه اللجنة

- **إضافة عند الحاجة في:** منتج قائم (منصة أو SaaS)، تطبيق جوال أو شاشة
- **في المسارات الموجهة:** [نمِّ تطبيقًا](../journeys/grow-app.md) (المرحلة 1)
- وتُستدعى دائمًا بالاسم: «مرّره على `hooked-ux`».

**وصف المهارة كما في المصدر:**

> Design habit-forming product loops using the Hook Model (Trigger, Action, Variable Reward, Investment). Use when the user mentions "users arent coming back", "habit formation", "engagement loops", "habit zone", or "the manipulation matrix". Also trigger when designing notification or re-engagement strategies, building streaks or progress systems, or analyzing why users stop after signup. Covers ethics evaluation and onboarding for habits. For friction reduction and B=MAP, see improve-retention. For viral sharing, see contagious.

## المبدأ الأساسي

**The Hook Model** = a four-phase loop that connects the user's problem to your solution frequently enough to form a habit, moving usage from deliberate to automatic.

```
Trigger → Action → Variable Reward → Investment
    ↑                                      │
    └──────────────────────────────────────┘
```

## كيف تحسب الدرجة

**Goal: 10/10.** When reviewing or creating product engagement mechanics, score the loop by the four Quick Diagnostic rows (internal trigger, dead-simple action, variable reward, investment loads next trigger): each row earns 2 (fully satisfied), 1 (partial), or 0 (absent), then `score = round(total / 8 × 10)`. Then apply the ethics gate: if the Manipulation Matrix places the product as Dealer (or it hits any "When NOT to Use" condition), cap the score at 3 regardless of mechanics. Bands: 9-10 = complete loop, internal trigger identified, ethics clear; 5-6 = loop runs but leans on external triggers or predictable rewards; <=3 = broken loop or extractive design. Always state the current score and the specific diagnostic rows blocking 10/10.

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (4)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

Audit any product feature:

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | ما المحفز الداخلي؟ | What's the internal trigger? | Users need reminders to use it | Research user emotions |
| 2 | هل الفعل بسيط جدًا؟ | Is the action dead simple? | Users start but don't complete | Remove friction |
| 3 | هل المكافأة متغيرة؟ | Is the reward variable? | Users get bored | Add unpredictability |
| 4 | هل يجهّز الاستثمار المحفز التالي؟ | Does investment load next trigger? | Users don't return | Connect investment to triggers |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/hooked-ux/`](../../sources/w-skills/hooked-ux/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/hooked-ux.md`](../../product-agency-checker/references/skills/hooked-ux.md). أقسامه:

- Core Principle
- Scoring
- The Four Phases
- The Habit Zone
- Habit Testing
- The Manipulation Matrix
- Onboarding Audit Checklist
- Common Mistakes
- Quick Diagnostic
- Further Reading
- About the Author

المراجع التفصيلية المرفقة بالمهارة:

- [Hook Model Case Studies](../../sources/w-skills/hooked-ux/references/case-studies.md)
- [Ethical Boundaries in Habit-Forming Design](../../sources/w-skills/hooked-ux/references/ethical-boundaries.md)
- [Habit Testing Framework](../../sources/w-skills/hooked-ux/references/habit-testing.md)
- [Neuroscience Foundations of Habit](../../sources/w-skills/hooked-ux/references/neuroscience-foundations.md)
- [Hook Model Product Applications](../../sources/w-skills/hooked-ux/references/product-applications.md)
- [Variable Rewards in the Hook Model](../../sources/w-skills/hooked-ux/references/rewards.md)
- [Triggers in the Hook Model](../../sources/w-skills/hooked-ux/references/triggers.md)

## مهارات قريبة

- [تصميم السلوك والاحتفاظ](improve-retention.md) (`improve-retention`)

## عن المؤلف

**Nir Eyal** taught at Stanford Graduate School of Business and the Hasso Plattner Institute of Design, after working in the gaming and advertising industries where he saw habit psychology firsthand. *Hooked* distills that research into a framework used by product teams from startups to Fortune 500s; his follow-up *Indistractable* addresses resisting the same triggers.

## المصدر

- الأصل: [wondelai/skills/hooked-ux](https://github.com/wondelai/skills/tree/main/hooked-ux) · الفورك: [yazeednasserw/w-skills/hooked-ux](https://github.com/yazeednasserw/w-skills/tree/main/hooked-ux)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
