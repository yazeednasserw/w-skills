# A Philosophy of Software Design Framework (`software-design-philosophy`)
الحزمة: حرفية الكود · wondelai/skills v1.4.0 · MIT

**متى تُستخدم:** Manage software complexity through deep modules, information hiding, and strategic programming. Use when the user mentions "module design", "API too complex", "shallow class", "complexity budget", "strategic vs tactical", "deep module", "information leakage", "pass-through method", "this code is over-engineered", or "simplify this design". Also trigger when reviewing an interface for simplicity, evaluating whether an abstraction is pulling its weight, deciding whether a comment is worth writing, or choosing between general-purpose and special-purpose approaches. Covers deep vs shallow modules, red flags for complexity, and comments as design documentation. For code quality, see clean-code. For architecture boundaries, see clean-architecture.

**المبدأ الأساسي:** **The greatest limitation in writing software is our ability to understand the systems we are creating.** Complexity is the enemy: it makes systems hard to understand, hard to modify, and a source of bugs. Evaluate every design decision by asking "Does this increase or decrease the overall complexity of the system?" — the goal is not zero complexity, but minimizing unnecessary complexity and concentrating the necessary kind where it can be managed.

## Scoring
**Goal: 10/10.** When reviewing or creating a design, score it by counting how many of the eight Quick Diagnostic rows it satisfies (≈1.25 points each), then sanity-check against the bands:

- **9-10** — deep modules with interfaces far simpler than implementations; no information leakage (an implementation can change without touching callers); interface comments capture design intent; design improvement is routine. All eight diagnostics pass.
- **6-8** — mostly deep, but one or two leaks, shallow classes, or undocumented abstractions. 5-6 diagnostics pass.
- **3-5** — classitis or temporal decomposition, recurring leakage, comments that only restate code. 2-4 diagnostics pass.
- **≤2** — tactical-tornado code: shallow modules, pervasive leakage, no design intent recorded. 0-1 diagnostics pass.

Always state the current score, the diagnostic rows that failed, and the specific change each one needs to reach 10/10.

## Quick Diagnostic (8 بنود)
| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل تستطيع وصف كل وحدة في جملة واحدة؟ | Can you describe each module in one sentence? | Modules do too much or lack purpose | Split into coherent, describable responsibilities |
| 2 | هل الواجهات أبسط من تنفيذها؟ | Are interfaces simpler than implementations? | Modules are shallow — complexity leaks outward | Hide more; merge shallow classes into deeper ones |
| 3 | هل تستطيع تغيير التنفيذ دون أن يتأثر من يستدعيه؟ | Can you change an implementation without affecting callers? | Information is leaking across boundaries | Encapsulate the leaked knowledge in one module |
| 4 | هل تصف تعليقات الواجهة التجريد لا التنفيذ؟ | Do interface comments describe the abstraction? | Design intent lost; module will be misused | Document what the module promises, not how it works |
| 5 | هل نقاش التصميم جزء من مراجعات الكود؟ | Is design discussion part of code reviews? | Reviews catch bugs but not complexity growth | Add "does this reduce complexity?" to review criteria |
| 6 | هل تخفي كل وحدة قرار تصميم مهمًا؟ | Does each module hide an important design decision? | Modules organized around code, not information | Reorganize so each module owns specific knowledge |
| 7 | هل يفهم القادم الجديد حدود الوحدات دون قراءة تنفيذها؟ | Can a newcomer understand module boundaries without reading implementations? | Abstractions undocumented or leaky | Improve interface comments; simplify interfaces |
| 8 | هل تقضي 10 إلى 20% من الوقت في تحسين التصميم؟ | Are you spending 10-20% of time on design improvement? | Debt accumulates with every feature | Include design improvement in every PR |
