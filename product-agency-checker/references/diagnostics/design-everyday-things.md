# Design of Everyday Things Framework (`design-everyday-things`)
الحزمة: تصميم تجربة المستخدم، ابتكار المنتج · wondelai/skills v1.4.0 · MIT

**متى تُستخدم:** Apply foundational design principles: affordances, signifiers, constraints, feedback, and conceptual models. Use when the user mentions "why is this confusing", "affordance", "error prevention", "discoverability", "human-centered design", "mental model", "mapping", "seven stages of action", "users keep making mistakes", "this is unintuitive", or "people cant figure out how to use it". Also trigger when reducing product complexity or feature creep. Covers the gulfs of execution and evaluation. For usability scoring, see ux-heuristics. For iOS-specific patterns, see ios-hig-design.

**المبدأ الأساسي:** **Good design is actually a lot harder to notice than poor design, in part because good designs fit our needs so well that the design is invisible.** When something fails, users blame themselves — but the fault is almost always in the design. Great design bridges the gap between what people want to do and what the product allows: it is discoverable (you can figure out what to do) and understandable (you can figure out what happened).

## Scoring
**Goal: 10/10.** Score 2 points per satisfied row of the Quick Diagnostic (5 rows = discoverability, evaluation, error recovery, mapping, constraints). Bands: **9-10** = users act without instructions, understand every outcome, and recover from any error; **5-6** = one gulf or error path is broken; **<=3** = users must consult a manual or routinely blame themselves. Report the current score and the diagnostic rows failing it.

## Quick Diagnostic (5 بنود)
Audit any design:

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل يعرف المستخدم ماذا يفعل؟ | Can users figure out what to do? | Poor discoverability | Add signifiers, improve affordances |
| 2 | هل يفهم المستخدم ما الذي حدث؟ | Do users understand what happened? | Gulf of evaluation too wide | Add feedback, show system state |
| 3 | هل يستطيع المستخدم التعافي من الأخطاء؟ | Can users recover from errors? | No error tolerance | Add undo, confirmation, clear messages |
| 4 | هل ترتيب أدوات التحكم يطابق ما تتحكم فيه؟ | Does the control layout match the output? | Poor mapping | Reorganize controls to match spatial layout |
| 5 | هل الخيارات المستحيلة أو غير المعنية مخفية؟ | Are impossible/irrelevant options hidden? | Missing constraints | Disable, hide, or remove invalid options |
