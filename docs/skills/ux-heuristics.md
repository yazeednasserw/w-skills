# مبادئ قابلية الاستخدام · UX Heuristics Framework

`ux-heuristics` · الحزمة: تصميم تجربة المستخدم · 10 بنود فحص · wondelai/skills v1.6.0 · MIT

> «لا تجعلني أفكر» عند ستيف كروغ، ومبادئ نيلسن العشرة، ودرجات الخطورة، والأنماط المضللة، وإمكانية الوصول. الخبير الأساسي في أي فحص لواجهة.

## متى تستدعيه اللجنة

- **في اللجنة الافتراضية لـ:** منتج قائم (منصة أو SaaS)، موقع أو صفحة هبوط، تطبيق جوال أو شاشة، خدمة حكومية رقمية (مثل قوى)
- **في المسارات الموجهة:** [أنشئ موقعًا](../journeys/create-website.md) (المرحلة 7)؛ [حسّن تطبيقًا](../journeys/improve-app.md) (المرحلة 2)؛ [حسّن موقعًا](../journeys/improve-website.md) (المرحلة 2)
- وتُستدعى دائمًا بالاسم: «مرّره على `ux-heuristics`».

**وصف المهارة كما في المصدر:**

> Evaluate and improve interface usability using heuristic analysis. Use when the user mentions "usability audit", "users are confused", "form usability", "navigation problems", "Nielsen heuristics", "cognitive walkthrough", or "is this easy to use". Also trigger when reviewing a design for usability issues, improving form-completion rates, or evaluating information architecture and navigation. Covers Krug's laws, Nielsen's 10 heuristics, severity ratings, dark-pattern recognition, and accessibility. For visual design fixes, see refactoring-ui. For conversion-focused audits, see cro-methodology.

## المبدأ الأساسي

**"Don't Make Me Think"** — every page should be self-evident. If something requires thinking, it's a usability problem. Users have limited patience and cognitive bandwidth, so design for the scanning, satisficing, and muddling-through behavior described above.

## كيف تحسب الدرجة

**Goal: 10/10.** Audit the interface, rate every issue on the severity scale below, then score the interface from its Quick Diagnostic results: start at 10 and subtract per failed diagnostic row, weighted by the worst severity it triggers (catastrophic/major rows cost ~2, minor/cosmetic ~1). Bands: **9-10** = no severity-3+ issues and ≤1 failed diagnostic row; **6-8** = some major issues or several failed rows; **3-5** = a catastrophic issue or many failed rows; **≤2** = core tasks blocked. Always state the current score, the highest-severity issues, and the specific fixes needed to reach 10/10.

القائد يطبق هذه المعادلة كما هي. البند الذي لا دليل عليه لا يُحسب فشلًا، وتُذكر التغطية؛ وإن قلت التغطية عن النصف فالدرجة «مؤقتة». التفاصيل في [قواعد الدرجات](../scoring.md).

## بنود الفحص السريع (10)

البند بالعربية ثم نصه الأصلي، وما يعنيه إن كان الجواب «لا»، والإصلاح المقترح.

| # | البند | Question | If No | Action |
|---|---|----------|-------|--------|
| 1 | هل أعرف فورًا أي موقع أو صفحة هذه؟ | Can I tell what site/page this is immediately? | Users are lost | Add clear logo, page title, breadcrumbs |
| 2 | هل الإجراء الرئيسي واضح؟ | Is the main action obvious? | Users don't know what to do | Visual hierarchy, single primary CTA |
| 3 | هل التنقل واضح؟ | Is the navigation clear? | Users can't find their way | Apply the Trunk Test, add "you are here" indicators |
| 4 | هل أجد البحث؟ | Can I find the search? | Goal-driven users are blocked | Visible search box in header |
| 5 | هل يُظهر النظام ما يحدث؟ | Does the system show what's happening? | Users lose trust and re-click | Loading states, confirmations, progress |
| 6 | هل رسائل الخطأ مفيدة؟ | Are error messages helpful? | Users get stuck | Plain language with a specific fix |
| 7 | هل يستطيع المستخدم التراجع أو العودة؟ | Can users undo or go back? | Users are afraid to act | Undo, cancel, and back options everywhere |
| 8 | هل يعمل دون تمرير المؤشر (hover)؟ | Does it work without hover? | Mobile/keyboard users excluded | Visible alternatives to hover interactions |
| 9 | هل كل العناصر التفاعلية مسماة؟ | Are all interactive elements labeled? | Users guess at icons | Text labels or descriptive tooltips |
| 10 | هل يوجد ما يجعلني أتوقف وأتساءل «ماذا؟» | Does anything make me stop and think "huh?" | Cognitive load too high | Simplify — if it needs explanation, redesign it |

## محتوى المهارة كاملًا

النص الكامل منسوخ في المستودع كما هو: [`sources/w-skills/ux-heuristics/`](../../sources/w-skills/ux-heuristics/SKILL.md)، ويقرؤه القائد من ملف واحد يجمع المهارة ومراجعها: [`product-agency-checker/references/skills/ux-heuristics.md`](../../product-agency-checker/references/skills/ux-heuristics.md). أقسامه:

- Core Principle
- Scoring
- Krug's Usability Principles
- Nielsen's 10 Usability Heuristics
- Severity Rating Scale
- Common Mistakes
- Quick Diagnostic
- Heuristic Conflicts
- Dark Patterns Recognition
- When to Use Each Method
- Further Reading
- About the Author

المراجع التفصيلية المرفقة بالمهارة:

- [UX Heuristic Audit Template](../../sources/w-skills/ux-heuristics/references/audit-template.md)
- [Cultural UX Considerations](../../sources/w-skills/ux-heuristics/references/cultural-ux.md)
- [Dark Patterns in UX Design](../../sources/w-skills/ux-heuristics/references/dark-patterns.md)
- [Resolving Heuristic Conflicts](../../sources/w-skills/ux-heuristics/references/heuristic-conflicts.md)
- [Krug's Usability Principles](../../sources/w-skills/ux-heuristics/references/krug-principles.md)
- [Nielsen's 10 Usability Heuristics](../../sources/w-skills/ux-heuristics/references/nielsen-heuristics.md)
- [WCAG 2.1 AA Checklist](../../sources/w-skills/ux-heuristics/references/wcag-checklist.md)

## مهارات قريبة

- [إعادة هيكلة الواجهة](refactoring-ui.md) (`refactoring-ui`)
- [منهجية رفع التحويل](cro-methodology.md) (`cro-methodology`)

## عن المؤلف

**Steve Krug** is a usability consultant whose *Don't Make Me Think* (2000, revised 2014) is the most widely read book on web usability. He demonstrated that usability testing doesn't require a lab or large budget — just watching a few real users try to accomplish tasks.

**Jakob Nielsen, PhD** is co-founder of the Nielsen Norman Group and author of the 10 Usability Heuristics (1994), still the most-used framework for heuristic evaluation worldwide. *The New York Times* called him "the guru of Web page usability."

## المصدر

- الأصل: [wondelai/skills/ux-heuristics](https://github.com/wondelai/skills/tree/main/ux-heuristics) · الفورك: [yazeednasserw/w-skills/ux-heuristics](https://github.com/yazeednasserw/w-skills/tree/main/ux-heuristics)
- الرخصة: MIT ([LICENSE-wondelai.txt](../../product-agency-checker/LICENSE-wondelai.txt))

[← فهرس الوثائق](../README.md)
