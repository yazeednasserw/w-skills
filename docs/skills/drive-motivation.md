# الدافع · Drive Motivation Framework

`drive-motivation` · الحزمة: الفريق والتحفيز · 6 بنود فحص · wondelai/skills v1.4.0 · MIT

> منهج دانيال بينك: الاستقلالية، والإتقان، والهدف، بدل الجزرة والعصا. يحكم على بيئة الفريق وحوافزه.

## متى تستدعيه اللجنة

- **في اللجنة الافتراضية لـ:** فريق أو عملية تصميم
- **في المسارات الموجهة:** [نمِّ تطبيقًا](../journeys/grow-app.md) (المرحلة 8)؛ [حسّن مشروعًا تجاريًا](../journeys/improve-business.md) (المرحلة 5)
- وتُستدعى دائمًا بالاسم: «مرّره على `drive-motivation`».

**وصف المهارة كما في المصدر:**

> Design motivation systems using Autonomy, Mastery, and Purpose (AMP) for products and teams. Use when the user mentions "intrinsic motivation", "gamification isnt working", "rewards arent working", "autonomy", "mastery", "purpose-driven", "my team is disengaged", or "how do I motivate people". Also trigger when designing onboarding progression, fixing broken gamification, or building team structures that sustain high performance. Covers why carrot-and-stick fails and how to build progress systems. For habit-forming product loops, see hooked-ux. For retention behavior design, see improve-retention.

## المبدأ الأساسي

**The secret to high performance isn't rewards and punishment — it's the deeply human need to direct our own lives, learn and create new things, and do better for ourselves and our world.** For any task requiring even rudimentary cognitive effort, external rewards either don't work or actively worsen performance. Intrinsic motivation — Autonomy, Mastery, Purpose (AMP) — drives lasting engagement.

## كيف تحسب الدرجة

**Goal: 10/10.** Score any motivation system (product features, team incentives, gamification, engagement loops) against the [Quick Diagnostic](#بنود-الفحص-السريع-6): start at 5, add 1 for each of the first five rows answered "yes," then **subtract 2 if the sixth row is also "yes"** — an "if-then" reward doing the motivating crowds out the rest. Bands:

- **9-10** — autonomy, mastery, and purpose all present; no if-then crowding-out.
- **5-6** — one pillar carries the system; the other two are weak or extrinsic.
- **≤3** — relies on rewards, mandates, or controlling behaviors; intrinsic motivation absent.

Always state the current score, which diagnostic rows failed, and the specific fixes to reach 10/10.

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (6)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

Audit any motivation system:

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل يختار المستخدم ماذا يفعل ومتى وكيف؟ | Can users choose what/when/how? | Autonomy violation | Add choices, flexibility, customization |
| 2 | هل يرى المستخدم تقدمه؟ | Can users see their progress? | No mastery signal | Add progress tracking, skill levels |
| 3 | هل يناسب التحدي مستوى المهارة؟ | Is challenge matched to skill? | Boredom or anxiety | Implement adaptive difficulty |
| 4 | هل توجد تغذية راجعة فورية؟ | Is there immediate feedback? | Can't improve | Add real-time response to actions |
| 5 | هل يعرف المستخدم لماذا يهم هذا؟ | Does the user know WHY this matters? | No purpose | Connect to mission, show impact |
| 6 | هل نستخدم مكافآت مشروطة («إن فعلت كذا فلك كذا»)؟ | Are we using "if-then" rewards? | Extrinsic crowding-out | Switch to "now-that" or intrinsic design |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/drive-motivation/`](../../sources/w-skills/drive-motivation/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/drive-motivation.md`](../../product-agency-checker/references/skills/drive-motivation.md). أقسامه:

- Core Principle
- Scoring
- Motivation 1.0, 2.0, and 3.0
- The Three Pillars: Autonomy, Mastery, Purpose
- AMP Applied: Product Design
- Type I vs. Type X Behavior
- Common Mistakes
- Quick Diagnostic
- Further Reading
- About the Author

المراجع التفصيلية المرفقة بالمهارة:

- [AMP Applied: Practical Applications of Autonomy, Mastery, and Purpose](../../sources/w-skills/drive-motivation/references/applications.md)
- [Autonomy: The Desire to Direct Our Own Lives](../../sources/w-skills/drive-motivation/references/autonomy.md)
- [Case Studies: Motivation Science in Practice](../../sources/w-skills/drive-motivation/references/case-studies.md)
- [The Seven Deadly Flaws of Extrinsic Rewards](../../sources/w-skills/drive-motivation/references/extrinsic-rewards.md)
- [Mastery: The Desire to Get Better at Something That Matters](../../sources/w-skills/drive-motivation/references/mastery.md)
- [Purpose: The Yearning to Serve Something Larger Than Ourselves](../../sources/w-skills/drive-motivation/references/purpose.md)
- [Type I vs. Type X: Intrinsic and Extrinsic Behavioral Styles](../../sources/w-skills/drive-motivation/references/type-i.md)

## مهارات قريبة

- [نموذج الخطّاف](hooked-ux.md) (`hooked-ux`)
- [تصميم السلوك والاحتفاظ](improve-retention.md) (`improve-retention`)

## عن المؤلف

**Daniel H. Pink** is the author of seven books, including four New York Times bestsellers. *Drive*, translated into 40+ languages, changed how organizations think about motivation, and his TED Talk on motivation science is among the most-viewed of all time. He was previously chief speechwriter for Vice President Al Gore.

## المصدر

- الأصل: [wondelai/skills/drive-motivation](https://github.com/wondelai/skills/tree/main/drive-motivation) · الفورك: [yazeednasserw/w-skills/drive-motivation](https://github.com/yazeednasserw/w-skills/tree/main/drive-motivation)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
