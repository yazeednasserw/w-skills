# التفاعلات الدقيقة · Microinteractions Framework

`microinteractions` · الحزمة: تصميم تجربة المستخدم · 8 بنود فحص · wondelai/skills v1.4.1 · MIT

> إطار دان سافر لكل تفاعل صغير: المحفز، والقواعد، والتغذية الراجعة، والحلقات والأوضاع. يحكم على الأزرار والحقول والتحميل والتأكيد ورسائل الخطأ.

## متى تستدعيه اللجنة

- **في اللجنة الافتراضية لـ:** تطبيق جوال أو شاشة، خدمة حكومية رقمية (مثل قوى)
- **في المسارات الموجهة:** [نمِّ تطبيقًا](../journeys/grow-app.md) (المرحلة 7)؛ [حسّن تطبيقًا](../journeys/improve-app.md) (المرحلة 5)
- وتُستدعى دائمًا بالاسم: «مرّره على `microinteractions`».

**وصف المهارة كما في المصدر:**

> Design the small details -- triggers, rules, feedback, loops and modes -- that separate good products from great ones. Use when the user mentions "microinteraction", "button feedback", "loading state", "toggle design", "animation detail", "state transitions", "input feedback", "the interface feels dead", "make the UI feel responsive", or "add polish to interactions". Also trigger when designing form-validation responses, progress indicators, confirmation dialogs, or any element where the user expects immediate feedback. Covers trigger design, state rules, feedback mechanisms, and progressive loops. For overall UI polish, see refactoring-ui. For affordance design, see design-everyday-things.

## المبدأ الأساسي

**The difference between a product you tolerate and a product you love is almost always in the microinteractions.** A microinteraction is a contained moment built around a single use case -- changing a setting, syncing data, picking a password -- so small that users rarely think about it consciously, but they feel it. Every microinteraction follows the same four-part structure: a Trigger initiates it, Rules determine what happens, Feedback shows what is happening, and Loops & Modes define its long-term behavior.

## كيف تحسب الدرجة

**Goal: 10/10.** Score by how many of the 8 Quick Diagnostic rows the microinteraction passes — `score = round(passed / 8 × 10)`, then read the band:
- **9-10** = passes all 8 rows: deliberate discoverable trigger with visible states, simple predictable rules, sub-100ms feedback scaled to event significance, evolves over time, mode-free or mode-visible, learnable without help.
- **5-6** = 4-5 rows pass: it works but has a generic feel -- e.g. feedback exists but is uniform, or the trigger lacks distinct states.
- **<=3** = 2 or fewer rows pass: missing feedback, invisible triggers, or hidden modes that break trust.

Always state the current score, which diagnostic rows failed, and the specific fix for each.

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (8)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

Audit any microinteraction:

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل يوجد محفز واضح يسهل اكتشافه؟ | Is there a clear, discoverable trigger? | Users cannot initiate the interaction | Add a visible control or affordance |
| 2 | هل يُظهر المحفز حالته الحالية؟ | Does the trigger show its current state? | Users cannot tell if it is on, off, or loading | Add distinct visual states for every trigger state |
| 3 | هل القواعد بسيطة ويمكن توقعها؟ | Are the rules simple and predictable? | Users are confused by what happened | Simplify rules; match platform conventions |
| 4 | هل توجد تغذية راجعة فورية؟ | Is there immediate feedback? | Users question whether their action worked | Add visual response within 100ms |
| 5 | هل تتناسب التغذية الراجعة مع أهمية الحدث؟ | Does feedback match the event's significance? | Small actions feel dramatic, or big results feel trivial | Scale feedback to event importance |
| 6 | هل يتطور التفاعل مع الوقت؟ | Does the interaction evolve over time? | Power users still see beginner hints | Add progressive reduction through long loops |
| 7 | هل التفاعل خالٍ من الأوضاع غير الضرورية؟ | Is the interaction free of unnecessary modes? | Users perform the wrong action in the wrong mode | Remove modes or make the current mode highly visible |
| 8 | هل يفهمه مستخدم لأول مرة دون مساعدة؟ | Could a first-time user figure it out without help? | Interaction needs explanation | Simplify or add a one-time hint via long loop |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/microinteractions/`](../../sources/w-skills/microinteractions/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/microinteractions.md`](../../product-agency-checker/references/skills/microinteractions.md). أقسامه:

- Core Principle
- Scoring
- The Microinteraction Structure
- Common Mistakes
- Quick Diagnostic
- Further Reading
- About the Author

المراجع التفصيلية المرفقة بالمهارة:

- [Microinteraction Case Studies](../../sources/w-skills/microinteractions/references/case-studies.md)
- [Feedback Patterns for Microinteractions](../../sources/w-skills/microinteractions/references/feedback-patterns.md)
- [Loops and Modes in Microinteractions](../../sources/w-skills/microinteractions/references/loops-modes.md)
- [Rules and State in Microinteractions](../../sources/w-skills/microinteractions/references/rules-and-state.md)
- [Signature Moments in Microinteractions](../../sources/w-skills/microinteractions/references/signature-moments.md)
- [Trigger Design for Microinteractions](../../sources/w-skills/microinteractions/references/trigger-design.md)

## مهارات قريبة

- [إعادة هيكلة الواجهة](refactoring-ui.md) (`refactoring-ui`)
- [تصميم الأشياء اليومية](design-everyday-things.md) (`design-everyday-things`)

## عن المؤلف

**Dan Saffer** is a designer and design leader who has led teams at Twitter, Jawbone, and Smart Design. His book *Microinteractions* codified the framework design teams worldwide use to audit, design, and improve the small details that make products feel polished and alive. He also wrote *Designing for Interaction* and *Designing Gestural Interfaces*.

## المصدر

- الأصل: [wondelai/skills/microinteractions](https://github.com/wondelai/skills/tree/main/microinteractions) · الفورك: [yazeednasserw/w-skills/microinteractions](https://github.com/yazeednasserw/w-skills/tree/main/microinteractions)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
