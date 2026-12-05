# Clean Code Framework (`clean-code`)
الحزمة: حرفية الكود · wondelai/skills v1.4.0 · MIT

**متى تُستخدم:** Write readable, maintainable code through disciplined naming, small functions, and clean error handling. Use when the user mentions "clean up this code", "this function is too long", "code smells", "naming conventions", "boy scout rule", "single responsibility", or "unit test quality". Also trigger when reviewing a pull request for readability, untangling a messy function, debating comment styles, or improving error-handling patterns. Covers SRP, comment discipline, formatting, and unit testing. For refactoring techniques, see refactoring-patterns. For architecture and dependency rules, see clean-architecture.

**المبدأ الأساسي:** **Code is read far more often than it is written — optimize for the reader.** The read-to-write ratio is well over 10:1, so every naming choice, function boundary, and formatting decision either adds clarity or adds cost. Clean code reads like well-written prose: names reveal intent, functions tell a story one step at a time, and the Boy Scout Rule applies — always leave the code cleaner than you found it.

## Scoring
**Goal: 10/10.** Rate any code 0-10 against the principles below. Report the current score and the specific improvements needed to reach 10/10.

- **9-10:** Names reveal intent, functions are small and focused, error handling is consistent, tests are clean and comprehensive
- **7-8:** Mostly clean with minor naming ambiguities or a few long functions; tests may lack edge cases
- **5-6:** Mixed — good patterns alongside unclear names, duplicated logic, or inconsistent error handling
- **3-4:** Long multi-purpose functions, misleading names, poor or missing tests
- **1-2:** Nearly unreadable — magic numbers, cryptic abbreviations, no structure, no tests

## Quick Diagnostic (10 بنود)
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
