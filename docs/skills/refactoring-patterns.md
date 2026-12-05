# أنماط إعادة الهيكلة · Refactoring Patterns Framework

`refactoring-patterns` · الحزمة: حرفية الكود · 8 بنود فحص · wondelai/skills v1.4.1 · MIT

> روائح الكود وعمليات إعادة الهيكلة المسماة بخطوات صغيرة تحفظ السلوك (مارتن فاولر). يحكم على خطة تحسين الكود دون كسره.

## متى تستدعيه اللجنة

- **في اللجنة الافتراضية لـ:** كود أو معمارية
- **في المسارات الموجهة:** [تحسين المعمارية](../journeys/architecture-optimization.md) (المرحلة 4)؛ [حسّن جودة الكود](../journeys/improve-code-quality.md) (المرحلة 3)؛ [أزل الدين التقني](../journeys/remove-technical-debt.md) (المرحلة 2)
- وتُستدعى دائمًا بالاسم: «مرّره على `refactoring-patterns`».

**وصف المهارة كما في المصدر:**

> Apply named refactoring transformations to improve code structure without changing behavior. Use when the user mentions "refactor this", "code smells", "extract method", "replace conditional", "technical debt", "move method", "inline variable", "decompose conditional", or "clean up this messy code". Also trigger when cleaning up legacy code, preparing code for new features by restructuring, or identifying which transformation fits a specific code smell. Covers smell-driven refactoring, safe transformation sequences, and testing guards. For code-quality foundations, see clean-code. For managing complexity, see software-design-philosophy.

## المبدأ الأساسي

**Refactoring is not rewriting. It is a sequence of small, behavior-preserving transformations, each backed by tests.** You never change what the code does — only how it is organized. Big-bang rewrites fail because they combine structural change with behavioral change, making it impossible to know which broke things.

**The foundation:** Bad code is a natural consequence of delivering under time pressure, not a character flaw. Code smells are objective signals of degraded structure; the smell catalog tells you *where* to look, and the refactoring catalog tells you *what to do*.

## كيف تحسب الدرجة

**Goal: 10/10.** Score structural quality by how many of the eight [Quick Diagnostic](#بنود-الفحص-السريع-8) rows pass — `score = round(passed / 8 × 10)`, adjusting down when a single smell is severe. Bands:
- **9-10**: no obvious smells remain, each function does one thing, names reveal intent, duplication is eliminated, conditionals use polymorphism where apt, and tests cover the refactored paths.
- **5-6**: a few smells remain (a Long Method, some duplication) but structure is mostly sound.
- **≤3**: pervasive smells — tangled conditionals, God classes, duplication everywhere — or no tests to refactor safely.

Always state the current score, name the smells driving it down, and list the specific refactorings needed to reach 10/10.

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (8)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل تنجح الاختبارات قبل أن تبدأ؟ | Do tests pass before you start? | No safety net | Write or fix tests first — never refactor red |
| 2 | هل تستطيع تسمية الرائحة التي تصلحها؟ | Can you name the smell you're fixing? | Refactoring by instinct, not catalog | Identify the smell, apply its prescribed refactoring |
| 3 | هل كل دالة في حدود 10 أسطر تقريبًا؟ | Is each method under ~10 lines? | Long Methods likely | Extract Method into named steps |
| 4 | هل لكل صنف سبب واحد للتغيير؟ | Does each class have one reason to change? | Divergent Change or Large Class | Extract Class to separate responsibilities |
| 5 | هل توجد كتل كود مكررة؟ | Are there duplicated code blocks? | The most expensive smell | Extract shared logic into common method/base class |
| 6 | هل تستخدم الشروط تعدد الأشكال حيث يناسب؟ | Do conditionals use polymorphism where apt? | Switch Statements remain | Replace Conditional with Polymorphism |
| 7 | هل تحفظ (commit) بعد كل خطوة؟ | Are you committing after each step? | Risk losing work, mixing changes | Commit after every green-to-green transformation |
| 8 | هل صار الكود أسهل قراءة بعد تغييرك؟ | Is the code easier to read after your change? | Refactoring added complexity | Revert and try a different approach |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/refactoring-patterns/`](../../sources/w-skills/refactoring-patterns/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/refactoring-patterns.md`](../../product-agency-checker/references/skills/refactoring-patterns.md). أقسامه:

- Core Principle
- Scoring
- The Refactoring Patterns Framework
- Common Mistakes
- Quick Diagnostic
- Further Reading
- About the Author

المراجع التفصيلية المرفقة بالمهارة:

- [Composing Methods](../../sources/w-skills/refactoring-patterns/references/composing-methods.md)
- [Moving Features Between Objects](../../sources/w-skills/refactoring-patterns/references/moving-features.md)
- [Organizing Data](../../sources/w-skills/refactoring-patterns/references/organizing-data.md)
- [Refactoring Workflow](../../sources/w-skills/refactoring-patterns/references/refactoring-workflow.md)
- [Simplifying Conditional Logic](../../sources/w-skills/refactoring-patterns/references/simplifying-conditionals.md)
- [Code Smell Catalog](../../sources/w-skills/refactoring-patterns/references/smell-catalog.md)

## مهارات قريبة

- [الكود النظيف](clean-code.md) (`clean-code`)
- [فلسفة تصميم البرمجيات](software-design-philosophy.md) (`software-design-philosophy`)

## عن المؤلف

**Martin Fowler** is Chief Scientist at Thoughtworks, a signatory of the Agile Manifesto, and author of *Refactoring: Improving the Design of Existing Code* (1999; 2nd edition 2018), which introduced catalog-based, named refactorings to mainstream development. His catalog underpins the automated refactoring tools in every major IDE.

## المصدر

- الأصل: [wondelai/skills/refactoring-patterns](https://github.com/wondelai/skills/tree/main/refactoring-patterns) · الفورك: [yazeednasserw/w-skills/refactoring-patterns](https://github.com/yazeednasserw/w-skills/tree/main/refactoring-patterns)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
