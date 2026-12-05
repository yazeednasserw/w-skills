# Microinteractions Framework (`microinteractions`)
الحزمة: تصميم تجربة المستخدم · wondelai/skills v1.4.1 · MIT

**متى تُستخدم:** Design the small details -- triggers, rules, feedback, loops and modes -- that separate good products from great ones. Use when the user mentions "microinteraction", "button feedback", "loading state", "toggle design", "animation detail", "state transitions", "input feedback", "the interface feels dead", "make the UI feel responsive", or "add polish to interactions". Also trigger when designing form-validation responses, progress indicators, confirmation dialogs, or any element where the user expects immediate feedback. Covers trigger design, state rules, feedback mechanisms, and progressive loops. For overall UI polish, see refactoring-ui. For affordance design, see design-everyday-things.

**المبدأ الأساسي:** **The difference between a product you tolerate and a product you love is almost always in the microinteractions.** A microinteraction is a contained moment built around a single use case -- changing a setting, syncing data, picking a password -- so small that users rarely think about it consciously, but they feel it. Every microinteraction follows the same four-part structure: a Trigger initiates it, Rules determine what happens, Feedback shows what is happening, and Loops & Modes define its long-term behavior.

## Scoring
**Goal: 10/10.** Score by how many of the 8 Quick Diagnostic rows the microinteraction passes — `score = round(passed / 8 × 10)`, then read the band:
- **9-10** = passes all 8 rows: deliberate discoverable trigger with visible states, simple predictable rules, sub-100ms feedback scaled to event significance, evolves over time, mode-free or mode-visible, learnable without help.
- **5-6** = 4-5 rows pass: it works but has a generic feel -- e.g. feedback exists but is uniform, or the trigger lacks distinct states.
- **<=3** = 2 or fewer rows pass: missing feedback, invisible triggers, or hidden modes that break trust.

Always state the current score, which diagnostic rows failed, and the specific fix for each.

## Quick Diagnostic (8 بنود)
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
