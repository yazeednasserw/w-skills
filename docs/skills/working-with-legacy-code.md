# العمل مع الكود الموروث · Working Effectively with Legacy Code

`working-with-legacy-code` · الحزمة: حرفية الكود · 8 بنود فحص · wondelai/skills v1.2.0 · MIT

> منهج مايكل فيذرز: نقاط الفصل (seams)، واختبارات التوصيف، وتغيير الكود غير المختبر بأمان. يحكم على خطة التعامل مع كود قديم يخشاه الجميع.

## متى تستدعيه اللجنة

- **إضافة عند الحاجة في:** كود أو معمارية
- **في المسارات الموجهة:** [تحسين المعمارية](../journeys/architecture-optimization.md) (المرحلة 1)؛ [حسّن جودة الكود](../journeys/improve-code-quality.md) (المرحلة 1)؛ [أزل الدين التقني](../journeys/remove-technical-debt.md) (المرحلة 1)
- وتُستدعى دائمًا بالاسم: «مرّره على `working-with-legacy-code`».

**وصف المهارة كما في المصدر:**

> Safely change and test untested codebases using Feathers' "Working Effectively with Legacy Code". Use when the user mentions "legacy code", "no tests", "untested codebase", "how do I test this", "seams", "characterization tests", "golden master", "sprout method", "afraid to change this code", "monster method", "dependency breaking", or "inherited a messy codebase". Also trigger when changing code without tests safely, getting a class under test when constructors, statics, or singletons block it, adding features to tangled modules, or planning incremental test coverage for an old codebase. Covers the legacy-code change algorithm, seams, characterization tests, sprout/wrap, and dependency-breaking techniques. For refactoring code that already has tests, see refactoring-patterns. For day-to-day code quality, see clean-code.

## المبدأ الأساسي

**Legacy code is simply code without tests.** Not old code, not ugly code — untested code: without tests you cannot know whether a change preserves behavior, so every edit is a gamble. The craft is breaking dependencies just enough to get tests in place before changing anything — cover and modify, never edit and pray.

## كيف تحسب الدرجة

**Goal: 10/10.** Rate changes to untested code 0-10 against the principles below. Report the current score and the specific steps needed to reach 10/10.

- **9-10:** Change points covered by characterization tests before any edit; behavior changes and refactoring shipped as separate verified steps; dependencies broken with the least invasive technique
- **7-8:** Tests at most change points, but occasional mixed refactor-plus-behavior commits or heavier dependency surgery than needed
- **5-6:** Some characterization tests, yet key paths still changed on faith; sprouted code accumulating with no payback plan
- **3-4:** Edit-and-pray with manual verification; tests written after the change, asserting whatever the new code happens to do
- **0-2:** Untested edits straight into tangled code, refactoring and behavior change mixed in one commit, rewrite proposed instead of tests

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (8)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل تغطي الاختبارات الكود الذي ستغيّره؟ | Do tests cover the code you're about to change? | You're editing and praying | Run the change algorithm; pin behavior before editing |
| 2 | هل تستطيع إنشاء الصنف داخل بيئة اختبار؟ | Can you construct the class in a test harness? | Dependencies block separation | Parameterize Constructor, Extract Interface, or Sprout Class |
| 3 | هل يستطيع اختبار رصد أثر تغييرك؟ | Can a test sense the effect of your change? | Effects are invisible to assertions | Find a sensing point; Extract and Override Getter |
| 4 | هل هذا الحفظ (commit) للسلوك فقط أو للبنية فقط؟ | Is this commit behavior-only or structure-only? | Mixed | Split it; run the tests between the two |
| 5 | هل تعرف كل ما قد يتأثر بهذا التغيير؟ | Do you know everything this change can affect? | Unknown blast radius | Draw an effect sketch; test at the pinch points |
| 6 | هل تصف تأكيداتك السلوك الملاحَظ؟ | Do your assertions state observed behavior? | Testing wishes | Probe, read the failure, pin the actual value |
| 7 | هل نقطة الفصل التي اخترتها هي الأقل تكلفة؟ | Is the seam you chose the cheapest one available? | Needless surgery | Prefer constructor parameters and import seams first |
| 8 | هل ستكون تغطية الكود أفضل بعد هذا التغيير؟ | Will the code be better covered after this change? | The next change costs as much as this one | Leave at least one pin test at the nearest test point |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/working-with-legacy-code/`](../../sources/w-skills/working-with-legacy-code/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/working-with-legacy-code.md`](../../product-agency-checker/references/skills/working-with-legacy-code.md). أقسامه:

- Core Principle
- Scoring
- Framework
- Common Mistakes
- Quick Diagnostic
- Further Reading
- About the Author

المراجع التفصيلية المرفقة بالمهارة:

- [Case Studies: Legacy Code Techniques in Practice](../../sources/w-skills/working-with-legacy-code/references/case-studies.md)
- [The Legacy Code Change Algorithm](../../sources/w-skills/working-with-legacy-code/references/change-algorithm.md)
- [Characterization Tests](../../sources/w-skills/working-with-legacy-code/references/characterization-tests.md)
- [Dependency-Breaking Techniques](../../sources/w-skills/working-with-legacy-code/references/dependency-breaking.md)
- [Seams: A Field Catalog](../../sources/w-skills/working-with-legacy-code/references/seams.md)

## مهارات قريبة

- [أنماط إعادة الهيكلة](refactoring-patterns.md) (`refactoring-patterns`)
- [الكود النظيف](clean-code.md) (`clean-code`)

## عن المؤلف

**Michael C. Feathers** is the founder of R7K Research & Conveyance, a consultancy focused on software design and the rehabilitation of aging systems. A long-time consultant and conference speaker on legacy code, he wrote *Working Effectively with Legacy Code* (2004) and gave the field its working definition: legacy code is simply code without tests.

## المصدر

- الأصل: [wondelai/skills/working-with-legacy-code](https://github.com/wondelai/skills/tree/main/working-with-legacy-code) · الفورك: [yazeednasserw/w-skills/working-with-legacy-code](https://github.com/yazeednasserw/w-skills/tree/main/working-with-legacy-code)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
