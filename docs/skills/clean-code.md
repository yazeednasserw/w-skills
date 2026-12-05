# الكود النظيف · Clean Code Framework

`clean-code` · الحزمة: حرفية الكود · 10 بنود فحص · wondelai/skills v1.4.0 · MIT

> أسماء واضحة، ودوال صغيرة، ومعالجة أخطاء سليمة، واختبارات (روبرت مارتن). يحكم على قابلية قراءة الكود وصيانته.

## متى تستدعيه اللجنة

- **في اللجنة الافتراضية لـ:** كود أو معمارية
- **في المسارات الموجهة:** [أنشئ تطبيقًا](../journeys/create-app.md) (المرحلة 5)؛ [حسّن جودة الكود](../journeys/improve-code-quality.md) (المرحلة 2)؛ [أزل الدين التقني](../journeys/remove-technical-debt.md) (المرحلة 3)
- وتُستدعى دائمًا بالاسم: «مرّره على `clean-code`».

**وصف المهارة كما في المصدر:**

> Write readable, maintainable code through disciplined naming, small functions, and clean error handling. Use when the user mentions "clean up this code", "this function is too long", "code smells", "naming conventions", "boy scout rule", "single responsibility", or "unit test quality". Also trigger when reviewing a pull request for readability, untangling a messy function, debating comment styles, or improving error-handling patterns. Covers SRP, comment discipline, formatting, and unit testing. For refactoring techniques, see refactoring-patterns. For architecture and dependency rules, see clean-architecture.

## المبدأ الأساسي

**Code is read far more often than it is written — optimize for the reader.** The read-to-write ratio is well over 10:1, so every naming choice, function boundary, and formatting decision either adds clarity or adds cost. Clean code reads like well-written prose: names reveal intent, functions tell a story one step at a time, and the Boy Scout Rule applies — always leave the code cleaner than you found it.

## كيف تحسب الدرجة

**Goal: 10/10.** Rate any code 0-10 against the principles below. Report the current score and the specific improvements needed to reach 10/10.

- **9-10:** Names reveal intent, functions are small and focused, error handling is consistent, tests are clean and comprehensive
- **7-8:** Mostly clean with minor naming ambiguities or a few long functions; tests may lack edge cases
- **5-6:** Mixed — good patterns alongside unclear names, duplicated logic, or inconsistent error handling
- **3-4:** Long multi-purpose functions, misleading names, poor or missing tests
- **1-2:** Nearly unreadable — magic numbers, cryptic abbreviations, no structure, no tests

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (10)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل تُفهم كل دالة دون قراءة جسمها؟ | Can you understand each function without reading its body? | Names don't reveal intent | Rename to describe what it does |
| 2 | هل كل الدوال أقل من 20 سطرًا؟ | Are all functions under 20 lines? | Functions do too many things | Extract sub-operations into named helpers |
| 3 | هل الكود خالٍ من الكتل المعطّلة بالتعليق؟ | Zero commented-out code blocks? | Dead code creating confusion | Delete — version control has history |
| 4 | هل معالجة الأخطاء منفصلة عن منطق العمل؟ | Is error handling separate from business logic? | Try-catch clutters the main flow | Extract handlers; exceptions over return codes |
| 5 | هل لكل صنف مسؤولية واحدة؟ | Does every class have a single responsibility? | Classes accumulate unrelated duties | Split into focused, well-named classes |
| 6 | هل لكل دالة عامة اختبار؟ | Is there a test for every public method? | No safety net for changes | Add tests before changing further |
| 7 | هل أسماء الاختبارات تصف السلوك؟ | Are test names descriptive of behavior? | Failures are hard to interpret | Rename to `shouldDoXWhenY` |
| 8 | هل التكرار أقل من 3 مرات؟ | Is duplication below 3 occurrences? | Copy-paste spreading bugs | Extract shared logic (§6) |
| 9 | هل الأرقام السحرية ثوابت مسماة؟ | Are magic numbers named constants? | Intent hidden behind raw values | Name the constant (§6) |
| 10 | هل تعمل كل الاختبارات في أقل من 10 ثوانٍ؟ | Do all tests run in under 10 seconds? | Slow tests don't get run | Mock external deps; split integration tests |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/clean-code/`](../../sources/w-skills/clean-code/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/clean-code.md`](../../product-agency-checker/references/skills/clean-code.md). أقسامه:

- Core Principle
- Scoring
- The Clean Code Framework
- Common Mistakes
- Quick Diagnostic
- Further Reading
- About the Author

المراجع التفصيلية المرفقة بالمهارة:

- [Code Smells and Heuristics](../../sources/w-skills/clean-code/references/code-smells.md)
- [Comments and Formatting](../../sources/w-skills/clean-code/references/comments-formatting.md)
- [Error Handling](../../sources/w-skills/clean-code/references/error-handling.md)
- [Functions and Methods](../../sources/w-skills/clean-code/references/functions-and-methods.md)
- [Naming Conventions](../../sources/w-skills/clean-code/references/naming-conventions.md)
- [Testing Principles](../../sources/w-skills/clean-code/references/testing-principles.md)

## مهارات قريبة

- [أنماط إعادة الهيكلة](refactoring-patterns.md) (`refactoring-patterns`)
- [المعمارية النظيفة](clean-architecture.md) (`clean-architecture`)

## عن المؤلف

**Robert C. Martin ("Uncle Bob")** has been programming since 1970, co-authored the Agile Manifesto, and founded Uncle Bob Consulting and Clean Coders. His books — *Clean Code*, *The Clean Coder*, *Clean Architecture*, and *Clean Agile* — shaped how a generation of developers think about code quality, and his core stance is that the only way to go fast is to go well.

## المصدر

- الأصل: [wondelai/skills/clean-code](https://github.com/wondelai/skills/tree/main/clean-code) · الفورك: [yazeednasserw/w-skills/clean-code](https://github.com/yazeednasserw/w-skills/tree/main/clean-code)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
